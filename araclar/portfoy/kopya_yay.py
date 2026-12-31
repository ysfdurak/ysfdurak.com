#!/usr/bin/env python3
"""Ortak şablon kopyalarını projelerde günceller (29 Aralık 2026).

Neden: şablonda düzeltilen hata, kopyalar elle ve tek tek güncellendiği için projelerde kalıyordu. Ortak CSV paketinin "bozuk dosya
sessizce okunuyor" düzeltmesi 27 Aralık'ta çıktı, sekiz projede eski sürüm sürdü. Bu betik bütün kopyaları tek komutla bulur ve yazar;
hangi dosyanın kopya olduğunu tara.py ile aynı kuraldan ("Kaynak: ysfdurak.com/sablonlar/…" satırı) okur.

Kullanım: python3 araclar/portfoy/kopya_yay.py <depo-klasörü>... [--yaz] [--yalniz=sablonlar/ekran-testleri]
  --yaz yoksa yalnız listeler. Kopyadaki VARSAYILAN_* satırları projeye özgüdür, korunur. TypeScript tür dosyası (.d.mts) birlikte gelir.
Davranışı değişen şablonda (ör. ice-aktarma 2.x) çağıran kod da değişir: şablonun README "Sürüm notları"na bak ve projenin testini koş.
Çıkış: 0 bütün kopyalar güncel ya da yazıldı · 1 (--yaz yokken) eski kopya var.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guvenlik'))
import tara  # noqa: E402

VARSAYILAN = re.compile(r'^\s*(?:(?:const|let|var)\s+)?(VARSAYILAN_[A-Z_]+)\s*=')


def birlestir(kaynak, kopya):
    """Şablonun metni, kopyanın VARSAYILAN_* satırlarıyla."""
    ozel = {m.group(1): s for s in kopya.splitlines() if (m := VARSAYILAN.match(s))}
    return ''.join(ozel.get(m.group(1), s.rstrip('\n')) + '\n' if (m := VARSAYILAN.match(s)) else s for s in kaynak.splitlines(keepends=True))


def eski_kopyalar(depo_klasoru, yalniz=''):
    d = os.path.abspath(depo_klasoru)
    for f, ad, kaynak in tara.kopyalar(d, tara.dosyalar(d), os.path.basename(d)):
        if ad.startswith(yalniz) and not tara.istisna_mi(os.path.basename(d), 'kopya-sapma', f) and tara.kopya_ozu(tara.oku(kaynak)) != tara.kopya_ozu(tara.oku(os.path.join(d, f))):
            yield os.path.join(d, f), ad, kaynak


def main():
    depolar = [a for a in sys.argv[1:] if not a.startswith('--')]
    yaz = '--yaz' in sys.argv
    yalniz = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--yalniz=')), '')
    if not depolar:
        sys.exit(__doc__)
    n = 0
    for d in depolar:
        for hedef, ad, kaynak in eski_kopyalar(d, yalniz):
            n += 1
            print(f'{"yazıldı" if yaz else "eski"}: {os.path.relpath(hedef, os.path.dirname(os.path.abspath(d)))} ← {ad}')
            if yaz:
                metin = birlestir(open(kaynak, encoding='utf-8').read(), open(hedef, encoding='utf-8').read())
                with open(hedef, 'w', encoding='utf-8') as g:
                    g.write(metin)
                tur, hedef_tur = re.sub(r'\.mjs$', '.d.mts', kaynak), re.sub(r'\.mjs$', '.d.mts', hedef)
                if tur != kaynak and os.path.isfile(tur) and os.path.isfile(hedef_tur):
                    shutil.copy(tur, hedef_tur)
    print(f'{n} kopya.')
    sys.exit(1 if n and not yaz else 0)


if __name__ == '__main__':
    main()
