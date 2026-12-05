"""Bugün hangi siteler ölçülecek? (istemci-performans.yml)

Her sitenin canlı hâlinden bir yayın izi çıkarır: giriş sayfasının HTML'i (CSP nonce'ları ve
önbellek-kırıcı sorgu dizgeleri çıkarılmış) + sayfanın yüklediği aynı kökenli JS/CSS dosyalarının
içeriği. İz bir önceki ölçümden farklıysa site yeniden yayınlanmıştır ve ölçülür.
Depo adına bakılmaz: özel depolar, GitHub Pages ve Cloudflare'deki siteler aynı yolla izlenir;
README gibi yayını değiştirmeyen commit'ler gereksiz ölçüm doğurmaz.

Kullanım: python3 sec.py siteler.json durum.json HEPSI(0/1) > secilen.txt
  secilen.txt: ölçülecek sitelerin "ad adres" satırları
  durum.json güncellenmez; yeni izler sonuc/izler.json'a yazılır (ozet.py durumu birleştirir).
İz alınamazsa (site açılmadı) site yine ölçülür: Lighthouse "ölçülemedi" diye raporlar.
"""
import hashlib, json, os, re, sys, urllib.parse, urllib.request

ayar = json.load(open(sys.argv[1]))
try:
    durum = json.load(open(sys.argv[2]))
except Exception:
    durum = {}
hepsi = sys.argv[3] == "1"
os.makedirs("sonuc", exist_ok=True)

BASLIK = {"User-Agent": "ysfdurak-istemci-performans/1 (+https://ysfdurak.com)"}


def getir(adres, sinir=3_000_000):
    istek = urllib.request.Request(adres, headers=BASLIK)
    with urllib.request.urlopen(istek, timeout=20) as y:
        return y.geturl(), y.read(sinir)


def iz(adres):
    son, govde = getir(adres)
    html = govde.decode("utf-8", "replace")
    temiz = re.sub(r'\snonce="[^"]*"', "", html)
    temiz = re.sub(r"'nonce-[^']*'", "", temiz)
    h = hashlib.sha256(temiz.encode())
    koken = urllib.parse.urlsplit(son)[:2]
    varliklar = re.findall(r'<(?:script[^>]+src|link[^>]+href)="([^"]+\.(?:js|mjs|css)(?:\?[^"]*)?)"', html)
    for v in sorted(set(varliklar))[:25]:
        tam = urllib.parse.urljoin(son, v)
        if urllib.parse.urlsplit(tam)[:2] != koken:
            continue  # dış CDN sürümü yayın değildir
        try:
            h.update(getir(tam)[1])
        except Exception:
            h.update(b"?" + tam.encode())
    return h.hexdigest()[:16]


izler, secilen = {}, []
for ad, adres, *_ in ayar["siteler"]:
    try:
        izler[ad] = iz(adres)
    except Exception as e:
        izler[ad] = None
        print(f"::notice::{ad}: iz alınamadı ({type(e).__name__}); yine de ölçülecek", file=sys.stderr)
    onceki = durum.get(ad, {}).get("iz")
    if hepsi or izler[ad] is None or izler[ad] != onceki:
        secilen.append((ad, adres))

json.dump(izler, open("sonuc/izler.json", "w"), indent=1)
for ad, adres in secilen:
    print(ad, adres)
print(f"{len(secilen)}/{len(ayar['siteler'])} site ölçülecek ({'tam tarama' if hepsi else 'yalnız değişenler'})", file=sys.stderr)
