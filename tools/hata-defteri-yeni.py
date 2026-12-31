#!/usr/bin/env python3
"""Hata defterinde yeni kayıt dosyası açar.

Kullanım: python3 tools/hata-defteri-yeni.py "<bölüm>" "<başlık>" [proje] [uygulanir]
Örnek: … "Arayüz" "Çıkış düğmesi yok" nabiz vps   → Türdeş satırı envanterdeki öteki VPS projeleriyle, sonuçları "?" olarak
gelir. Her "?" yerine bakınca ne çıktığı yazılır; "?" kalan depo denetimde eksik sayılır.
Bölümler: arşivdeki `## ` başlıkları (hatalı yazılırsa liste gösterilir).
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_etiket import KAYIT_KLASORU, KOK, bolumler, turdes_listesi  # noqa: E402


def dosya_adi(baslik, gun):
    s = baslik.replace('İ', 'i').replace('I', 'i').lower().translate(str.maketrans('çğıöşüâîû', 'cgiosuaiu'))
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return f'{gun}-{s[:60].rstrip("-") or "kayit"}.md'


def sablon(bolum, baslik, gun, proje='<depo>', uygulanir='hepsi'):
    sayim = ' · '.join(f'{d}: ?' for d in turdes_listesi([x.strip() for x in uygulanir.split(',')], [x.strip() for x in proje.split(',')]))
    alan = ''.join(f'**{a}:** {sayim if a == "Türdeş" else ""}\n' for a in ('Nerede', 'Ne oldu', 'Kök neden', 'Nasıl yakalandı', 'Düzeltme', 'Kural', 'Koruma', 'Türdeş', 'Anahtar'))
    return f'<!-- bolum: {bolum} -->\n### {baslik}\n**Etiket:** proje={proje} · tarih={gun} · ciddiyet=orta · bulan=claude · uygulanir={uygulanir}\n{alan}'


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4, 5) or sys.argv[1] not in bolumler():
        sys.exit(__doc__ + '\nGeçerli bölümler:\n  ' + '\n  '.join(bolumler()))
    gun = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).strftime('%Y-%m-%d')
    yol = os.path.join(KAYIT_KLASORU, dosya_adi(sys.argv[2], gun))
    os.makedirs(KAYIT_KLASORU, exist_ok=True)
    if os.path.exists(yol):
        sys.exit(f'Zaten var: {os.path.relpath(yol, KOK)}')
    with open(yol, 'w', encoding='utf-8') as f:
        f.write(sablon(sys.argv[1], sys.argv[2], gun, *sys.argv[3:]))
    print(os.path.relpath(yol, KOK))
