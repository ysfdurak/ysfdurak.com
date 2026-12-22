#!/usr/bin/env python3
"""Eski karar denetimi: değişen bir ürün kararının eski ifadesi belgede ya da sitede kaldı mı?

Kararlar: araclar/guvenlik/eski-kararlar.json. Haftalık güvenlik taraması bütün depolarda, site kontrolü her PR'da
ysfdurak.com'da çalıştırır.  Kullanım: python3 araclar/guvenlik/eski_karar.py <depo-klasörü>...
Çıkış kodu 1: eski ifade bulundu.
"""
import json, os, re, subprocess, sys

BURASI = os.path.dirname(os.path.abspath(__file__))
KARARLAR = json.load(open(os.path.join(BURASI, 'eski-kararlar.json'), encoding='utf-8'))['kararlar']
GECMIS = re.compile(r"(eski|önce|öncesinde|yazıyordu|kaldırıldı|'(y)?e kadar|’(y)?e kadar|→|geçildi|yerini aldı|\(\d{1,2} \w+ 20\d\d\))", re.I)
# Site, bütün projeleri projects.ts'de anlatır: bir projenin eski ifadesi sitede de kalabilir. Bu yüzden ysfdurak.com'da
# her karar (depolar listesinde site olmasa da) proje metinlerinde aranır (hata defteri: "Yeni ürün kararı bütün
# belgelere yayılmadı", 8 Aralık 2026 ikinci tekrarı: kural yalnız uygulama deposunu tarıyordu, site metni ve video kaldı).
SITE_PROJE = re.compile(r'^src/data/projects\.ts$')
METIN = ('.md', '.ts', '.tsx', '.astro', '.js', '.mjs', '.py', '.html', '.txt', '.yml')
ATLA = re.compile(r'(^|/)(CHANGELOG|node_modules/|dist/|vendor/)|NOTLARI\.md$|hata-defteri\.md$|(^|/)hata-defteri/|eski-kararlar\.json$|araclar/inceleme/sonuclar/|eski_karar\.py$')


def denetle(d, depo=None):
    depo = depo or os.path.basename(os.path.abspath(d))
    dosyalar = subprocess.run(['git', 'ls-files'], cwd=d, capture_output=True, text=True).stdout.split('\n')
    bulgular = []
    for k in KARARLAR:
        kendi = depo in k['depolar']
        if not kendi and depo != 'ysfdurak.com':
            continue
        ifade = re.compile(k['ifade'], re.I)
        for f in dosyalar:
            if not kendi and not SITE_PROJE.search(f):
                continue
            if not f.endswith(METIN) or ATLA.search(f) or (k.get('dosya') and not re.search(k['dosya'], f)):
                continue
            try:
                satirlar = open(os.path.join(d, f), encoding='utf-8', errors='ignore').read().splitlines()
            except OSError:
                continue
            for n, s in enumerate(satirlar, 1):
                if ifade.search(s) and not GECMIS.search(s):
                    bulgular.append((f, n, k['yeni'], s.strip()[:140]))
    return bulgular


if __name__ == '__main__':
    toplam = 0
    for d in sys.argv[1:] or ['.']:
        for f, n, yeni, s in denetle(d):
            toplam += 1
            print(f'{f}:{n}: eski karar ifadesi (yenisi: {yeni}) → {s}')
    print('Eski karar ifadesi yok.' if not toplam else f'{toplam} eski karar ifadesi.')
    sys.exit(1 if toplam else 0)
