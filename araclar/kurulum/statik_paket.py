#!/usr/bin/env python3
"""Statik (tarayıcıda çalışan) bir projeden kurum kurulum paketi klasörü hazırlar.

Kullanım:
  python3 araclar/kurulum/statik_paket.py <kaynak-klasör> <hedef-klasör> --ad "Kıyas" --surum 0.1.2 [--kurulum KURULUM.md]

Ne yapar (docs/KURUMA_HAZIR.md, statik proje yolu):
  1. Yayın klasörünü kopyalar (gizli dosyalar, node_modules, testler ve Cloudflare'e özgü dosyalar hariç).
  2. Kurum kipi: ortak ölçüm (olcum.ysfdurak.com) betiklerini ve CSP'deki adresini çıkarır. Kurum kopyası dışarıya
     ölçüm göndermez; bu kural paket içindeki DIS-BAGLANTILAR.md ile ve test_statik_paket.py ile kanıtlanır.
  3. Cloudflare'in _headers dosyasındaki güvenlik başlıklarını IIS (web.config) ve nginx (nginx-ornek.conf) biçimine çevirir.
  4. Sayfaların yüklediği dış adresleri (betik, stil, font, veri) DIS-BAGLANTILAR.md'ye yazar: BT "internetsiz çalışır mı,
     neye izin vermeliyim?" sorusunun cevabı.
  5. KURULUM.md'yi ve lisansı (LICENSE.md ya da LICENSE; Apache-2.0'da NOTICE da) pakete koyar; lisans yoksa durur.
Çıkış: 0 tamam · 1 hata (ölçüm kalıntısı bulunduysa da 1: paket kuruma gidemez).
"""
import argparse
import base64
import hashlib
import os
import re
import shutil
import sys

ATLA_KLASOR = {'dist', 'node_modules', '.git', '.github', 'tests', 'test', '.wrangler', '__pycache__', 'tools', 'araclar'}
# release-manifest.json: Kesit depolarının CI özeti, uygulama yüklemez; notlarında ölçümün adı geçince paket duruyordu (22 Aralık 2026)
ATLA_DOSYA = {'wrangler.jsonc', 'wrangler.toml', '_redirects', '.DS_Store', 'package-lock.json', 'release-manifest.json'}
METIN = ('.html', '.htm', '.js', '.mjs', '.css', '.json', '.webmanifest', '.svg', '.txt', '.md')
OLCUM_BETIK = re.compile(r'<script\b[^>]*\bsrc=["\'][^"\']*(olcum\.ysfdurak\.com|/olcum\.js|olcum\.js|olcum-ders\.js)[^"\']*["\'][^>]*>\s*</script>', re.I)
# Kesit bağlayıcısı (sablonlar/olcum-ders, 21 Aralık 2026) da yükleyici gibi boşaltılır.
YUKLEYICI = ('olcum.js', 'olcum-ders.js')
OLCUM_ADRES = re.compile(r'\s*https://olcum\.ysfdurak\.com')
# Kurum kopyasında dışarıya veri gönderen üçüncü taraf betikler de çıkar: sayaç (GoatCounter vb.) ve yorum (giscus)
IZLEME = re.compile(r'<script\b[^>]*\b(?:src|data-goatcounter)=["\'][^"\']*(gc\.zgo\.at|goatcounter|giscus\.app|plausible\.io|googletagmanager|google-analytics)[^"\']*["\'][^>]*>\s*</script>', re.I)
IZLEME_ADRES = re.compile(r'\s*https://(?:[a-z0-9-]+\.)?(?:gc\.zgo\.at|goatcounter\.com|giscus\.app)')
OLCUM_ICERIK = re.compile(r'olcum\.ysfdurak\.com')
KALINTI = re.compile(r'olcum\.ysfdurak\.com|gc\.zgo\.at|goatcounter\.com|giscus\.app')
KENDI = re.compile(r'(^|\.)ysfdurak\.(com|github\.io)$')
# Sayfa yükü olan adresler: src=, <link ... href=> (stil, ikon, önyükleme), url(), import()/fetch(), cdn adresleri.
# <a href> gezinme bağlantısıdır (ders kaynağı, belge), yük değil; sayılmaz.
DIS = re.compile(r'''\bsrc=["'](https?://[^"'#?]+)|<link\b[^>]*\bhref=["'](https?://[^"'#?]+)|url\(\s*["']?(https?://[^"')]+)|(?:import|fetch)\(\s*["'`](https?://[^"'`]+)|["'](https?://cdn\.[^"']+)''')
MIME = {'.webmanifest': 'application/manifest+json', '.wasm': 'application/wasm', '.json': 'application/json',
        '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.avif': 'image/avif',
        '.whl': 'application/octet-stream'}   # IIS tanımadığı uzantıya 404 verir (Kesit Python paketleri)


def kopyala(kaynak, hedef):
    for kok, klasorler, dosyalar in os.walk(kaynak):
        klasorler[:] = [k for k in klasorler if k not in ATLA_KLASOR and not k.startswith('.')]
        goreli = os.path.relpath(kok, kaynak)
        os.makedirs(os.path.join(hedef, goreli), exist_ok=True)
        for d in dosyalar:
            if d in ATLA_DOSYA or d.startswith('.') or d.endswith(('.pyc', '.map')):
                continue
            shutil.copy2(os.path.join(kok, d), os.path.join(hedef, goreli, d))


SATIR_ICI = re.compile(r'<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script[^>]*>', re.I | re.S)


def _ozet(betik):
    return base64.b64encode(hashlib.sha256(betik.encode('utf-8', 'surrogateescape')).digest()).decode()


def ozetleri_yenile(eski, yeni):
    """CSP satır içi betiği SHA-256 özetiyle tanır. Betiğin içinden ölçüm adresi çıkınca özet değişir ve tarayıcı betiği
    hiç çalıştırmaz: Kesit SQL paketi "yükleniyor" ekranında kalıyordu (22 Aralık 2026)."""
    a, b = SATIR_ICI.findall(eski), SATIR_ICI.findall(yeni)
    if len(a) == len(b):
        for x, y in zip(a, b):
            if x != y:
                yeni = yeni.replace(_ozet(x), _ozet(y))
    return yeni


def olcumu_cikar(hedef):
    degisen = []
    for kok, _, dosyalar in os.walk(hedef):
        for d in dosyalar:
            yol = os.path.join(kok, d)
            if d in YUKLEYICI:
                # Yükleyici dosyası boş bir modülle değiştirilir: başka bir betik onu içe aktarıyorsa kırılmasın
                open(yol, 'w', encoding='utf-8').write('// Kurum kurulumunda ortak ölçüm kapalıdır (statik_paket.py).\n')
                degisen.append(os.path.relpath(yol, hedef))
                continue
            if not d.endswith(METIN) and d != '_headers':
                continue
            t = open(yol, encoding='utf-8', errors='surrogateescape').read()
            y = OLCUM_BETIK.sub('', t)
            y = OLCUM_ADRES.sub('', y)
            y = IZLEME.sub('', y)
            y = IZLEME_ADRES.sub('', y)
            if y != t:
                y = ozetleri_yenile(t, y)
                open(yol, 'w', encoding='utf-8', errors='surrogateescape').write(y)
                degisen.append(os.path.relpath(yol, hedef))
    return degisen


# Ağ isteği göndermeyen geri bildirim şablonu (sablonlar/geri-bildirim) açıklamasında ortak ölçümün adını anar; bu
# kopya kalıntı sayılmaz (14 Aralık 2026: Kıvılcım kurum paketi bu yüzden kalıntı diye durdu). Bayt bayt karşılaştırma
# şablon her güncellendiğinde eski kopyaları yeniden durduruyordu: ad yalnız yorum satırlarında geçiyorsa geçer, kodda
# geçiyorsa (değiştirilmiş kopya) yine durdurur.
def sablon_kopyasi(yol):
    if os.path.basename(yol) != 'geri-bildirim.js':
        return False
    try:
        satirlar = open(yol, encoding='utf-8', errors='ignore').read().splitlines()
    except OSError:
        return False
    if not any('Kaynak: ysfdurak.com/sablonlar/geri-bildirim' in s for s in satirlar[:5]):
        return False
    kod = [s for s in satirlar if not s.strip().startswith(('//', '*', '/*'))]
    return not any(OLCUM_ICERIK.search(s) or IZLEME.search(s) for s in kod)


def kalinti(hedef):
    """Kurum kopyasında kalmaması gerekenler: ortak ölçüm adresi her yerde; üçüncü taraf sayaç/yorum betiği ise
    yalnız doğrudan yüklenen etiket olarak (<script src=...>). Kodda adı geçen ama yalnız ayarda kod girilince
    yüklenen betikler (Kesit: config.js'te GoatCounter/giscus boş) "koşullu" diye DIS-BAGLANTILAR.md'ye yazılır."""
    bul, kosullu = [], set()
    for kok, _, dosyalar in os.walk(hedef):
        for d in dosyalar:
            if d.endswith(METIN) and d not in ('KURULUM.md', 'DIS-BAGLANTILAR.md', 'README.md') and not sablon_kopyasi(os.path.join(kok, d)):
                yol = os.path.relpath(os.path.join(kok, d), hedef)
                t = open(os.path.join(kok, d), encoding='utf-8', errors='ignore').read()
                if OLCUM_ICERIK.search(t) or IZLEME.search(t):
                    bul.append(yol)
                elif KALINTI.search(t):
                    kosullu.add(yol)
    return bul, sorted(kosullu)


def dis_baglantilar(hedef):
    adresler = {}
    for kok, _, dosyalar in os.walk(hedef):
        for d in dosyalar:
            if not d.endswith(('.html', '.htm', '.js', '.mjs', '.css')):
                continue
            t = open(os.path.join(kok, d), encoding='utf-8', errors='ignore').read()
            for m in DIS.finditer(t):
                u = next(g for g in m.groups() if g)
                host = re.match(r'https?://([^/]+)', u).group(1)
                if host in ('www.w3.org', 'schema.org', 'github.com') or KENDI.search(host) or \
                        re.search(r'(^|\.)example(\.|$)|example\.com|@|(^|\.)kotu\.|evil', host):
                    # ders metnindeki örnek adresler (cdn.example.com, kotu.site) yük değildir
                    continue
                adresler.setdefault(host, set()).add(os.path.relpath(os.path.join(kok, d), hedef))
    return adresler


def basliklar(hedef):
    yol = os.path.join(hedef, '_headers')
    if not os.path.exists(yol):
        return {}
    b, blok = {}, None
    for satir in open(yol, encoding='utf-8'):
        if not satir.strip():
            continue
        if not satir[0].isspace():
            blok = satir.strip()
            continue
        if blok == '/*' and ':' in satir:
            k, v = satir.strip().split(':', 1)
            b[k.strip()] = v.strip()
    return b


def iis_nginx(hedef, b):
    ekler = '\n'.join(f'        <add name="{k}" value="{v.replace(chr(34), "&quot;")}" />' for k, v in b.items())
    mime = '\n'.join(f'      <remove fileExtension="{u}" />\n      <mimeMap fileExtension="{u}" mimeType="{m}" />' for u, m in MIME.items())
    open(os.path.join(hedef, 'web.config'), 'w', encoding='utf-8').write(f'''<?xml version="1.0" encoding="utf-8"?>
<!-- IIS için: güvenlik başlıkları ve dosya türleri. Kurum kurulum paketiyle gelir (statik_paket.py). -->
<configuration>
  <system.webServer>
    <staticContent>
{mime}
    </staticContent>
    <httpProtocol>
      <customHeaders>
{ekler}
      </customHeaders>
    </httpProtocol>
  </system.webServer>
</configuration>
''')
    ng = '\n'.join(f'    add_header {k} "{v}" always;' for k, v in b.items())
    tur = '\n'.join(f'        {m} {u[1:]};' for u, m in MIME.items())
    open(os.path.join(hedef, 'nginx-ornek.conf'), 'w', encoding='utf-8').write(f'''# nginx için örnek: kökü bu klasöre çevirin. Kurum kurulum paketiyle gelir (statik_paket.py).
server {{
    listen 443 ssl;
    server_name ornek.kurum.local;
    root /var/www/uygulama;
    index index.html;
    # types bloğu üst düzeydeki türlerin yerine geçer: ilk satır olmazsa sayfalar açılmaz, dosya olarak iner
    include /etc/nginx/mime.types;
    types {{
{tur}
    }}
{ng}
    location / {{ try_files $uri $uri/ /index.html; }}
}}
''')


IDDIA = re.compile(r'\(PWA\)|telefona kurulabilir|uygulama olarak yükle|çevrimdışı çalış|install-to-phone|installable|offline use|works offline', re.I)


def cevrimdisi_iddiasi(kurulum, hedef):
    """Kurulum belgesi "kurulabilir / çevrimdışı çalışır" diyorsa pakette sw.js ve .webmanifest olmalı; yoksa hata metni döner."""
    if not kurulum or not os.path.exists(kurulum):
        return None
    satirlar = [(i + 1, x.strip()) for i, x in enumerate(open(kurulum, encoding='utf-8').read().split('\n')) if IDDIA.search(x)]
    if not satirlar:
        return None
    adlar = [d for _, _, ds in os.walk(hedef) for d in ds]
    eksik = [ad for ad, var in (('sw.js (service worker)', any(d in ('sw.js', 'service-worker.js') for d in adlar)),
                                ('.webmanifest (uygulama bildirimi)', any(d.endswith('.webmanifest') for d in adlar))) if not var]
    if not eksik:
        return None
    no, metin = satirlar[0]
    return (f'{kurulum}:{no} "kurulabilir / çevrimdışı çalışır" diyor ama pakette {" ve ".join(eksik)} yok: "{metin[:110]}". '
            'Ya özelliği ekle ya cümleyi belgeden çıkar; paket olmayan özelliği vaat ederek çıkmaz.')


def main():
    a = argparse.ArgumentParser()
    a.add_argument('kaynak')
    a.add_argument('hedef')
    a.add_argument('--ad', required=True)
    a.add_argument('--surum', required=True)
    a.add_argument('--kurulum', default=None, help='KURULUM.md yolu (depo kökünden)')
    a.add_argument('--lisans', default=None, help='Lisans dosyası; verilmezse LICENSE.md ya da LICENSE (NOTICE varsa o da) alınır')
    g = a.parse_args()
    if os.path.exists(g.hedef):
        shutil.rmtree(g.hedef)
    kopyala(g.kaynak, g.hedef)
    degisen = olcumu_cikar(g.hedef)
    k, kosullu = kalinti(g.hedef)
    if k:
        print('Ölçüm/izleme kalıntısı: ' + ', '.join(k), file=sys.stderr)
        return 1
    b = basliklar(g.hedef)
    # Önbellek satırı yoksa tarayıcı süreyi kendi tahmin eder; güncellemeden sonra yeni sayfa eski kodla açılır (Kıyas, 23 Aralık 2026)
    b.setdefault('Cache-Control', 'no-cache')
    iis_nginx(g.hedef, b)
    dis = dis_baglantilar(g.hedef)
    satir = [f'# {g.ad} {g.surum}: sayfaların bağlandığı dış adresler', '',
             'Bu liste paket hazırlanırken dosyalardan çıkarıldı. Boşsa uygulama internetsiz (yalnız kurum ağında) çalışır.',
             'Doluysa: bu adreslere izin verin ya da dosyaları kurum ağına kopyalayıp adresleri değiştirin.', '',
             'Kurum kopyasında ortak kullanım ölçümü (olcum.ysfdurak.com), sayaç ve yorum betikleri (GoatCounter, giscus) kapalıdır' + (f' (çıkarılan: {", ".join(sorted(degisen))})' if degisen else '') + '.', '']
    if kosullu:
        satir += [f"Koşullu: {', '.join(kosullu)} dosyalarında sayaç/yorum betiğinin adı geçiyor ama yalnız ayarda kod girilirse "
                  "yüklenir; pakette ayar boş. Açmayın ya da kendi kurum sunucunuzu yazın.", '']
    if dis:
        satir += ['| Adres | Nerede kullanılıyor |', '|---|---|']
        satir += [f"| `{h}` | {', '.join(sorted(d)[:4])}{' …' if len(d) > 4 else ''} |" for h, d in sorted(dis.items())]
    else:
        satir.append('**Dış adres yok.**')
    open(os.path.join(g.hedef, 'DIS-BAGLANTILAR.md'), 'w', encoding='utf-8').write('\n'.join(satir) + '\n')
    # Kurulum belgesi pakette olmayan özelliği vaat etmesin (26 Aralık 2026): şablondaki "telefona kurulabilir (PWA) ve
    # çevrimdışı çalışır" cümlesi, service worker'ı ve uygulama bildirimi olmayan dört projenin belgesinde de duruyordu.
    sorun = cevrimdisi_iddiasi(g.kurulum, g.hedef)
    if sorun:
        print(sorun, file=sys.stderr)
        return 1
    lisanslar = [g.lisans] if g.lisans else [f for f in ('LICENSE.md', 'LICENSE') if os.path.exists(f)]
    if not lisanslar or not all(os.path.exists(f) for f in lisanslar):
        print('Lisans dosyası bulunamadı (LICENSE.md ya da LICENSE): paket lisanssız çıkmaz.', file=sys.stderr)
        return 1
    for f in [g.kurulum, *lisanslar, 'NOTICE' if os.path.exists('NOTICE') else None]:
        if f and os.path.exists(f):
            shutil.copy2(f, os.path.join(g.hedef, os.path.basename(f)))
    print(f'{g.ad} {g.surum}: paket hazır ({g.hedef}); ölçüm çıkarılan dosya {len(degisen)}, dış adres {len(dis)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
