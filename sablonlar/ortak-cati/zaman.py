"""Ortak çatı paket 3: tarih ve saat. Kaynak: ysfdurak.com/sablonlar/ortak-cati/zaman.py
Kopya esitle.sh ile gelir, elle değişmez (tara.py → kopya-sapma). JS eşi: zaman.mjs (açıklamalar orada, vakalar ortak)."""
import re
from calendar import monthrange
from datetime import date, datetime, timedelta, timezone

SURUM = '1.0.0'
TR = timezone(timedelta(hours=3))   # Türkiye 27 Mart 2016'dan beri kesintisiz UTC+3


def _an(zaman):
    if zaman is None:
        return datetime.now(TR)
    if isinstance(zaman, datetime):
        if zaman.tzinfo is None:
            raise ValueError('saat dilimi olmayan an: hangi saat olduğu bilinmiyor')
        return zaman.astimezone(TR)
    return datetime.fromtimestamp(zaman / 1000, TR)


def tr_gunu(zaman=None):
    """Türkiye takvim günü (YYYY-AA-GG). zaman: epoch ms, saat dilimli datetime ya da None (şimdi)."""
    return _an(zaman).date().isoformat()


def yerel_gun():
    """Kullanıcının bilgisayarındaki takvim günü."""
    return date.today().isoformat()


def gun_gecerli(g):
    if not isinstance(g, str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', g):
        return False
    try:
        date.fromisoformat(g)
        return True
    except ValueError:
        return False


def gun_oku(v):
    """"2026-12-27" ya da "27.12.2026" → "2026-12-27"; takvimde yoksa None."""
    s = '' if v is None else str(v).strip()
    m = re.fullmatch(r'([0-9]{2})\.([0-9]{2})\.([0-9]{4})', s)
    g = f'{m[3]}-{m[2]}-{m[1]}' if m else s
    return g if gun_gecerli(g) else None


def gun_yaz(gun, dil='tr'):
    return ('/' if dil == 'en' else '.').join((gun[8:10], gun[5:7], gun[:4])) if gun else '–'


def gun_ekle(gun, n):
    return (date.fromisoformat(gun) + timedelta(days=n)).isoformat()


def gun_farki(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def ay_ekle(gun, n, hedef_gun=None):
    """Aylık tekrar; hedef_gun ayrı saklanır (zaman.mjs ayEkle)."""
    d = date.fromisoformat(gun)
    yil, ay = divmod(d.year * 12 + d.month - 1 + n, 12)
    return date(yil, ay + 1, min(hedef_gun or d.day, monthrange(yil, ay + 1)[1])).isoformat()


def vardiya_gunu(zaman, gun_basi='07:00'):
    """Anın ait olduğu vardiya günü; gece yarısını aşan vardiya başladığı güne yazılır."""
    s, d = map(int, gun_basi.split(':'))
    return (_an(zaman) - timedelta(hours=s, minutes=d)).date().isoformat()


def pencerede(t, bas, bit):
    return bas <= t < bit
