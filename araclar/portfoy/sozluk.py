#!/usr/bin/env python3
"""Projeler arası ad tutarlılığı raporu: aynı iş hangi projede hangi adla görünüyor?

Kullanım: python3 araclar/portfoy/sozluk.py --depolar <klonlar>
Arayüz dosyalarında (html, js, jsx, ts, tsx, astro, py arayüz metni) düğme/bağlantı metni olarak geçen adları sayar.
Kanonu belirlenmemiş kavram "karar bekliyor" olarak aylık turda sorulur; kanonu olan kavramda sapma bulgudur.
"""
import json
import os
import re
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UZANTI = ('.html', '.js', '.jsx', '.ts', '.tsx', '.astro', '.mjs')
# Ders içerikleri ve çeviri sözlükleri sayılmaz (başka ürünün menüsü anlatılıyor olabilir)
ICERIK = r'(^|/)(node_modules|vendor|dist|tests?|ders|govde|desktop)/|(^|/)c\d+\.js$|interview\.js$|kesit\.js$|\.min\.js$|i18n.*en|/en\.json$|(^|/)en/'


def kullanim(depolar, kavramlar):
    sonuc = {k['kavram']: {} for k in kavramlar}
    for depo in sorted(os.listdir(depolar)):
        d = os.path.join(depolar, depo)
        if not os.path.isdir(os.path.join(d, '.git')) and not os.path.isfile(os.path.join(d, '.git')):
            continue
        dosyalar = subprocess.run(['git', 'ls-files'], cwd=d, capture_output=True, text=True).stdout.split('\n')
        metin = ''
        for f in dosyalar:
            if f.endswith(UZANTI) and not re.search(r'(^|/)(node_modules|vendor|dist|tests?)/|\.min\.js$|i18n.*en|/en\.json$', f):
                try:
                    metin += open(os.path.join(d, f), encoding='utf-8', errors='ignore').read()
                except OSError:
                    pass
        for k in kavramlar:
            for ad in k['adlar']:
                # düğme/bağlantı metni: > ad <, 'ad', "ad", `ad`
                if re.search(r"[>'\"`]\s*" + re.escape(ad) + r"\s*[<'\"`]", metin):
                    sonuc[k['kavram']].setdefault(ad, []).append(depo)
    return sonuc


def main():
    d = sys.argv[sys.argv.index('--depolar') + 1] if '--depolar' in sys.argv else None
    if not d:
        sys.exit('kullanım: sozluk.py --depolar <klonlar>')
    kavramlar = json.load(open(os.path.join(KOK, 'araclar/portfoy/sozluk.json'), encoding='utf-8'))['kavramlar']
    s = kullanim(d, kavramlar)
    print('## Projeler arası ad tutarlılığı\n')
    sapma = 0
    for k in kavramlar:
        adlar = s[k['kavram']]
        kanon_ = k['kanon'] if isinstance(k['kanon'], list) else [k['kanon']] if k['kanon'] else []
        if len(adlar) <= 1 and all(a in kanon_ for a in adlar):
            continue
        kanon = k['kanon'] if isinstance(k['kanon'], list) else [k['kanon']] if k['kanon'] else []
        durum = f"kanon: **{' / '.join(kanon)}**" if kanon else 'kanon: _karar bekliyor_'
        print(f"- **{k['kavram']}** ({durum})")
        for ad, depolar in sorted(adlar.items(), key=lambda x: -len(x[1])):
            isaret = ' ⚠' if kanon and ad not in kanon else ''
            sapma += bool(isaret) * len(depolar)
            print(f"  - \"{ad}\"{isaret}: {', '.join(depolar)}")
    print(f"\nKanondan sapan kullanım: {sapma}")
    sys.exit(1 if sapma else 0)


if __name__ == '__main__':
    main()
