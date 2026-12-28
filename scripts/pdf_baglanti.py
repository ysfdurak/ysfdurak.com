#!/usr/bin/env python3
"""Form PDF'lerinde rehber adresini tıklanır yapar ve belge bilgisini tek biçime getirir.

public/dosya/*.pdf üç ayrı yoldan üretilir (Duruş'un kendi kalıbı, Playwright ile HTML, pypdf ile birleştirme);
hepsinde rehber adresi düz metindir ("ysfdurak.com/tr/rehber/..."). Bu betik üretimden sonra koşar:
  1. Sayfadaki her "ysfdurak.com/<yol>" metninin üstüne https bağlantısı koyar (PDF'i indiren rehbere dönebilsin,
     arama motoru PDF ile rehberi ilişkilendirsin).
  2. Belge bilgisi: başlıktan kişi adı çıkar, yazar "ysfdurak.com", konu rehberin adresi olur
     (26 Aralık 2026 kararı: rehberlerde ve formlarda kişi adı yerine site adı).
Yinelenebilir: ikinci koşuda dosya değişmez. Üreticiler kendi sonlarında hepsi() çağırır.

Çalıştırma: python3 scripts/pdf_baglanti.py [--kontrol]   (pymupdf ister: pip install pymupdf)
Denetim: scripts/test_form_pdf.py (pypdf ile okur; CI'da koşar).
"""
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
CIKTI = KOK / 'public/dosya'
SITE = 'ysfdurak.com'
ADRES = re.compile(r'ysfdurak\.com/(?:tr/rehber|en/guides)/[a-z0-9-]+')


def isle(yol: Path, yaz=True) -> list[str]:
    """Bir PDF'i işler; yapılan (ya da --kontrol ile yapılacak) değişiklikleri döndürür."""
    import pymupdf
    d = pymupdf.open(yol)
    degisen, adresler = [], []
    for no, sayfa in enumerate(d):
        var = {b['uri'] for b in sayfa.get_links() if b.get('uri')}
        for x0, y0, x1, y1, kelime, *_ in sayfa.get_text('words'):
            m = ADRES.search(kelime)
            if not m:
                continue
            uri = f'https://{m.group(0)}/'
            adresler.append(uri)
            if uri in var:
                continue
            sayfa.insert_link({'kind': pymupdf.LINK_URI, 'from': pymupdf.Rect(x0, y0 - 1, x1, y1 + 1), 'uri': uri})
            var.add(uri); degisen.append(f's{no + 1} bağlantı {uri}')
    assert adresler, f'{yol.name}: rehber adresi metinde yok'
    m = dict(d.metadata or {})
    yeni = dict(m, title=re.sub(r'\s*\|\s*Yusuf Durak\s*$', '', (m.get('title') or '').strip()), author=SITE, subject=adresler[0])
    assert yeni['title'], f'{yol.name}: başlık boş'
    if any(m.get(k) != yeni[k] for k in ('title', 'author', 'subject')):
        d.set_metadata(yeni); degisen.append(f"bilgi: {yeni['title']} · {SITE}")
    if degisen and yaz:
        gecici = yol.with_suffix('.pdf.yeni')
        d.save(gecici, garbage=3, deflate=True); d.close(); gecici.replace(yol)
    else:
        d.close()
    return degisen


def hepsi(yaz=True) -> dict[str, list[str]]:
    return {y.name: r for y in sorted(CIKTI.glob('*.pdf')) if (r := isle(y, yaz))}


if __name__ == '__main__':
    kontrol = '--kontrol' in sys.argv
    sonuc = hepsi(yaz=not kontrol)
    for ad, r in sonuc.items():
        print(ad, '·', '; '.join(r))
    print(f"{len(sonuc)} dosya {'değişecek' if kontrol else 'değişti'}, {len(list(CIKTI.glob('*.pdf')))} PDF")
    sys.exit(1 if kontrol and sonuc else 0)
