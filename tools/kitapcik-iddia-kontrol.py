#!/usr/bin/env python3
"""Kitapçıktaki "Senin projelerinde" iddialarının kaynak ve gözlem denetimi (her PR'da, site kontrolünde).

Hata defteri kayıtları:
  - "Doğrulanmamış iddia el kitabına giriyordu": projeye dair her sayı ve davranış kodda ya da belgede bulunmadan
    yazılmaz. Kural 1: her "**Senin projelerinde:**" paragrafı en az bir kaynak gösterir: `kod yolu/adı`, PR numarası
    (#123), tarih (7 Aralık 2026) ya da [doğrulanacak].
  - "Liste sayfası yüklenmeden 'boş' denildi": paneldeki bir listenin boş olduğu ancak sayfada açık boş durum metni
    görülünce ve ekran görüntüsü ya da gözlem tarihiyle yazılır. Kural 2: panel kitapçıklarında (Cloudflare, GitHub,
    VPS) "boş / kural yok / kullanılmıyor" diyen paragraf gözlem tarihi, ekran görüntüsü ya da [doğrulanacak] taşır.

Bugünkü kayıtlar (14 Aralık 2026) tools/kitapcik-iddia-taban.json'da satır özetiyle tutulur ve bulgu sayılmaz;
yeni ya da değiştirilen paragraf kurala uymalıdır. Taban yalnız küçülür: kaynak eklenen satır tabandan düşer.

Kullanım: python3 tools/kitapcik-iddia-kontrol.py            (denetle; aykırılık varsa çıkış 1)
          python3 tools/kitapcik-iddia-kontrol.py --taban    (tabanı bugünkü aykırılıklarla yeniden yaz; yalnız küçültmek için)
"""
import glob
import hashlib
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KITAPCIK = os.path.join(KOK, 'docs/ogrenme/kitapcik')
TABAN = os.path.join(KOK, 'tools/kitapcik-iddia-taban.json')
AY = r'(Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık)'
TARIH = rf'\b\d{{1,2}} {AY} 20\d\d\b|\b\d{{1,2}}\.\d{{1,2}}\.20\d\d\b'
KAYNAK = re.compile(rf'`[^`]+`|#\d+|\[doğrulanacak\]|{TARIH}', re.I)
GOZLEM = re.compile(rf'!\[|ekran görüntüsü|\[doğrulanacak\]|{TARIH}', re.I)
BOS = re.compile(r'\b(boş|boştu|kural yok|kayıt yok|tanımlı değil|kullanılmıyor|hiçbiri yok)\b', re.I)
PANEL = ('cloudflare.md', 'github.md', 'vps.md')
ONEK = '**Senin projelerinde:**'


def ozet(satir):
    return hashlib.sha1(' '.join(satir.split()).encode('utf-8')).hexdigest()[:12]


def aykirilar(metinler):
    """metinler: {dosya_adı: içerik} → [(kural, dosya, satır_no, özet, satır)]"""
    sonuc = []
    for ad, metin in sorted(metinler.items()):
        for i, l in enumerate(metin.splitlines(), 1):
            if not l.startswith(ONEK):
                continue
            if not KAYNAK.search(l):
                sonuc.append(('kaynak', ad, i, ozet(l), l))
            if ad in PANEL and BOS.search(l) and not GOZLEM.search(l):
                sonuc.append(('bos', ad, i, ozet(l), l))
    return sonuc


def oku_hepsi():
    return {os.path.basename(f): open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(KITAPCIK, '*.md'))}


def main():
    bulunan = aykirilar(oku_hepsi())
    if '--taban' in sys.argv:
        eski = set(json.load(open(TABAN, encoding='utf-8'))['satirlar']) if os.path.exists(TABAN) else None
        yeni = sorted({f'{k}:{o}' for k, _, _, o, _ in bulunan})
        if eski is not None and not set(yeni) <= eski:
            print('Taban yalnız küçülür; yeni aykırılık tabana eklenmez:', *sorted(set(yeni) - eski), sep='\n  ')
            return 1
        json.dump({'_aciklama': 'tools/kitapcik-iddia-kontrol.py tabanı: 14.12.2026 itibarıyla kaynaksız ya da gözlemsiz '
                                '"Senin projelerinde" satırlarının özeti. Yalnız küçülür.', 'satirlar': yeni},
                  open(TABAN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'Taban: {len(yeni)} satır')
        return 0
    taban = set(json.load(open(TABAN, encoding='utf-8'))['satirlar']) if os.path.exists(TABAN) else set()
    yeni = [b for b in bulunan if f'{b[0]}:{b[3]}' not in taban]
    for kural, ad, i, _, l in yeni:
        neden = ('kaynak yok: `kod yolu`, PR numarası (#123), tarih ya da [doğrulanacak] ekle' if kural == 'kaynak'
                 else '"boş/yok" iddiası gözlemsiz: gözlem tarihi, ekran görüntüsü ya da [doğrulanacak] ekle')
        print(f'docs/ogrenme/kitapcik/{ad}:{i}: {neden}\n    {l[:140]}')
    kalan = len(taban & {f'{k}:{o}' for k, _, _, o, _ in bulunan})
    print(f'Kitapçık iddiaları: {len(yeni)} yeni aykırılık; tabanda bekleyen {kalan} satır')
    return 1 if yeni else 0


if __name__ == '__main__':
    sys.exit(main())
