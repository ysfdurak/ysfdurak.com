#!/usr/bin/env python3
"""Hata defterinden süzülebilir dizin üretir: docs/ogrenme/kitapcik/hata-defteri.json.

Neden (18 Aralık 2026): ön kontrolde "bu proje türüne uygulanan kurallar" ve Aşama 6'da "hangi göz hangi ciddiyette hata
yakalıyor" sorguları serbest metinden yapılamıyordu. Kaynak Markdown kalır (okunur, mülakat hazırlığı, soru bankası);
dizin ondan üretilir ve `hata-defteri-kontrol.py` güncel olmasını her PR'da denetler.

Örnek sorgu (vps + mcp projesi için bakılacak kurallar):
  python3 -c "import json; d=json.load(open('docs/ogrenme/kitapcik/hata-defteri.json'))['kayitlar']; \\
    print(len([k for k in d if set(k['uygulanir']) & {'hepsi','vps','mcp'}]))"
Çalıştırma: python3 tools/hata-defteri-dizin.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_etiket import DEFTER, DIZIN, uret  # noqa: E402

if __name__ == '__main__':
    with open(DEFTER, encoding='utf-8') as f:
        cikti = uret(f.read())
    with open(DIZIN, 'w', encoding='utf-8') as f:
        f.write(cikti)
    print(f'Dizin yazıldı: {os.path.relpath(DIZIN)}')
