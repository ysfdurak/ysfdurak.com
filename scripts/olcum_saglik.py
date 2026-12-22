"""Ölçüm sağlığı: "kimse gelmedi" ile "ölçüm bozuldu" ayrımı (18 Aralık 2026).

Ölçülen her projeyi (sunucu/olcum/projeler.json: adresi olan, kendi ölçümü olmayan) gerçek Chromium ile
?olcum=sentetik&c=<çalışma no> adresinden açar. Sayfadaki olcum.js kaydı ölçüm sunucusuna gönderir; betik sonra
sunucudan hangi projelerin kaydının ulaştığını okur. Ulaşmayan proje için "olcum-kesintisi" issue'su açılır
(GitHub e-postayla haber verir), düzelince kapanır.

Yakaladığı kopmalar: olcum.js yüklenmiyor, CSP betiği ya da bağlantıyı engelliyor, proje adı yanlış ya da
projeler.json'dan düştü, köken/adres denetimi reddediyor, sunucu ya da veritabanı kapalı.
Sentetik kayıt ayrı tabloya yazılır; ziyaretçi sayılarına hiçbir zaman girmez (sunucu/olcum/src/sentetik.js).

Ortam: OLCUM_SENTETIK_ANAHTARI (zorunlu), GITHUB_TOKEN + GITHUB_REPOSITORY (issue için), ISSUE_AC=false (deneme),
       OLCUM_ADRES (varsayılan https://olcum.ysfdurak.com), SADECE=ivme,site (yalnız bu projeler).
Yerelde:  OLCUM_SENTETIK_ANAHTARI=... python3 scripts/olcum_saglik.py
"""
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent
ADRES = os.environ.get('OLCUM_ADRES', 'https://olcum.ysfdurak.com').rstrip('/')
ANAHTAR = os.environ.get('OLCUM_SENTETIK_ANAHTARI', '')
ETIKET = 'olcum-kesintisi'
# Ziyaret edilecek sayfa: çoğu proje kökte; site Türkçe ana sayfada ölçülür (kök yönlendirir). Kesit uygulamaları aynı
# alan adında ayrı klasörlerdedir; yolları yazılmayınca hepsi ana sayfayı açıp yanlış alarm verdi (21 Aralık 2026).
YOL = {'site': '/tr/', 'kesit-sql': '/sql/', 'kesit-powerbi': '/powerbi/', 'kesit-python': '/python/',
       'kesit-istatistik': '/istatistik/', 'kesit-excel': '/excel/'}
TARAYICI = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/150.0 Safari/537.36 ysfdurak-olcum-saglik'


def hedefler():
    p = json.loads((KOK / 'sunucu/olcum/projeler.json').read_text(encoding='utf-8'))
    sadece = {x for x in os.environ.get('SADECE', '').split(',') if x}
    sonuc = []
    for ad, a in p.items():
        if ad.startswith('_'):
            continue
        a = {**p[a['kopya']], **a} if a.get('kopya') else a
        if a.get('dis') or not a.get('adres') or (sadece and ad not in sadece):
            continue
        sonuc.append({'proje': ad, 'ad': a.get('ad', ad), 'url': a['adres'].rstrip('/') + YOL.get(ad, '/')})
    adresler = [s['url'] for s in sonuc]
    ayni = sorted({u for u in adresler if adresler.count(u) > 1})
    if ayni:
        raise SystemExit(f"Birden çok proje aynı sayfayı açıyor, YOL'a yolları yazılmalı: {', '.join(ayni)}")
    return sonuc


def olcum(yol, yontem='GET'):
    r = urllib.request.Request(ADRES + yol, method=yontem, headers={'Authorization': f'Bearer {ANAHTAR}', 'User-Agent': TARAYICI})
    with urllib.request.urlopen(r, timeout=20) as y:
        return json.loads(y.read())


def gonderen(istek):
    """Kaydın hangi proje adına gittiği."""
    try:
        return json.loads(istek.post_data or '{}').get('p')
    except ValueError:
        return None


def ziyaret(tarayici, h, no):
    """Sayfayı açar; olcum.js'in /v1/sentetik isteğinin yanıt kodunu ve sayfa hatalarını döner."""
    s = tarayici.new_page()
    bilgi = {'yanit': None, 'hata': '', 'gonderen': None}
    s.on('response', lambda r: bilgi.update(yanit=r.status) if r.url.endswith('/v1/sentetik') else None)
    s.on('request', lambda r: bilgi.update(gonderen=gonderen(r)) if r.method == 'POST' and r.url.endswith('/v1/sentetik') else None)
    try:
        s.goto(f"{h['url']}?olcum=sentetik&c={no}", wait_until='load', timeout=30000)
        s.mouse.wheel(0, 300)
        s.wait_for_timeout(4000)
        bilgi['olcumYuklu'] = s.evaluate("!!(window.olcum && window.olcum.surum)")
    except Exception as e:  # noqa: BLE001  ağ ya da zaman aşımı: sonuç tablosunda neden olarak görünür
        bilgi['hata'] = str(e).splitlines()[0][:160]
    finally:
        s.close()
    return bilgi


def neden(h, b, kayit):
    if kayit:
        return 'kayıt ulaştı' + (f" (ekran: {kayit['ekran']})" if kayit.get('ekran') else ' (ekran adı boş)')
    if b.get('hata'):
        return f"sayfa açılamadı: {b['hata']}"
    if not b.get('olcumYuklu'):
        return 'olcum.js sayfada çalışmıyor (yüklenmedi ya da CSP engelledi)'
    if b.get('yanit') is None:
        return 'olcum.js yüklendi ama sunucuya istek gitmedi (CSP connect-src?)'
    if b['yanit'] != 200:
        return f"sunucu reddetti: HTTP {b['yanit']} (proje adı ya da adres denetimi)"
    if b.get('gonderen') not in (None, h['proje']):
        return f"sayfa kaydı başka proje adına gönderdi: {b['gonderen']} (YOL ya da data-proje yanlış)"
    return 'sunucu kabul etti ama kayıt yok (çalışma süresi doldu ya da veritabanı yazmadı)'


def main(baglam_kur=None):
    """baglam_kur: testlerde tarayıcı bağlamına sahte sayfa yolları eklemek için."""
    if not ANAHTAR:
        print('::warning::OLCUM_SENTETIK_ANAHTARI tanımlı değil; ölçüm sağlığı testi atlandı (kurulum: docs/IZLEME.md).')
        return 0
    liste = hedefler()
    try:
        no = olcum('/v1/sentetik/baslat', 'POST')['calisma']
    except (urllib.error.URLError, KeyError, ValueError) as e:
        sonuclar = [{**h, 'ok': False, 'neden': f'test çalışması açılamadı: {e} (sunucu kapalı ya da anahtar iki tarafta farklı)'} for h in liste]
        return raporla(sonuclar)

    bilgiler = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(user_agent=TARAYICI)
        if baglam_kur:
            baglam_kur(c)
        for h in liste:
            bilgiler[h['proje']] = ziyaret(c, h, no)
        time.sleep(3)
        kayitlar = {k['proje']: k for k in olcum(f'/v1/sentetik/sonuc?c={no}')['kayitlar']}
        # Ulaşmayan proje bir kez daha denenir (geçici ağ sorunu kesinti sayılmasın).
        eksik = [h for h in liste if h['proje'] not in kayitlar]
        for h in eksik:
            bilgiler[h['proje']] = ziyaret(c, h, no)
        if eksik:
            time.sleep(3)
            kayitlar = {k['proje']: k for k in olcum(f'/v1/sentetik/sonuc?c={no}')['kayitlar']}
        b.close()
    sonuclar = [{**h, 'ok': h['proje'] in kayitlar, 'neden': neden(h, bilgiler[h['proje']], kayitlar.get(h['proje']))} for h in liste]
    return raporla(sonuclar)


def raporla(sonuclar):
    sorunlu = [s for s in sonuclar if not s['ok']]
    satirlar = [f"| {'🟢' if s['ok'] else '🔴'} | {s['ad']} | {s['url']} | {s['neden']} |" for s in sonuclar]
    rapor = '\n'.join([
        f"### Ölçüm sağlığı · {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC", '',
        f"{len(sonuclar) - len(sorunlu)} / {len(sonuclar)} projenin ölçümü uçtan uca çalışıyor.", '',
        '| Durum | Proje | Adres | Not |', '| --- | --- | --- | --- |', *satirlar,
    ])
    print(rapor)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
            f.write(rapor + '\n')
    issuelar(sonuclar)
    return 1 if sorunlu else 0


def issuelar(sonuclar):
    token, repo = os.environ.get('GITHUB_TOKEN'), os.environ.get('GITHUB_REPOSITORY')
    if not token or not repo or os.environ.get('ISSUE_AC') == 'false':
        print('\n(Issue işlemi yapılmadı: yerel deneme ya da ISSUE_AC=false.)')
        return

    def api(yol, yontem='GET', govde=None):
        r = urllib.request.Request(f'https://api.github.com/repos/{repo}{yol}', method=yontem,
                                   data=json.dumps(govde).encode() if govde is not None else None,
                                   headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(r, timeout=20) as y:
                return json.loads(y.read() or 'null')
        except urllib.error.HTTPError as e:
            if e.code == 422:  # etiket zaten var
                return None
            raise

    api('/labels', 'POST', {'name': ETIKET, 'color': 'fbca04', 'description': 'Ölçüm uçtan uca çalışmıyor (olcum-saglik)'})
    acik = api(f'/issues?state=open&labels={ETIKET}&per_page=100') or []
    for s in sonuclar:
        isaret = f"<!-- olcum-saglik:{s['proje']} -->"
        issue = next((i for i in acik if isaret in (i.get('body') or '')), None)
        if not s['ok'] and not issue:
            api('/issues', 'POST', {
                'title': f"🔴 Ölçüm kopuk: {s['ad']}",
                'labels': [ETIKET],
                'body': f"{isaret}\n**Adres:** {s['url']}\n**Neden:** {s['neden']}\n**Başlangıç:** {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n\n"
                        'Bu projede ziyaretçi sayısı şu an güvenilir değil: sıfır görünmesi "kimse gelmedi" demek olmayabilir.\n'
                        'İlk bakılacaklar: sayfanın CSP başlığı (`script-src` / `connect-src` olcum.ysfdurak.com içeriyor mu, satır içi '
                        'betik özetleri güncel mi), sayfada `olcum.js` etiketi ve `data-proje` adı, `sunucu/olcum/projeler.json` kaydı.\n'
                        'Düzelince bu kayıt kendiliğinden kapanır. Ayrıntı: docs/IZLEME.md → Ölçüm sağlığı',
            })
            print(f"Issue açıldı: {s['ad']}")
        elif s['ok'] and issue:
            api(f"/issues/{issue['number']}/comments", 'POST', {'body': '🟢 Ölçüm yeniden uçtan uca çalışıyor.'})
            api(f"/issues/{issue['number']}", 'PATCH', {'state': 'closed', 'state_reason': 'completed'})
            print(f"Issue kapandı: {s['ad']}")


if __name__ == '__main__':
    sys.exit(main())
