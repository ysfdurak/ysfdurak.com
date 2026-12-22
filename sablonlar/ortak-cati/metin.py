"""Ortak çatı paket 4: metin katlama ve arama. Kaynak: ysfdurak.com/sablonlar/ortak-cati/metin.py
Kopya esitle.sh ile gelir, elle değişmez (tara.py → kopya-sapma). JS eşi: metin.mjs (açıklamalar orada, vakalar ortak)."""
import re
import unicodedata

SURUM = '1.0.0'


def _kucult(s):
    s = unicodedata.normalize('NFC', '' if s is None else str(s)).replace('\ufeff', '')
    return s.replace('İ', 'i').replace('I', 'i').lower().replace('ı', 'i').replace('i\u0307', 'i')


def _bosluk(s):
    return re.sub(r'[\s\u00a0]+', ' ', s).strip()


def ad_anahtari(s):
    """Aynı ad mı? Büyük/küçük harf, I/ı/İ/i ve boşluk farkı yok sayılır; ş ile s ayrı kalır."""
    return _bosluk(unicodedata.normalize('NFC', _kucult(s)))


def katla(s):
    """Arama anahtarı: Türkçe harf ve aksan da katlanır."""
    return _bosluk(re.sub('[\u0300-\u036f]', '', unicodedata.normalize('NFD', _kucult(s))))


def ara(sorgu, *alanlar):
    s = katla(sorgu)
    m = katla(' '.join(str(a) for a in alanlar if a not in (None, '')))
    return not s or all(k in m for k in s.split(' '))


def _uzaklik(a, b, ust):
    if abs(len(a) - len(b)) > ust:
        return ust + 1
    onceki = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        satir = [i]
        for j, y in enumerate(b, 1):
            satir.append(min(onceki[j] + 1, satir[j - 1] + 1, onceki[j - 1] + (x != y)))
        if min(satir) > ust:
            return ust + 1
        onceki = satir
    return onceki[-1]


def ad_bul(yazilan, adlar):
    """→ (indeks, oneriler). Bulunamazsa indeks -1; birden çok aday varsa seçmez, önerir."""
    a, k = ad_anahtari(yazilan), katla(yazilan)
    if not k:
        return -1, []
    for i, x in enumerate(adlar):
        if ad_anahtari(x) == a:
            return i, []
    kat = [katla(x) for x in adlar]
    ayni = [i for i, x in enumerate(kat) if x == k]
    if len(ayni) == 1:
        return ayni[0], []
    if ayni:
        return -1, [adlar[i] for i in ayni[:5]]
    ust = max(1, min(3, len(k) // 3))
    puanli = [(0 if k in x or (len(x) > 2 and x in k) else _uzaklik(k, x, ust), i) for i, x in enumerate(kat)]
    return -1, [adlar[i] for p, i in sorted(puanli) if p <= ust][:5]


def bulunamadi(konu, yazilan, oneriler, secenekler=(), dil='tr'):
    en, kalan = dil == 'en', len(secenekler) - 20
    liste = ', '.join(secenekler[:20]) + ((f' and {kalan} more' if en else f' ve {kalan} seçenek daha') if kalan > 0 else '')
    bas = f'{konu} not found: {yazilan}' if en else f'{konu} bulunamadı: {yazilan}'
    if oneriler:
        return f"{bas} · {'Did you mean' if en else 'Bunu mu demek istediniz'}: {', '.join(oneriler)}"
    return f"{bas} · {'Options' if en else 'Seçenekler'}: {liste}" if liste else bas
