#!/usr/bin/env python3
"""Hata defterinin kendi kurallarını CI'da denetler: korumasız kayıt girmesin, korumanın gösterdiği dosya silinmesin.

Neden (7 Aralık 2026): 50 kaydın 10'unda Koruma satırı yoktu; biri "(tekrar)" olmasına rağmen. Defterin ilkesi "kuralı insan
hafızasına bırakma" idi ama bu ilkenin kendisi de hafızaya bırakılmıştı.

Denetlenen:
  1. Her kayıtta **Kural:** ve **Koruma:** satırı var.
  2. "(tekrar)" kayıtlarının koruması otomatik: bir test, betik, tarama kuralı ya da iş akışı gösterir.
  3. Korumada adı geçen ve bu depoda olması gereken yol (araclar/, sunucu/, tools/, scripts/, .github/) gerçekten var.
Çalıştırma: python3 tools/hata-defteri-kontrol.py
"""
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFTER = os.path.join(KOK, 'docs', 'ogrenme', 'kitapcik', 'hata-defteri.md')
OTOMATIK = re.compile(r'test|tara\.py|\.ya?ml|\.sh\b|\.py\b|\.mjs\b|CI\b', re.I)
BU_DEPO = re.compile(r'`((?:araclar|sunucu|tools|scripts|\.github)/[^`\s:]+)')


def denetle(metin):
    hatalar = []
    for parca in re.split(r'\n### ', metin)[1:]:
        baslik = parca.split('\n', 1)[0].strip()
        koruma = re.search(r'^\*\*Koruma:\*\*(.*)$', parca, re.M)
        if not re.search(r'^\*\*Kural:\*\*', parca, re.M):
            hatalar.append(f'{baslik}: **Kural:** satırı yok')
        if not koruma:
            hatalar.append(f'{baslik}: **Koruma:** satırı yok (otomatikleşmiyorsa nedenini Koruma satırına yaz)')
            continue
        if '(tekrar)' in baslik and not OTOMATIK.search(koruma.group(1)):
            hatalar.append(f'{baslik}: tekrar eden hatanın koruması otomatik değil (test, betik, tarama ya da iş akışı göster)')
        for yol in BU_DEPO.findall(koruma.group(1)):
            if not os.path.exists(os.path.join(KOK, yol.split('::')[0].rstrip('.,)'))):
                hatalar.append(f'{baslik}: korumadaki yol bu depoda yok: {yol}')
    return hatalar


if __name__ == '__main__':
    with open(DEFTER, encoding='utf-8') as f:
        h = denetle(f.read())
    for x in h:
        print('HATA  ' + x)
    print(f'Hata defteri: {len(h)} sorun' if h else 'Hata defteri: her kaydın kuralı ve koruması var')
    sys.exit(1 if h else 0)
