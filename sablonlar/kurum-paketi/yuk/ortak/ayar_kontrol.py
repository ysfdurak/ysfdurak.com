#!/usr/bin/env python3
"""Ortak yük testinin kap ayarı, projenin gerçek kurulum ayarıyla aynı mı? (Aralık 2026)

Neden: 9 Aralık gece testinde Pusula 1000 kişide "JavaScript heap out of memory" ile düştü. Kod değil, test ayarı
yanlıştı: projeler.json Pusula'yı 512m kapta ve NODE_OPTIONS'sız açıyordu; canlıda 1g kap ve 768 MB Node yığını var.
Test canlıyı ölçmüyordu ve kimse fark etmedi (hata defteri). Bu denetim her yük testinden önce farkı yakalar.

Karşılaştırılan (projeler.json kaydı ↔ depodaki compose dosyası):
  - bellek sınırı: "mem" ↔ mem_limit
  - Node yığını: env.NODE_OPTIONS içindeki --max-old-space-size ↔ compose'taki aynı ayar (biri varsa öteki de olmalı)
Kaynak dosya: "-kurum" kayıtları ve kurum Dockerfile'ıyla kurulanlar (dockerfile: kurulum/...) → kurulum/compose.yml;
"klasor" verilen (ör. ysfdurak.com/sunucu/olcum) → <klasor>/compose.yml; ötekiler → deploy/docker-compose.ortak.yml
(canlı VPS). Kayıtta "ayar_kaynagi" alanı bunu değiştirir.

Ek denetimler (20 Aralık 2026):
  - kurum_tohum: komut `node|python tools/<betik>` biçiminde olur, yalnız "$DEGISKEN" argüman alır ve betik projenin
    deposunda vardır. Neden: nabiz-kurum tohumu burada kişi koduyla yazılıydı (`node server/pin.js K-AKOC ...`); Nabız
    #65 şef rolünü taşıyınca kişi listeden çıktı, gece testi iki kipte düştü, Nabız'ın kendi testleri göremedi. Veriye
    bağlı seçim (kişi, rol, kayıt) projenin kendi betiğinde ve kendi testinde durur.
  - kapasite ayarı: kaydın env'indeki sayısal her değer projenin .env.example dosyasındakiyle karşılaştırılır; fark
    varsa kayıtta "ayar_farki": {"ANAHTAR": "gerekçe"} yazmalı. Neden: Zimmet demosu DEMO_MAX=5000 ile ölçüldü (canlı
    200); bellekte 200 alan tutulduğu için önbellek taştı, komşu kipte p95 535 ms çıktı ve canlı sinyali sanıldı.
    Gerekçeli farklar ::notice:: olarak yazılır: sabah raporu o projenin demo sonucunu "canlıda olmayan yük" diye okur.

  - kişi aralığı (26 Aralık 2026): kaydın "kisi" aralığı (ör. sicil=20001-21000) en az yük testinin sanal kullanıcı sayısı
    kadar kişi içerir; tohum aralığı YUK_KISI olarak alır. Neden: zimmet-kurum'da 600 sicil 1000 sanal kullanıcıya
    dağıtıldı; aynı sicili paylaşan iki sanal kullanıcı aynı teslimi aldı ve ikisi de iade etti (komşu kipinde POST
    /api/iade 57 hata: 409 "zaten iade edilmiş", 403 "senin üzerinde değil"). Uygulama doğruydu, test aynı kişiyi iki
    tablette aynı anda oynatıyordu.

Kullanım:
  python3 ayar_kontrol.py                 # depolar GitHub'dan (raw) okunur; fark varsa çıkış 1
  python3 ayar_kontrol.py --yerel KLASOR  # depolar KLASOR/<depo-adı>/ altında klonlu (test ve çevrimdışı)
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(os.path.dirname(BURASI)))  # ysfdurak.com deposu


def mb(deger):
    """'512m', '1g', '768M', '2G', 768 → MB (int); okunamazsa None"""
    if deger is None:
        return None
    m = re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*([kKmMgG]?)[bB]?\s*', str(deger))
    if not m:
        return None
    n, b = float(m.group(1)), m.group(2).lower()
    return int(round(n / 1024 if b == 'k' else n * 1024 if b == 'g' else n))


def yigin(metin):
    m = re.search(r'--max-old-space-size=(\d+)', metin or '')
    return int(m.group(1)) if m else None


def kaynak_yolu(ad, kayit):
    if kayit.get('ayar_kaynagi'):
        return kayit['ayar_kaynagi']
    if kayit.get('klasor'):
        return kayit['klasor'].rstrip('/') + '/compose.yml'
    if ad.endswith('-kurum') or str(kayit.get('dockerfile', '')).startswith('kurulum/'):
        return 'kurulum/compose.yml'
    return 'deploy/docker-compose.ortak.yml'


def servis_ayari(metin, kap):
    """compose metninden (YAML ayrıştırıcısız, girinti ile) servis bloklarını çıkarır; kap adıyla eşleşeni,
    yoksa mem_limit'i olan ilk servisi döndürür: (mem_limit, max-old-space-size)"""
    bloklar, ad, satirlar, servislerde = {}, None, [], False
    for s in (metin or '').splitlines():
        if re.match(r'^services:\s*$', s):
            servislerde = True
            continue
        if servislerde and re.match(r'^\S', s):
            servislerde = False
        if not servislerde:
            continue
        m = re.match(r'^  ([A-Za-z0-9_.-]+):\s*$', s)
        if m:
            if ad:
                bloklar[ad] = '\n'.join(satirlar)
            ad, satirlar = m.group(1), []
        elif ad:
            satirlar.append(s)
    if ad:
        bloklar[ad] = '\n'.join(satirlar)

    def ayar(b):
        m = re.search(r'^\s+mem_limit:\s*["\']?([^"\'\s#]+)', b, re.M)
        cn = re.search(r'^\s+container_name:\s*["\']?([^"\'\s#]+)', b, re.M)
        return (m.group(1) if m else None), yigin(b), (cn.group(1) if cn else None)
    for a, b in bloklar.items():
        _, _, cn = ayar(b)
        if kap in (a, cn):
            return ayar(b)[:2]
    for b in bloklar.values():
        if ayar(b)[0]:
            return ayar(b)[:2]
    return None, None


class Okunamadi(Exception):
    """Ağ aksaması: dosyanın olup olmadığı bilinmiyor (404 değil)."""


def oku(depo, yol, yerel, aksamada_hata=False):
    """Dosya metni; yoksa (404) None. Ağ aksaması üç kez denenir, yine olmazsa None ya da (aksamada_hata) Okunamadi.
    25 Aralık 2026: aynı dakikada başlatılan dört yük testinin ikisinde plan adımı raw.githubusercontent.com'dan okuyamadı;
    okunamayan kurum tohumu "depoda yok" farkı sayıldı ve yük testi hiç koşmadı (koşu 51786536257, 51794256033)."""
    if depo.endswith('/ysfdurak.com') and os.path.isfile(os.path.join(KOK, yol)):
        return open(os.path.join(KOK, yol), encoding='utf-8').read()
    if yerel:
        p = os.path.join(yerel, depo.split('/')[-1], yol)
        return open(p, encoding='utf-8').read() if os.path.isfile(p) else None
    son = None
    for deneme in range(3):
        try:
            with urllib.request.urlopen(f'https://raw.githubusercontent.com/{depo}/HEAD/{yol}', timeout=20) as r:
                return r.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            son = e
        except Exception as e:  # noqa: BLE001 (zaman aşımı, bağlantı)
            son = e
        time.sleep(2 * (deneme + 1))
    if aksamada_hata:
        raise Okunamadi(f'{depo}/{yol}: {son}')
    return None


TOHUM_BICIMI = re.compile(r'^(?:node|python3?) (tools/[\w./-]+\.(?:mjs|cjs|js|py))(?: "\$[A-Z][A-Z0-9_]*")*$')


def tohum_denetle(ad, k, yerel):
    """kurum_tohum: proje deposundaki tools/ betiği, sabit argümansız. Döner: fark listesi"""
    komut = k.get('kurum_tohum')
    if not komut:
        return []
    m = TOHUM_BICIMI.match(komut.strip())
    if not m:
        return [f'{ad}: kurum_tohum "{komut}" proje deposundaki tools/ betiği değil ya da sabit argüman (kişi kodu, '
                f'kayıt no) içeriyor; seçimi projenin tools/yuk-kurum-tohum.* betiğine taşı, o depoda testle kilitle']
    try:
        metin = oku(k['depo'], m.group(1), yerel, aksamada_hata=True)
    except Okunamadi as e:  # ağ aksaması "betik yok" farkı değildir: uyarı, yük testi koşar
        print(f'::warning::Ayar kaynağı okunamadı: {ad}: kurum_tohum betiği {e}')
        return []
    if metin is None:
        return [f'{ad}: kurum_tohum betiği {k["depo"]}/{m.group(1)} depoda yok (test kabına tools/ kopyalanır)']
    return []


def env_ornegi(ad, k, yerel):
    """projenin .env.example değerleri {ANAHTAR: değer}; '-kurum' kayıtları önce kurulum/.env.example'a bakar"""
    yollar = (['kurulum/.env.example'] if ad.endswith('-kurum') else []) + ['.env.example', 'deploy/.env.example']
    for yol in yollar:
        metin = oku(k['depo'], yol, yerel)
        if metin is not None:
            d = {}
            for s in metin.splitlines():
                mm = re.match(r'^\s*#?\s*([A-Z_][A-Z0-9_]*)=(\S*)', s)
                if mm:
                    d.setdefault(mm.group(1), mm.group(2).strip('"\''))
            return yol, d
    return None, {}


def kapasite_denetle(ad, k, yerel):
    """sayısal env farkları: (gerekçesiz fark listesi, gerekçeli not listesi)"""
    env = {a: str(v) for a, v in (k.get('env') or {}).items() if re.fullmatch(r'\d+', str(v))}
    if not env:
        return [], []
    yol, ornek = env_ornegi(ad, k, yerel)
    gerekce = k.get('ayar_farki') or {}
    fark, notlar = [], []
    for a, v in env.items():
        if a not in ornek or ornek[a] == v:
            continue
        if gerekce.get(a):
            notlar.append(f'{ad}: {a} test {v} ↔ canlı örnek {ornek[a]} ({gerekce[a]})')
        else:
            fark.append(f'{ad}: {a} test {v} ↔ {yol} {ornek[a]}; bilerek farklıysa kayda "ayar_farki": {{"{a}": "gerekçe"}} yaz')
    return fark, notlar


KISI_BICIMI = re.compile(r'^(\w+)=(\d+)-(\d+)$')


def kisi_denetle(ad, k, kullanici):
    """"kisi" aralığı: her sanal kullanıcı ayrı kişi olmalı. Döner: fark listesi"""
    deger = k.get('kisi')
    if not deger:
        return []
    m = KISI_BICIMI.match(str(deger))
    if not m or int(m.group(3)) < int(m.group(2)):
        return [f'{ad}: kisi "{deger}" "<alan>=<ilk>-<son>" biçiminde değil']
    n = int(m.group(3)) - int(m.group(2)) + 1
    if n < kullanici:
        return [f'{ad}: kisi aralığı {n} kişi, yük testi {kullanici} sanal kullanıcı: aynı kişiyi birden çok sanal kullanıcı '
                f'oynatır (aynı teslim iki kez iade edilir); aralığı en az {kullanici} kişiye büyüt (tohum YUK_KISI\'dan okur)']
    return []


def denetle(projeler, yerel=None, notlar=None, kullanici=None):
    fark, okunamadi = [], []
    kullanici = kullanici or int(os.environ.get('KULLANICI') or 1000)  # calistir.sh varsayılanı
    for ad, k in projeler.items():
        fark += tohum_denetle(ad, k, yerel)
        fark += kisi_denetle(ad, k, kullanici)
        f, n = kapasite_denetle(ad, k, yerel)
        fark += f
        if notlar is not None:
            notlar += n
        yol = kaynak_yolu(ad, k)
        metin = oku(k['depo'], yol, yerel)
        if metin is None:
            okunamadi.append(f'{ad}: {k["depo"]}/{yol} okunamadı')
            continue
        mem, yg = servis_ayari(metin, k.get('kap', ad))
        test_mem, test_yg = mb(k.get('mem')), yigin((k.get('env') or {}).get('NODE_OPTIONS'))
        if mem is None:
            okunamadi.append(f'{ad}: {yol} içinde mem_limit yok')
        elif mb(mem) != test_mem:
            fark.append(f'{ad}: bellek test {k.get("mem")} ↔ {yol} {mem}')
        if yg != test_yg:
            fark.append(f'{ad}: Node yığını test {test_yg or "yok"} ↔ {yol} {yg or "yok"} (--max-old-space-size)')
    return fark, okunamadi


def main():
    yerel = sys.argv[sys.argv.index('--yerel') + 1] if '--yerel' in sys.argv else None
    projeler = json.load(open(os.path.join(BURASI, 'projeler.json'), encoding='utf-8'))['projeler']
    notlar = []
    fark, okunamadi = denetle(projeler, yerel, notlar)
    for x in notlar:
        print(f'::notice::Bilinçli test ayarı farkı: {x}')
    for x in okunamadi:
        print(f'::warning::Ayar kaynağı okunamadı: {x}')
    for x in fark:
        print(f'::error::Yük testi ayarı kurulumdan farklı: {x}')
    print(f'{len(projeler)} kayıt: {len(fark)} fark, {len(okunamadi)} okunamadı.')
    sys.exit(1 if fark else 0)


if __name__ == '__main__':
    main()
