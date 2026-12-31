#!/usr/bin/env python3
"""Kesit derslerinin ve menü ekranlarının ölçüm panelindeki okunur adları (24 Aralık 2026).

Panel "ders:python-nedir (kayıtta adı yok)" yazıyordu: dersler yüzlerce, elle yazılan ekran listesine hiç girmemişti.
Adlar uygulamaların kendisinden okunur ve sunucu/olcum/ders-adlari.json'a yazılır; elle düzenlenmez.

Yazmak:     python3 araclar/portfoy/ders_adlari.py --depolar <klonlar>
Denetlemek: python3 araclar/portfoy/ders_adlari.py --depolar <klonlar> --kontrol
            → 0 güncel · 1 adlar ya da olcum-ders.js kopyası eski · 2 bir uygulama okunamadı
"""
import argparse
import html
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CIKTI = os.path.join(KOK, 'sunucu/olcum/ders-adlari.json')
# Uygulama → menünün durduğu dosya. "liste": ['ad','Etiket'] dizileri; "baglanti": <a href="#ad" data-page>…<span>Etiket.
MENU = {
    'kesit-sql': ('index.html', 'liste'),
    'kesit-powerbi': ('kesit.js', 'liste'),
    'kesit-python': ('app.js', 'liste'),
    'kesit-istatistik': ('docs/index.html', 'baglanti'),
    'kesit-excel': ('docs/index.html', 'baglanti'),
}
EN_AZ_DERS = 50
SABLON = os.path.join(KOK, 'sablonlar/olcum-ders/olcum-ders.js')
KOPYALAR = {p: ('docs/' if p == 'kesit-excel' else '') + 'olcum-ders.js' for p in [*MENU, 'ysfdurak.github.io']}


def temiz(s):
    """olcum.js ve depo.js'teki ad temizliğiyle aynı: gelen kimlikle kayıttaki kimlik eşleşsin."""
    return re.sub(r'[^a-z0-9_:-]', '-', s.lower())[:48]


def duz(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def oku(*yol):
    with open(os.path.join(*yol), encoding='utf-8') as f:
        return f.read()


def menu(kok, proje, dosya, tur):
    s = oku(kok, dosya)
    if tur == 'baglanti':
        return {a: duz(b) for a, b in reversed(re.findall(r'href="#([a-z]+)" data-page="[^"]*">[^<]*<span>([^<]+)</span>', s))}
    ad = {}
    for a, b, rota in re.findall(r'\[\s*["\']([a-z]+)["\']\s*,\s*["\']([^"\']+)["\'](?:\s*,\s*["\']([a-z]+)["\'])?', menu_bloklari(s)):
        if proje == 'kesit-python' and rota:      # ['cheat','Kopya kâğıdı','ref','kopya'] → adres #/ref/kopya
            a = rota
        elif proje == 'kesit-powerbi':            # menüde "curr", adreste #dersler: view("curr",{… hash:"dersler"})
            t = re.search(r'\bview\("%s",\{(?:(?!\bview\(").)*?\bhash:"([a-z]+)"' % a, s, re.S)
            ek = re.search(r'EK_HASH=\{[^}]*\b%s:"([a-z]+)"' % a, s)
            a = t[1] if t else ek[1] if ek else a
        ad[a] = f'{ad[a]} / {b}' if a in ad and ad[a] != b else b
    return ad


def menu_bloklari(s):
    """const NAVG = [ … ] gibi iç içe dizilerin metni (parantez sayarak)."""
    parca = []
    for m in re.finditer(r'\bNAV(?:G|B|FOOT)?\s*=\s*(?=\[)', s):
        i, d = m.end(), 0
        for j in range(i, min(len(s), i + 8000)):
            d += (s[j] == '[') - (s[j] == ']')
            if d == 0:
                parca.append(s[i:j + 1])
                break
    return '\n'.join(parca)


def dersler(kok, proje):
    """(uygulamadaki ekran adları, okuma sayfası adları)"""
    uyg, sayfa = {}, {}
    if proje == 'kesit-excel':
        icerik = os.path.join(kok, 'docs/icerik')
        for f in sorted(os.listdir(icerik)):
            if re.fullmatch(r'dersler-\d+\.js', f):
                for m in re.finditer(r"\bid:\s*'([^']+)',\s*modul:\s*'[^']+',\s*baslik:\s*(?:'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\")", oku(icerik, f)):
                    uyg[m[1]] = re.sub(r'\\(.)', r'\1', m[2] or m[3])
        return uyg, sayfa
    d = os.path.join(kok, 'ders')
    for slug in sorted(os.listdir(d)):
        y = os.path.join(d, slug, 'index.html')
        if not os.path.isfile(y):
            continue
        s = oku(y)
        h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        if not h:
            raise ValueError(f'{proje}/ders/{slug}: başlık yok')
        sayfa[slug] = duz(h[1])
        # İstatistik'te uygulamadaki kimlik sayfanınkinden farklı: #lesson/s55 ↔ /ders/adalet-dagilim-…/
        k = re.search(r'#lesson/(s\d+)"', s) if proje == 'kesit-istatistik' else None
        if proje == 'kesit-istatistik' and not k:
            raise ValueError(f'{proje}/ders/{slug}: uygulama bağlantısı yok')
        uyg[k[1] if k else slug] = sayfa[slug]
    return uyg, sayfa


def adlar(depolar):
    sonuc = {}
    for proje, (dosya, tur) in MENU.items():
        kok = os.path.join(depolar, proje)
        uyg, sayfa = dersler(kok, proje)
        if len(uyg) < EN_AZ_DERS:
            raise ValueError(f'{proje}: yalnız {len(uyg)} ders okundu, dosya düzeni değişmiş olabilir')
        m = menu(kok, proje, dosya, tur)
        if len(m) < 5:
            raise ValueError(f'{proje}: menü okunamadı ({len(m)} ad)')
        e = {temiz(a): b for a, b in m.items()}
        e.update({temiz('ders:' + a): b for a, b in uyg.items()})
        e.update({temiz('sayfa:' + a): b + ' (okuma sayfası)' for a, b in sayfa.items()})
        beklenen = len(m) + len(uyg) + len(sayfa)
        if len(e) != beklenen:
            raise ValueError(f'{proje}: {beklenen - len(e)} ekran adı 48 karakterde çakışıyor')
        sonuc[proje] = dict(sorted(e.items()))
    return sonuc


def eski_kopyalar(depolar):
    """Ölçüm bağlayıcısı şablondan farklı olan depolar (düzeltme bir depoda unutulmasın)."""
    sablon = oku(SABLON)
    return [p for p, y in KOPYALAR.items() if oku(depolar, p, y) != sablon]


def adsiz_ekranlar(depolar, kayit):
    """Uygulamanın açabildiği ama panelde okunur adı olmayan ekranlar (31 Aralık 2026: menüde olmayan 30'a yakın ekran adsızdı).

    Ekran listesi kodda tek düzende duran iki uygulamada okunur; İstatistik ve Excel'inkiler olcum/test/ziyaretler.test.js'te elle.
    """
    elle = json.loads(oku(KOK, 'sunucu/olcum/projeler.json'))
    kod = {
        'kesit-python': {a or b for f in ('app.js', 'app2.js', 'portfolio.js')
                         for a, b in re.findall(r"\bVIEWS(?:\.([a-z]+)|\['([a-z-]+)'\]) = ", oku(depolar, 'kesit-python', f))} - {'lesson'},
        'kesit-powerbi': set(re.findall(r'\bhash:"([a-z]+)"', oku(depolar, 'kesit-powerbi', 'kesit.js'))) - {'ders'},
    }
    eksik = []
    for proje, ekranlar in kod.items():
        if len(ekranlar) < 15:
            raise ValueError(f'{proje}: yalnız {len(ekranlar)} ekran okundu, dosya düzeni değişmiş olabilir')
        ad = {**kayit.get(proje, {}), **elle[proje].get('ekranlar', {})}
        eksik += [f'{proje}: {e}' for e in sorted(ekranlar) if e not in ad and f'{e}-*' not in ad]
    return eksik


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--depolar', required=True)
    a.add_argument('--kontrol', action='store_true')
    a = a.parse_args()
    try:
        yeni = adlar(a.depolar)
        kopya = eski_kopyalar(a.depolar) if a.kontrol else []
        adsiz = adsiz_ekranlar(a.depolar, yeni) if a.kontrol else []
    except (OSError, ValueError) as e:
        print(f'- Ders adları **tamamlanamadı**: {e}')
        return 2
    if not a.kontrol:
        with open(CIKTI, 'w', encoding='utf-8') as f:
            json.dump(yeni, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print({k: len(v) for k, v in yeni.items()})
        return 0
    eski = json.loads(oku(CIKTI))
    fark = [f'{p}: {k}' for p in yeni for k in yeni[p] if eski.get(p, {}).get(k) != yeni[p][k]]
    fark += [f'{p}: {k} (kalktı)' for p in eski for k in eski[p] if k not in yeni.get(p, {})]
    if kopya:
        print(f'- `olcum-ders.js` şablondan farklı: {", ".join(kopya)}. Düzeltme: `sablonlar/olcum-ders/olcum-ders.js` dosyasını kopyala.')
    if adsiz:
        print(f'- Ölçüm panelinde okunur adı olmayan ekran: {", ".join(adsiz)}. Düzeltme: `sunucu/olcum/projeler.json` → o projenin `ekranlar` listesi.')
    if fark:
        print(f'- Ölçüm panelindeki ders adları eski ({len(fark)}): {", ".join(fark[:8])}. Düzeltme: `python3 araclar/portfoy/ders_adlari.py --depolar <klonlar>`')
    else:
        print('- Ölçüm panelindeki ders adları güncel.')
    return 1 if fark or kopya or adsiz else 0


if __name__ == '__main__':
    sys.exit(main())
