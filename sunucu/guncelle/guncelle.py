#!/usr/bin/env python3
"""Güncelleyici: birleşen değişikliği sunucuya kendiliğinden kurar (elle kurulum-*.sh çalıştırmanın yerine).
Sunucuda /usr/local/bin/ysf-guncelle olarak durur; cron 5 dakikada bir root olarak çalıştırır (kurulum-guncelle.sh).

  ysf-guncelle                 → bir tur: yeni commit'i testleri yeşilse kur, sağlığa bak, bozuksa eski imaja dön
  ysf-guncelle durum           → her projenin kurulu ve GitHub'daki sürümü, son sonuçlar
  ysf-guncelle simdi AD        → o projeyi beklemeden kur (test sonucuna bakmaz; kötü işaretini kaldırır)
  ysf-guncelle durdur | devam  → bakım sırasında kendiliğinden kurulumu durdur / yeniden aç
  ysf-guncelle dene            → önkoşullar (git, docker izni, kaplar, bildirim)

Neden sunucu çeker, GitHub itmez: GitHub'dan sunucuya bağlanmak için SSH anahtarını GitHub'a koymak gerekirdi; depoya ya
da iş akışına sızan biri sunucuda komut çalıştırabilirdi. Burada dışarıya port açılmaz, GitHub'a anahtar konmaz.

Kurallar:
- Yalnız var olan kurulum güncellenir; ilk kurulum (soru soran, .env yazan) elle kalır.
- Test kapısı: commit bir PR'dan geldiyse PR'ın testleri, doğrudan main'e geldiyse main'deki koşu yeşil olmalı.
  Paket/sürüm/durum gibi kurulumla ilgisiz iş akışları beklenmez. Hiç koşu yoksa 10 dakika bekleyip kurar.
- Kurulumdan hemen önce verinin kopyası alınır (yedek.sh tek); alınamazsa kurulmaz, haber verilir.
- Kurulum projenin kendi betiğiyle yusuf kullanıcısı olarak yapılır (elle yapılanın aynısı). Sonra kabın Docker
  sağlık denetimi 'healthy' olmalı; olmazsa eski imaj geri etiketlenir ve kap onunla başlar. O commit 'kötü' işaretlenir,
  yenisi gelene kadar yeniden denenmez.
- sunucu/altyapi/ (Caddy, PostgreSQL) değiştiyse bütün kurulumlar durur ve haber verilir: bozuk bir Caddyfile bütün siteleri
  düşürür. Altyapıyı yalnız sunucu/caddy-kur.sh kurar (elle; önce doğrular) ve kurduğu sürümü yazar. Proje betikleri siteyi
  çekmez, Caddy'ye dokunmaz. Çekilmiş ama kurulmamış altyapı da burada yakalanır (YSF-02, 24 Aralık 2026).
- Gece takvimi (sunucu/tetik/takvim.txt) değişince kendiliğinden yerine konur; tetikçi okuyamıyorsa eskisi kalır ve haber
  verilir. Tetikçinin programı (tetik.py) elle kurulur.
- Güncelleyici kendini de günceller (22 Aralık 2026): sunucu/guncelle/ değişince yeni sürüm önce bir kenarda denenir
  (`sinama`: dosya açılıyor, liste okunuyor, betikler var, durum okunuyor). Geçerse eskisi yedeklenip yerine konur; ilk
  turu hata verirse kendiliğinden eskiye döner, o sürüm yeniden denenmez. Sudo/cron değişikliği (kurulum-guncelle.sh) elle.
- Aynı anda tek tur çalışır (kilit); projeler sırayla kurulur.
"""
import datetime as dt
import fcntl
import hashlib
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

KOK = os.environ.get('GUNCELLE_KOK', '/var/lib/ysf-guncelle')
LISTE = os.environ.get('GUNCELLE_LISTE', '/usr/local/share/ysf-guncelle/projeler.txt')
KULLANICI = os.environ.get('GUNCELLE_KULLANICI', 'yusuf')
EV = os.environ.get('GUNCELLE_EV', f'/home/{KULLANICI}')
API = os.environ.get('GUNCELLE_API', 'https://api.github.com').rstrip('/')
SAHIP = os.environ.get('GUNCELLE_SAHIP', 'ysfdurak')
SITE = 'ysfdurak.com'
TETIK = os.environ.get('GUNCELLE_TETIK', '/usr/local/bin/ysf-tetik')
TAKVIM = os.environ.get('GUNCELLE_TAKVIM', '/usr/local/share/ysf-tetik/takvim.txt')
PROGRAM = os.environ.get('GUNCELLE_PROGRAM', '/usr/local/bin/ysf-guncelle')
ALTYAPI_KAYIT = os.environ.get('GUNCELLE_ALTYAPI', os.path.join(EV, '.ysf-altyapi-surum'))   # caddy-kur.sh yazar
YEDEK_AD = {'ariza': 'ariza-defteri'}   # yedek.sh kap adını kullanır
CI_YOKSA_DK = 10          # hiç test koşusu yoksa bu kadar bekle
CI_UZUN_DK = 60           # testler bundan uzun sürerse bir kez haber ver
OKUNAMADI_TUR = 12        # 5 dakikalık tur sayısı
SAGLIK_SN = 240           # kurulumdan sonra 'healthy' için en çok bekleme
KURULUM_SN = 1800
# Kurulumu beklemeyen iş akışları (paket, sürüm, sayfa yayını, zamanlanmış durum): ad ya da dosya adında geçerse
ILGISIZ = ('kurulum-kiti', 'surum', 'windows-paket', 'mcp-kayit', 'publish-pages', 'durum', 'pages-build')
KOTU_SONUC = {'failure', 'timed_out', 'startup_failure', 'action_required'}
ALTYAPI = ('sunucu/altyapi/',)
# Sunucuya kopyalanıp kurulan araçlar: değişince elle kurulum gerekir (kurulumları durdurmaz, haber verir)
ELLE = ('sunucu/tetik/tetik.py', 'sunucu/nobetci.sh', 'sunucu/yedek.sh', 'sunucu/yedek-sifrele.sh',
        'sunucu/geri-yukleme-provasi.sh', 'sunucu/kurulum-guncelle.sh', 'sunucu/kurulum-tetik.sh',
        'sunucu/kurulum-nobetci.sh', 'sunucu/kurulum-kalp.sh', 'sunucu/kurulum-prova.sh',
        'sunucu/istatistik/ysf-istatistik.sh', 'sunucu/kurulum-istatistik.sh')


# --- dış dünya (testte değiştirilir) -------------------------------------------------------------------------------
def calistir(args, kullanici=False, cwd=None, sure=120):
    """(çıkış kodu, çıktı). kullanici=True: yusuf olarak, kendi evinde (git ve kurulum betikleri dosya sahipliğini bozmasın)."""
    if kullanici:
        args = ['runuser', '-u', KULLANICI, '--', 'env', f'HOME={EV}', 'GIT_TERMINAL_PROMPT=0', *args]
    try:
        r = subprocess.run(args, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           text=True, timeout=sure)
        return r.returncode, r.stdout
    except subprocess.TimeoutExpired as e:
        return 124, f'{(e.stdout or "")}\nZAMAN AŞIMI ({sure} sn)'
    except OSError as e:
        return 127, str(e)


def istek(yol):
    """GitHub API GET. Anahtar varsa kullanılır; anahtar o kaynağı göremiyorsa (herkese açık depo) anahtarsız denenir."""
    tok = os.environ.get('GITHUB_TOKEN', '')
    for t in ([tok, ''] if tok else ['']):
        h = {'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'ysf-guncelle'}
        if t:
            h['Authorization'] = f'Bearer {t}'
        try:
            with urllib.request.urlopen(urllib.request.Request(API + yol, headers=h), timeout=20) as y:
                return y.status, json.loads(y.read() or b'null')
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404) and t:
                continue
            return e.code, None
        except Exception:
            return 0, None
    return 0, None


def bekle(sn):
    time.sleep(sn)


def simdi():
    if os.environ.get('GUNCELLE_SIMDI'):
        return dt.datetime.fromisoformat(os.environ['GUNCELLE_SIMDI'])
    return dt.datetime.now(dt.timezone.utc).astimezone()


def haber(baslik, metin, oncelik=4):
    url = os.environ.get('NOBETCI_URL', '')
    if not url:
        print(f'BİLDİRİM (adres yok): {baslik} — {metin}', file=sys.stderr)
        return
    govde = json.dumps({'topic': url.rsplit('/', 1)[1], 'title': baslik, 'message': metin, 'priority': oncelik,
                        'tags': ['rocket' if oncelik < 4 else 'warning']}).encode()
    try:
        urllib.request.urlopen(urllib.request.Request(url.rsplit('/', 1)[0], data=govde,
                                                      headers={'Content-Type': 'application/json'}), timeout=10)
    except Exception as e:
        print(f'bildirim gönderilemedi: {baslik} ({e})', file=sys.stderr)


# --- liste ve durum ------------------------------------------------------------------------------------------------
def projeler_oku(yol=None):
    sonuc = []
    with open(yol or LISTE, encoding='utf-8') as f:
        for no, s in enumerate(f.read().splitlines(), 1):
            s = s.split('#', 1)[0].strip()
            if not s:
                continue
            p = s.split()
            if len(p) not in (6, 7):
                raise ValueError(f'projeler {no}. satır: 6 ya da 7 alan olmalı: {s}')
            sonuc.append(dict(zip(('ad', 'depo', 'dizin', 'betik', 'kap', 'compose', 'yol'), p + [''] * (7 - len(p)))))
    adlar = [p['ad'] for p in sonuc]
    if len(set(adlar)) != len(adlar):
        raise ValueError('projeler: aynı ad iki kez')
    return sonuc


def durum_oku():
    try:
        with open(os.path.join(KOK, 'durum.json'), encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        d = {}
    for k in ('kurulu', 'kotu', 'haber', 'ilk_gorulme', 'son'):
        d.setdefault(k, {})
    return d


def durum_yaz(d):
    os.makedirs(KOK, exist_ok=True)
    sinir = (simdi() - dt.timedelta(days=45)).isoformat()
    d['haber'] = {a: z for a, z in d['haber'].items() if z >= sinir}
    gecici = os.path.join(KOK, '.durum.json')
    with open(gecici, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(gecici, os.path.join(KOK, 'durum.json'))


def gunluk(metin):
    os.makedirs(KOK, exist_ok=True)
    with open(os.path.join(KOK, 'gunluk.txt'), 'a', encoding='utf-8') as f:
        f.write(f'{simdi().isoformat(timespec="seconds")} {metin}\n')


def _acilis():
    try:
        with open(os.path.abspath(__file__), 'rb') as f:
            prog = f.read()
    except OSError:
        prog = None
    try:
        with open(LISTE, 'rb') as f:
            liste = f.read()
    except OSError:
        liste = None
    return prog, liste


_ACILIS = _acilis()


def bir_kez(d, anahtar, baslik, metin, oncelik=4):
    if anahtar not in d['haber']:
        haber(baslik, metin, oncelik)
        d['haber'][anahtar] = simdi().isoformat()


# --- git ve test kapısı --------------------------------------------------------------------------------------------
def dizin(p):
    return os.path.join(EV, p['dizin'])


def uzak_sha(depo):
    kod, c = calistir(['git', 'ls-remote', f'https://github.com/{SAHIP}/{depo}.git', 'HEAD'], kullanici=True, sure=60)
    sha = c.split()[0] if kod == 0 and c.split() else ''
    return sha if len(sha) == 40 else None


def yerel_sha(yol):
    kod, c = calistir(['git', '-C', yol, 'rev-parse', 'HEAD'], kullanici=True)
    return c.strip() if kod == 0 else None


def degisenler(yol, eski, yeni):
    calistir(['git', '-C', yol, 'fetch', '-q', 'origin'], kullanici=True, sure=120)
    kod, c = calistir(['git', '-C', yol, 'diff', '--name-only', f'{eski}..{yeni}'], kullanici=True)
    return c.split() if kod == 0 else None


def baslik(yol, sha):
    kod, c = calistir(['git', '-C', yol, 'log', '-1', '--format=%s', sha], kullanici=True)
    return c.strip()[:120] if kod == 0 else sha[:7]


def ilgisiz(kosu):
    ad = f'{kosu.get("name", "")} {kosu.get("path", "")}'.lower()
    return any(k in ad for k in ILGISIZ)


def degerlendir(kosular):
    """'evet' | 'bekle' | 'hayir' | None (hiç ilgili koşu yok). İptal edilen koşu (yerine yenisi gelmiştir) sayılmaz."""
    k = [x for x in kosular if not ilgisiz(x) and x.get('conclusion') not in ('cancelled', 'skipped')]
    if not k:
        return None
    if any(x.get('status') != 'completed' for x in k):
        return 'bekle'
    if any(x.get('conclusion') in KOTU_SONUC for x in k):
        return 'hayir'
    return 'evet'


def test_kapisi(depo, sha):
    kod, prler = istek(f'/repos/{SAHIP}/{depo}/commits/{sha}/pulls')
    if kod != 200:
        return 'bekle'
    pr = next((p for p in prler or [] if p.get('merge_commit_sha') == sha and p.get('merged_at')), None)
    if pr:
        kod, v = istek(f'/repos/{SAHIP}/{depo}/actions/runs?head_sha={pr["head"]["sha"]}&per_page=100')
        if kod != 200:
            return 'bekle'
        k = degerlendir([x for x in (v or {}).get('workflow_runs', []) if x.get('event') == 'pull_request'])
        if k:
            return k
    kod, v = istek(f'/repos/{SAHIP}/{depo}/actions/runs?head_sha={sha}&event=push&per_page=100')
    if kod != 200:
        return 'bekle'
    return degerlendir((v or {}).get('workflow_runs', []))


def kapi_karari(d, p, sha):
    """Test kapısını süreyle birleştirir: koşu yoksa CI_YOKSA_DK sonra 'evet'; uzun bekleyişte bir kez haber."""
    k = test_kapisi(p['depo'], sha)
    ilk = d['ilk_gorulme'].get(p['ad'])
    if not ilk or ilk[0] != sha:
        d['ilk_gorulme'][p['ad']] = ilk = [sha, simdi().isoformat()]
    gecen = (simdi() - dt.datetime.fromisoformat(ilk[1])).total_seconds() / 60
    if k is None:
        return 'evet' if gecen >= CI_YOKSA_DK else 'bekle'
    if k == 'bekle' and gecen >= CI_UZUN_DK:
        bir_kez(d, f'uzun/{p["ad"]}/{sha}', f'{p["ad"]}: testler {CI_UZUN_DK} dakikadır bitmedi',
                f'{sha[:7]} kurulmayı bekliyor. GitHub Actions sayfasına bak.')
    return k


# --- docker --------------------------------------------------------------------------------------------------------
def imaj(kap):
    kod, c = calistir(['docker', 'inspect', '-f', '{{.Image}} {{.Config.Image}}', kap])
    p = c.split()
    return (p[0], p[1]) if kod == 0 and len(p) == 2 else None


def saglikli(kap, sure=SAGLIK_SN):
    durum = ''
    for _ in range(max(1, sure // 5)):
        kod, c = calistir(['docker', 'inspect', '-f',
                           '{{.State.Running}} {{if .State.Health}}{{.State.Health.Status}}{{else}}yok{{end}}', kap])
        durum = c.strip() if kod == 0 else 'kap yok'
        if durum in ('true healthy', 'true yok'):
            return True, durum
        bekle(5)
    return False, durum


def caddy_ayakta():
    kod, c = calistir(['docker', 'inspect', '-f', '{{.State.Running}}', 'caddy'])
    return kod == 0 and c.strip() == 'true'


def geri_al(p, eski):
    """Eski imajı kabın imaj adına geri etiketler ve kabı derlemeden onunla başlatır."""
    simdiki = imaj(p['kap'])
    if simdiki and simdiki[0] == eski[0]:
        return 'imaj değişmemişti (derleme tamamlanmadı); eski kap çalışıyor'
    kod, c = calistir(['docker', 'tag', eski[0], eski[1]])
    if kod != 0:
        return f'eski imaj etiketlenemedi: {c.strip()[-200:]}'
    compose = os.path.join(dizin(p), p['compose'])
    kod, c = calistir(['docker', 'compose', '-f', os.path.basename(compose), 'up', '-d', '--no-build'],
                      cwd=os.path.dirname(compose), sure=300)
    if kod != 0:
        return f'eski imajla başlatılamadı: {c.strip()[-200:]}'
    ok, durum = saglikli(p['kap'])
    return 'eski sürüme dönüldü' + ('' if ok else f', ama o da sağlıksız ({durum})')


def yedekle(p):
    """Kurulumdan hemen önce verinin kopyası (YSF-03, 24 Aralık 2026). (tamam mı, dosya ya da neden).
    Geri dönüş yalnız kodu geri alır; yeni sürüm veriyi bozarsa bu dosyaya dönülür."""
    kod, c = calistir(['bash', os.path.join(EV, SITE, 'sunucu', 'yedek.sh'), 'tek', YEDEK_AD.get(p['ad'], p['ad'])], sure=300)
    son = (c.strip().splitlines() or [''])[-1]
    if kod == 0 and son.startswith(('YEDEK ', 'YOK ')):
        return True, son
    return False, c.strip()[-300:] or f'yedek betiği {kod} ile bitti'


def kur(d, p, sha):
    """Önce veriyi yedekler, sonra projenin kendi kurulum betiğini çalıştırır; sağlıksızsa eskiye döner. True: yeni sürüm ayakta."""
    eski = imaj(p['kap'])
    yol = dizin(p)
    tamam, yedek = yedekle(p)
    if not tamam:   # kötü işaretlenmez: sonraki turda yeniden denenir
        gunluk(f'KURULMADI {p["ad"]} {sha[:7]}: yedek alınamadı: {yedek}')
        bir_kez(d, f'yedek/{p["ad"]}/{sha}', f'{p["ad"]}: yedek alınamadı, yeni sürüm kurulmadı',
                f'{yedek}\nEski sürüm çalışıyor; her 5 dakikada yeniden denenir.', oncelik=5)
        return False
    gunluk(f'KURULUYOR {p["ad"]} {sha[:7]} ({yedek})')
    # Testi yeşil olan commit kurulur, o an dalda ne varsa o değil (cek.sh). Ölçüm sitenin içinde: site bu turda zaten çekildi.
    ortam = 'KURULUM_GUNCEL=1' if p['yol'] else f'YSF_HEDEF={sha}'
    kod, cikti = calistir(['env', ortam, 'bash', os.path.join(EV, SITE, 'sunucu', p['betik'])], kullanici=True, cwd=EV,
                          sure=KURULUM_SN)
    if kod == 0 and yerel_sha(yol) != sha:
        kod, cikti = 1, cikti + f'\nKurulan sürüm istenen {sha[:7]} değil.'
    # Başlık kurulumdan sonra okunur: proje deposu yeni commit'i ancak kurulum betiğinin git pull'uyla alır
    # (önce okununca bildirimde başlık yerine kısa kimlik çıkıyordu, 21 Aralık 2026).
    oz = baslik(yol, sha)
    kayit = os.path.join(KOK, 'kayit', f'{p["ad"]}-{simdi():%Y%m%d-%H%M}.log')
    os.makedirs(os.path.dirname(kayit), exist_ok=True)
    with open(kayit, 'w', encoding='utf-8') as f:
        f.write(cikti)
    ok, durum = saglikli(p['kap']) if kod == 0 else (False, f'betik {kod} ile bitti')
    if ok and caddy_ayakta():
        d['kurulu'][p['ad']] = sha
        d['kotu'].pop(p['ad'], None)
        d['son'][p['ad']] = {'sha': sha, 'zaman': simdi().isoformat(timespec='minutes'), 'sonuc': 'kuruldu'}
        gunluk(f'TAMAM {p["ad"]} {sha[:7]} {oz}')
        haber(f'{p["ad"]} güncellendi', f'{sha[:7]} {oz}', oncelik=2)
        return True
    if ok:  # uygulama ayakta ama Caddy düştü: bütün siteler etkilenir, geri almak çözmez
        gunluk(f'CADDY DÜŞTÜ {p["ad"]} {sha[:7]}')
        haber('Caddy çalışmıyor: siteler kapalı olabilir',
              f'{p["ad"]} kurulumundan sonra caddy kabı durdu. Bak: sudo docker logs --tail 30 caddy', oncelik=5)
        d['kurulu'][p['ad']] = sha
        return True
    sonuc = geri_al(p, eski) if eski else 'eski imaj bilinmiyordu, geri dönülemedi'
    d['kotu'][p['ad']] = sha
    d['son'][p['ad']] = {'sha': sha, 'zaman': simdi().isoformat(timespec='minutes'), 'sonuc': f'BOZUK: {durum}; {sonuc}'}
    gunluk(f'BOZUK {p["ad"]} {sha[:7]} ({durum}); {sonuc}; kayıt {kayit}')
    haber(f'{p["ad"]} kurulamadı, {sonuc}',
          f'{sha[:7]} {oz}\nNeden: {durum}\nKurulum öncesi veri: {yedek}\nKayıt: sudo tail -50 {kayit}\nDüzeltme main\'e gelince yeniden denenir.', oncelik=5)
    return False


# --- tur -----------------------------------------------------------------------------------------------------------
def altyapi_surumu():
    """Sunucudaki depoda duran altyapı klasörünün kimliği (git ağacı)."""
    kod, c = calistir(['git', '-C', os.path.join(EV, SITE), 'rev-parse', 'HEAD:sunucu/altyapi'], kullanici=True)
    return c.strip() if kod == 0 else None


def altyapi_kurulu_mu(d):
    """Depodaki altyapı ile caddy-kur.sh'in son kurduğu aynı mı? İlk turda kayıt yoktur: çalışan altyapı kurulu sayılır."""
    duran = altyapi_surumu()
    if not duran:
        return True
    kayitli = (_oku(ALTYAPI_KAYIT) or b'').decode('utf-8', 'replace').strip()
    if not kayitli:
        kod, c = calistir(['bash', os.path.join(EV, SITE, 'sunucu', 'caddy-kur.sh'), 'isaretle'], kullanici=True)
        gunluk(f'ALTYAPI {duran[:7]} kurulu sayıldı' if kod == 0 else f'HATA altyapı işaretlenemedi: {c.strip()[-200:]}')
        return True
    if kayitli == duran:
        return True
    bir_kez(d, f'altyapi-kurulmadi/{duran}', 'Altyapı değişikliği çekildi ama kurulmadı: kendiliğinden kurulum durdu',
            'Kurmak için:\nbash ~/ysfdurak.com/sunucu/caddy-kur.sh\nKurunca otomatik güncelleme kendiliğinden devam eder.')
    gunluk(f'BEKLİYOR altyapı {duran[:7]} çekildi, kurulu olan {kayitli[:7]}')
    return False


def site_guncelle(d):
    """ysfdurak.com'u çeker (kurulum betikleri oradan). False: altyapı değişikliği ya da testleri bekliyor, bu tur kurulum yok."""
    yol = os.path.join(EV, SITE)
    if not altyapi_kurulu_mu(d):
        return False
    yerel, uzak = yerel_sha(yol), uzak_sha(SITE)
    # GitHub okunamazsa her proje "güncel" görünür (YSF-06): bir saat sürerse haber ver
    d['okunamadi'] = 0 if uzak else d.get('okunamadi', 0) + 1
    if d['okunamadi'] == OKUNAMADI_TUR:
        gunluk('HATA GitHub bir saattir okunamıyor')
        haber('Güncelleyici GitHub\'ı okuyamıyor', 'Bir saattir yeni sürüm denetlenemiyor; birleşen değişiklikler canlıya çıkmıyor. '
              'Bak: sudo ysf-guncelle dene')
    if not yerel or not uzak or yerel == uzak:
        return True
    dg = degisenler(yol, yerel, uzak)
    if dg is None:
        return True
    if any(f.startswith(ALTYAPI) for f in dg):
        bir_kez(d, f'altyapi/{uzak}', 'Altyapı değişikliği bekliyor: kendiliğinden kurulum durdu',
                'Caddy ya da veritabanı ayarı değişti. Kurmak için:\ncd ~/ysfdurak.com && git pull && '
                'bash sunucu/caddy-kur.sh\nKurunca otomatik güncelleme kendiliğinden devam eder.')
        gunluk(f'BEKLİYOR altyapı değişikliği {uzak[:7]}')
        return False
    k = test_kapisi(SITE, uzak)
    if k == 'bekle':  # kurulum betikleri oradan; testleri bitmemiş betikle kurulum yapılmaz
        gunluk(f'BEKLİYOR {SITE} {uzak[:7]} testleri')
        return False
    if k == 'hayir':
        bir_kez(d, f'site-kirmizi/{uzak}', f'{SITE}: main testleri kırmızı',
                'Kurulum betikleri yine çekildi. Kırmızı işi düzelt.')
    elle = sorted({f for f in dg if f.startswith(ELLE)})
    kod, c = calistir(['git', '-C', yol, 'pull', '-q', '--ff-only'], kullanici=True, sure=120)
    if kod != 0:
        bir_kez(d, f'site-pull/{uzak}', 'ysfdurak.com çekilemedi', c.strip()[-300:])
        return True
    if elle:
        bir_kez(d, f'elle/{uzak}', 'Sunucu aracı değişti, elle kurulum gerekiyor',
                'Değişen: ' + ', '.join(elle[:6]) + '\nİlgili kurulum-*.sh betiğini bir kez çalıştır.', oncelik=3)
    return True


def takvim_kur(d):
    """Birleşen takvim değişikliğini tetikçiye taşır (22 Aralık 2026: yeni gece testi, betik elle çalıştırılana dek başlamıyordu)."""
    if not (os.path.isfile(TETIK) and os.path.isfile(TAKVIM)):
        return 'tetikçi kurulu değil'
    yeni_yol = os.path.join(EV, SITE, 'sunucu', 'tetik', 'takvim.txt')
    try:
        with open(yeni_yol, 'rb') as f:
            yeni = f.read()
        with open(TAKVIM, 'rb') as f:
            eski = f.read()
    except OSError as e:
        return f'okunamadı: {e}'
    if yeni == eski:
        return 'güncel'
    kimlik = hashlib.sha256(yeni).hexdigest()[:12]
    gecici = TAKVIM + '.yeni'
    with open(gecici, 'wb') as f:
        f.write(yeni)
    os.chmod(gecici, 0o644)
    try:  # sunucuda kurulu tetikçinin kendi okuyucusuyla denenir
        yukleyici = importlib.machinery.SourceFileLoader('ysf_tetik', TETIK)
        m = importlib.util.module_from_spec(importlib.util.spec_from_loader('ysf_tetik', yukleyici))
        yukleyici.exec_module(m)
        n = len(m.takvim_oku(gecici))
        if not n:
            raise ValueError('takvimde satır yok')
    except Exception as e:
        os.remove(gecici)
        gunluk(f'TAKVİM KURULMADI {kimlik}: {e}')
        bir_kez(d, f'takvim-bozuk/{kimlik}', 'Gece takvimi okunamadı, eskisi kullanılıyor', str(e)[:300])
        return 'bozuk'
    os.replace(gecici, TAKVIM)
    gunluk(f'TAKVİM {kimlik} kuruldu ({n} satır)')
    haber('Gece takvimi güncellendi', f'{n} satır.', oncelik=2)
    return 'kuruldu'


def _oku(yol):
    try:
        with open(yol, 'rb') as f:
            return f.read()
    except OSError:
        return None


def _yaz(yol, veri, kip):
    gecici = yol + '.yeni'
    with open(gecici, 'wb') as f:
        f.write(veri)
    os.chmod(gecici, kip)
    os.replace(gecici, yol)


def kendini_guncelle(d):
    """Depodaki güncelleyici kurulu olandan farklıysa önce dener, geçerse yerine koyar (eskisi yedekte)."""
    kaynak = os.path.join(EV, SITE, 'sunucu', 'guncelle')
    yeni_prog, yeni_liste = _oku(os.path.join(kaynak, 'guncelle.py')), _oku(os.path.join(kaynak, 'projeler.txt'))
    eski_prog, eski_liste = _oku(PROGRAM), _oku(LISTE)
    if not yeni_prog or not yeni_liste or (yeni_prog, yeni_liste) == (eski_prog, eski_liste):
        return 'güncel'
    kimlik = hashlib.sha256(yeni_prog + b'\0' + yeni_liste).hexdigest()[:12]
    kendi = d.setdefault('kendi', {})
    if kimlik in kendi.get('kotu', []):
        return 'kötü işaretli'
    aday = os.path.join(KOK, 'aday')
    os.makedirs(aday, exist_ok=True)
    _yaz(os.path.join(aday, 'guncelle.py'), yeni_prog, 0o700)
    _yaz(os.path.join(aday, 'projeler.txt'), yeni_liste, 0o644)
    kod, c = calistir(['env', f'GUNCELLE_LISTE={aday}/projeler.txt', f'GUNCELLE_EV={EV}', f'GUNCELLE_KOK={KOK}',
                       sys.executable, '-I', os.path.join(aday, 'guncelle.py'), 'sinama'], sure=60)
    if kod != 0 or 'SINAMA TAMAM' not in c:
        kendi.setdefault('kotu', []).append(kimlik)
        gunluk(f'GÜNCELLEYİCİ {kimlik} denemesi geçmedi, eskisi çalışıyor: {c.strip()[-200:]}')
        bir_kez(d, f'kendi-bozuk/{kimlik}', 'Güncelleyicinin yeni sürümü denemeyi geçmedi, eskisi çalışıyor',
                c.strip()[-300:])
        return 'deneme geçmedi'
    yedek = os.path.join(KOK, 'yedek')
    os.makedirs(yedek, exist_ok=True)
    if eski_prog:
        _yaz(os.path.join(yedek, 'ysf-guncelle'), eski_prog, 0o755)
    if eski_liste:
        _yaz(os.path.join(yedek, 'projeler.txt'), eski_liste, 0o644)
    _yaz(PROGRAM, yeni_prog, 0o755)
    _yaz(LISTE, yeni_liste, 0o644)
    kendi.update(surum=kimlik, zaman=simdi().isoformat(timespec='minutes'), deneme=True)
    gunluk(f'GÜNCELLEYİCİ {kimlik} kuruldu; ilk turu bekleniyor')
    haber('Güncelleyici kendini güncelledi', f'{kimlik}: deneme geçti. İlk turu hata verirse eskiye döner.', oncelik=2)
    return 'kuruldu'


def geri_don(neden):
    """Yeni sürümün ilk turu hata verdiyse yedeği geri koyar. True: geri dönüldü."""
    d = durum_oku()
    kendi = d.get('kendi', {})
    yedek = os.path.join(KOK, 'yedek')
    eski_prog, eski_liste = _oku(os.path.join(yedek, 'ysf-guncelle')), _oku(os.path.join(yedek, 'projeler.txt'))
    if not kendi.get('deneme') or not eski_prog:
        return False
    _yaz(PROGRAM, eski_prog, 0o755)
    if eski_liste:
        _yaz(LISTE, eski_liste, 0o644)
    kendi['deneme'] = False
    kendi.setdefault('kotu', []).append(kendi.get('surum', '?'))
    d['kendi'] = kendi
    gunluk(f'GÜNCELLEYİCİ {kendi.get("surum")} ilk turda hata verdi, eskisine dönüldü: {neden[:200]}')
    haber('Güncelleyicinin yeni sürümü hata verdi, eskisine dönüldü', neden[:300], oncelik=4)
    durum_yaz(d)
    return True


def sinama():
    """Aday sürümün kendini denemesi: kurulum yapmaz, yalnız okur."""
    pr = projeler_oku()
    eksik = [p['betik'] for p in pr if not os.path.isfile(os.path.join(EV, SITE, 'sunucu', p['betik']))]
    if eksik:
        print('Eksik kurulum betiği: ' + ', '.join(eksik))
        return 1
    durum_oku()
    print(f'SINAMA TAMAM {len(pr)} proje')
    return 0


def haftalik_temizlik(d):
    """Haftada bir, etiketsiz kalmış eski imajları ve derleme önbelleğini siler (YSF-08, 24 Aralık 2026). Her güncelleme eskisini
    diskte bırakıyordu; disk dolunca veritabanı ve yedek durur. Kullanılan imaj, etiketli imaj ve birimler (veri) silinmez;
    son 7 günün imajları elle geri dönüş için kalır."""
    son = d.get('temizlik')
    if son and simdi() - dt.datetime.fromisoformat(son) < dt.timedelta(days=7):
        return
    d['temizlik'] = simdi().isoformat(timespec='seconds')
    for ne, args in (('imaj', ['docker', 'image', 'prune', '-f', '--filter', 'until=168h']),
                     ('derleme önbelleği', ['docker', 'builder', 'prune', '-f', '--filter', 'until=168h'])):
        kod, c = calistir(args, sure=600)
        son_satir = (c.strip().splitlines() or [''])[-1][:120]
        gunluk(f'TEMİZLİK {ne}: {son_satir}' if kod == 0 else f'HATA temizlik {ne}: {son_satir}')


def eski_kayit(gun):
    klasor = os.path.join(KOK, 'kayit')
    sinir = time.time() - gun * 86400
    for ad in os.listdir(klasor) if os.path.isdir(klasor) else []:
        yol = os.path.join(klasor, ad)
        if os.path.getmtime(yol) < sinir:
            os.remove(yol)


def tur():
    d = durum_oku()
    d['son_tur'] = simdi().isoformat(timespec='seconds')
    if os.path.exists(os.path.join(KOK, 'durdur')):
        durum_yaz(d)
        return 0
    eski_kayit(30)
    site_yol = os.path.join(EV, SITE)
    if 'olcum_taban' not in d:  # ilk tur: ölçüm servisi şu anki sürümüyle kurulu sayılır
        d['olcum_taban'] = yerel_sha(site_yol)
    if not site_guncelle(d):
        durum_yaz(d)
        return 0
    try:
        kendini_guncelle(d)
    except Exception as e:  # kendini güncelleyemezse eskisiyle devam eder
        gunluk(f'HATA güncelleyici: {type(e).__name__}: {e}')
    try:
        takvim_kur(d)
    except Exception as e:  # takvim hatası kurulumları durdurmasın
        gunluk(f'HATA takvim: {type(e).__name__}: {e}')
    for p in projeler_oku():
        try:
            proje_turu(d, p)
        except Exception as e:  # bir projenin hatası ötekileri durdurmasın
            gunluk(f'HATA {p["ad"]}: {type(e).__name__}: {e}')
        durum_yaz(d)
    try:
        haftalik_temizlik(d)
        durum_yaz(d)
    except Exception as e:
        gunluk(f'HATA temizlik: {type(e).__name__}: {e}')
    if d.get('kendi', {}).get('deneme') and d['kendi'].get('surum') != _kurulu_kimlik():
        pass  # bu turu eski sürüm çalıştırdı (yeni sürüm bu turda kuruldu); deneme bir sonraki turda
    elif d.get('kendi', {}).get('deneme'):
        d['kendi']['deneme'] = False
        gunluk(f'GÜNCELLEYİCİ {d["kendi"]["surum"]} ilk turu geçti')
        durum_yaz(d)
    return 0


def _kurulu_kimlik():
    """Bu turu çalıştıran kodun kimliği: dosya açılışta okunur (tur içinde yeni sürüm yerine konsa da bellekteki eskidir)."""
    prog, liste = _ACILIS
    return hashlib.sha256((prog or b'') + b'\0' + (liste or b'')).hexdigest()[:12]


def proje_turu(d, p, zorla=False):
    yol = dizin(p)
    if not os.path.isdir(os.path.join(yol, '.git')) or not imaj(p['kap']):
        return 'kurulu değil'  # ilk kurulum elle (soru sorar, .env yazar)
    if p['yol']:  # aynı depodaki alt servis (ölçüm): yalnız kendi yolu değiştiyse
        taban, simdiki = d['kurulu'].get(p['ad']) or d.get('olcum_taban'), yerel_sha(yol)
        if not simdiki or taban == simdiki:
            return 'güncel'
        dg = degisenler(yol, taban, simdiki) if taban else [p['yol']]
        if dg is not None and not any(f.startswith(p['yol']) for f in dg) and not zorla:
            d['kurulu'][p['ad']] = simdiki
            return 'güncel'
        sha = simdiki
    else:
        sha = uzak_sha(p['depo'])
        if not sha or (sha == yerel_sha(yol) and not zorla):
            return 'güncel'
    if zorla:
        d['kotu'].pop(p['ad'], None)
    elif d['kotu'].get(p['ad']) == sha:
        return 'kötü işaretli'
    else:
        k = kapi_karari(d, p, sha)
        if k == 'hayir':
            d['kotu'][p['ad']] = sha
            d['son'][p['ad']] = {'sha': sha, 'zaman': simdi().isoformat(timespec='minutes'), 'sonuc': 'testler kırmızı, kurulmadı'}
            gunluk(f'ATLANDI {p["ad"]} {sha[:7]}: testler kırmızı')
            bir_kez(d, f'kirmizi/{p["ad"]}/{sha}', f'{p["ad"]}: testler kırmızı, kurulmadı',
                    f'{sha[:7]} canlıya çıkmadı; eski sürüm çalışıyor. Düzeltme gelince kendiliğinden kurulur.')
            return 'testler kırmızı'
        if k != 'evet':
            return 'testler bekleniyor'
    return 'kuruldu' if kur(d, p, sha) else 'bozuk'


# --- komutlar ------------------------------------------------------------------------------------------------------
def goster():
    d = durum_oku()
    durdu = os.path.exists(os.path.join(KOK, 'durdur'))
    print(f'Son tur: {d.get("son_tur", "henüz yok")}' + ('   (DURDURULDU: sudo ysf-guncelle devam)' if durdu else ''))
    k = d.get('kendi', {})
    print(f'Güncelleyici: {_kurulu_kimlik()}' + (f' (kendini güncelledi {k["zaman"]}' + (', ilk turu bekleniyor)' if k.get('deneme') else ')')
                                                if k.get('zaman') else ''))
    for p in projeler_oku():
        yerel = yerel_sha(dizin(p)) if os.path.isdir(os.path.join(dizin(p), '.git')) else None
        son = d['son'].get(p['ad'], {})
        print(f'  {p["ad"]:<13} kurulu {(d["kurulu"].get(p["ad"]) or yerel or "-")[:7]:<8} '
              f'{son.get("zaman", ""):<17} {son.get("sonuc", "")}')
    try:
        with open(os.path.join(KOK, 'gunluk.txt'), encoding='utf-8') as f:
            print('\n' + ''.join(f.readlines()[-12:]), end='')
    except OSError:
        pass
    return 0


def dene():
    sorun = 0
    kod, c = calistir(['git', '--version'], kullanici=True)
    print(('tamam   ' if kod == 0 else 'SORUN   ') + f'{KULLANICI} olarak git: {c.strip()[:60]}')
    sorun += kod != 0
    kod, c = calistir(['sudo', '-n', 'docker', 'ps', '-q'], kullanici=True)
    print(('tamam   ' if kod == 0 else 'SORUN   ') + f'{KULLANICI} şifresiz "sudo docker" (kurulum betikleri için)')
    sorun += kod != 0
    for p in projeler_oku():
        var = os.path.isdir(os.path.join(dizin(p), '.git'))
        kap = imaj(p['kap'])
        uzak = uzak_sha(p['depo'])
        durum = 'tamam  ' if var and kap and uzak else ('atlanır' if not (var and kap) else 'SORUN  ')
        sorun += durum == 'SORUN  '
        print(f'{durum} {p["ad"]:<13} dizin {"var" if var else "yok"}, kap {"var" if kap else "yok"}, '
              f'GitHub {"okundu" if uzak else "OKUNAMADI"}')
    kod, _ = istek(f'/repos/{SAHIP}/{SITE}/actions/runs?per_page=1')
    print(('tamam   ' if kod == 200 else 'SORUN   ') + f'GitHub test sonuçları okunuyor (HTTP {kod})')
    sorun += kod != 200
    haber('Güncelleyici deneme bildirimi', f'{sorun} sorun.', oncelik=2)
    print(f'{sorun} sorun. "atlanır": sunucuda kurulu değil (ilk kurulum elle yapılır).')
    return 1 if sorun else 0


def kilitli(is_):
    os.makedirs(KOK, exist_ok=True)
    with open(os.path.join(KOK, 'kilit'), 'w') as k:
        try:
            fcntl.flock(k, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print('Başka bir tur sürüyor; bu tur atlandı.')
            return 0
        return is_()


def ortam_dosyasi(yol):
    try:
        with open(yol, encoding='utf-8') as f:
            for s in f.read().splitlines():
                s = s.strip()
                if s and not s.startswith('#') and '=' in s:
                    k, v = s.split('=', 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"\''))
    except OSError:
        pass


def main(argv):
    ortam_dosyasi('/etc/ysf-nobetci.env')
    ortam_dosyasi(os.environ.get('GUNCELLE_ENV', '/etc/ysf-tetik.env'))  # aynı GitHub anahtarı (Actions okuma)
    if not argv:
        try:
            return kilitli(tur)
        except Exception as e:  # yeni kurulmuş sürüm ilk turunda düştüyse eskisine dön
            if geri_don(f'{type(e).__name__}: {e}'):
                return 1
            raise
    if argv[0] == 'sinama':
        return sinama()
    if argv[0] == 'durum':
        return goster()
    if argv[0] == 'dene':
        return dene()
    if argv[0] in ('durdur', 'devam'):
        os.makedirs(KOK, exist_ok=True)
        dosya = os.path.join(KOK, 'durdur')
        if argv[0] == 'durdur':
            open(dosya, 'w').close()
            print('Kendiliğinden kurulum durduruldu. Açmak için: sudo ysf-guncelle devam')
        else:
            if os.path.exists(dosya):
                os.remove(dosya)
            print('Kendiliğinden kurulum açık (5 dakikada bir).')
        return 0
    if argv[0] == 'simdi' and len(argv) == 2:
        p = next((x for x in projeler_oku() if x['ad'] == argv[1]), None)
        if not p:
            print('Bilinmeyen ad. Adlar: ' + ', '.join(x['ad'] for x in projeler_oku()))
            return 2

        def is_():
            d = durum_oku()
            sonuc = proje_turu(d, p, zorla=True)
            durum_yaz(d)
            print(f'{p["ad"]}: {sonuc}')
            return 0 if sonuc in ('kuruldu', 'güncel') else 1
        return kilitli(is_)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
