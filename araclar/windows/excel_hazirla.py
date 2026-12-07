#!/usr/bin/env python3
"""Excel'e yazılacak metni bilgisayarda yazmak yerine dosyayı burada hazırlar ve yalnız istenen hücrelerin değiştiğini kanıtlar.

Neden (hata defteri: "Excel'e pano ile yazarken komşu hücreler bozuldu (tekrar)"): kullanıcının bilgisayarında panoyu geri
yazan bir program var; uzaktan yazılan metin iki kez komşu hücrelere yapıştı. Kural "metni Excel'e yazma, dosyayı hazırlayıp
kopyala" idi ama yalnız hatırlamaya bağlıydı. Bu araç o yolu tek komut yapar ve sonradan karşılaştırma yapar: istenen
hücreler dışında tek bir hücre değiştiyse hata verir.

Kullanım:
  python3 araclar/windows/excel_hazirla.py <kaynak.xlsx> <yazilacaklar.json> <cikti.xlsx>
yazilacaklar.json: {"Sayfa adı!G13": "çok satırlı\\nmetin", "Özet!B2": 42}
Makrolu dosya (.xlsm) için keep_vba kullanılır. Çıktı bilgisayara kopyalanır, dosya seçimi fareyle yapılır.
"""
import json
import sys

from openpyxl import load_workbook


def degerler(wb):
    return {(ws.title, c.coordinate): c.value for ws in wb.worksheets for row in ws.iter_rows() for c in row if c.value is not None}


def hazirla(kaynak, yazilacak, cikti):
    makro = kaynak.lower().endswith('.xlsm')
    wb = load_workbook(kaynak, keep_vba=makro)
    once = degerler(wb)
    hedef = {}
    for anahtar, deger in yazilacak.items():
        sayfa, _, hucre = anahtar.rpartition('!')
        if not sayfa or sayfa not in wb.sheetnames:
            raise SystemExit(f'Sayfa bulunamadı: {anahtar!r} (sayfalar: {", ".join(wb.sheetnames)})')
        wb[sayfa][hucre] = deger
        hedef[(sayfa, wb[sayfa][hucre].coordinate)] = deger
    wb.save(cikti)

    sonra = degerler(load_workbook(cikti, keep_vba=makro))
    yanlis = [f'{s}!{h}: {sonra.get((s, h))!r} (beklenen {v!r})' for (s, h), v in hedef.items() if sonra.get((s, h)) != v]
    beklenmeyen = sorted(k for k in set(once) | set(sonra) if k not in hedef and once.get(k) != sonra.get(k))
    if yanlis or beklenmeyen:
        for x in yanlis:
            print('HEDEF YANLIŞ  ' + x, file=sys.stderr)
        for s, h in beklenmeyen[:20]:
            print(f'BEKLENMEYEN DEĞİŞİKLİK  {s}!{h}: {once.get((s, h))!r} → {sonra.get((s, h))!r}', file=sys.stderr)
        raise SystemExit(1)
    print(f'Tamam: {len(hedef)} hücre yazıldı, başka hücre değişmedi → {cikti}')


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    with open(sys.argv[2], encoding='utf-8') as f:
        hazirla(sys.argv[1], json.load(f), sys.argv[3])
