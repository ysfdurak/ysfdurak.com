#!/usr/bin/env python3
"""Sitedeki sayılar içerikle aynı mı? (Aralık 2026: sitede Kesit Power BI 158 ders yazıyordu, içerik 159'du.)

Kullanım: python3 araclar/portfoy/sayilar.py --depolar <klonlar>   → 0 tutarlı · 1 fark var · 2 okunamadı
Yeni bir sayı siteye yazılınca araclar/portfoy/sayilar.json'a bir satır eklenir.
"""
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def sayi(m):
    return int(m.replace('.', '').replace(',', ''))


def kaynak_oku(depo_yolu, k):
    yol = os.path.join(depo_yolu, k['dosya'])
    metin = open(yol, encoding='utf-8').read()
    if 'json' in k:
        d = json.loads(metin)
        for parca in k['json'].split('.'):
            d = d[parca]
        return int(d)
    m = re.search(k['desen'], metin)
    if not m:
        raise ValueError(f"desen bulunamadı: {k['desen']}")
    return sayi(m.group(1))


def denetle(depolar, site_metni=None, iddialar=None):
    site_metni = site_metni or open(os.path.join(KOK, 'src/data/projects.ts'), encoding='utf-8').read()
    iddialar = iddialar or json.load(open(os.path.join(KOK, 'araclar/portfoy/sayilar.json'), encoding='utf-8'))['iddialar']
    fark, okunamayan = [], []
    for i in iddialar:
        metin = site_metni
        if i.get('yer'):
            try:
                metin = open(os.path.join(depolar, i['yer']['depo'], i['yer']['dosya']), encoding='utf-8').read()
            except OSError as e:
                okunamayan.append((i['ad'], f'yazıldığı dosya okunamadı: {e}'))
                continue
        m = re.search(i['site'], metin)
        if not m:
            okunamayan.append((i['ad'], 'sitede desen yok (metin değişmiş olabilir: sayilar.json güncellenmeli)'))
            continue
        try:
            gercek = kaynak_oku(os.path.join(depolar, i['depo']), i['kaynak'])
        except (OSError, KeyError, ValueError) as e:
            okunamayan.append((i['ad'], f'kaynak okunamadı: {e}'))
            continue
        if sayi(m.group(1)) != gercek:
            yer = f"{i['yer']['depo']}/{i['yer']['dosya']}" if i.get('yer') else 'src/data/projects.ts'
            fark.append((i['ad'], sayi(m.group(1)), gercek, f"{i['depo']}/{i['kaynak']['dosya']}", yer))
    return fark, okunamayan


def main():
    d = None
    for j, a in enumerate(sys.argv):
        if a == '--depolar' and j + 1 < len(sys.argv):
            d = sys.argv[j + 1]
    if not d:
        sys.exit('kullanım: sayilar.py --depolar <klonlar>')
    fark, okunamayan = denetle(d)
    print('## Sitedeki sayılar ↔ içerik\n')
    for ad, site, gercek, kaynak, yer in fark:
        # Kesit merkezdeki sayılar başka depoda (ysfdurak.github.io); ileti eskiden hep projects.ts diyordu.
        ne = '`src/data/projects.ts` TR ve EN' if yer == 'src/data/projects.ts' else f'`{yer}`'
        print(f'- **{ad}**: sitede {site}, içerikte {gercek} (`{kaynak}`) → {ne} güncellenmeli')
    for ad, neden in okunamayan:
        print(f'- **{ad}**: denetlenemedi: {neden}')
    if not fark and not okunamayan:
        print('Tutarlı.')
    sys.exit(1 if fark else 2 if okunamayan else 0)


if __name__ == '__main__':
    main()
