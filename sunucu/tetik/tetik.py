#!/usr/bin/env python3
"""Tetikçi: GitHub iş akışlarını sunucudan, takvimdeki saatte başlatır (workflow_dispatch).
Sunucuda /usr/local/bin/ysf-tetik olarak durur; cron 5 dakikada bir çalıştırır (kurulum-tetik.sh).

Neden (10 Aralık 2026): GitHub zamanlanmış çalışmaları bu hesapta 7–14 saat geç başlatıyordu; 03:17'ye kurulu gece
yük testi öğleden sonra koşuyor, 10 dakikalık sağlık kontrolü günde 1–2 kez koşuyordu. İş akışları yine GitHub
makinesinde koşar (statik ve sunucudaki bütün projeler); sunucu yalnız "şimdi başla" der.

  ysf-tetik                     → zamanı gelmiş satırları tetikle (cron bunu çağırır)
  ysf-tetik dene                → anahtar her iş akışını görüyor mu; telefona deneme bildirimi
  ysf-tetik simdi DEPO AKIS     → tek iş akışını hemen, takvimdeki girdileriyle başlat (ör. ysf-tetik simdi ysfdurak.com ortak-yuk-testi.yml)
  ysf-tetik durum               → son tetiklemeler ve bir sonraki zamanlar

Kural: bir satırın her zaman dilimi (ör. 11 Aralık 01:07) en çok bir kez tetiklenir. Sunucu o saatte kapalıysa ve
PENCERE dakika içinde açılırsa geç de olsa tetiklenir; daha eskiyse atlanır (bayat test başlatılmaz).
Başarısız tetikleme telefona (nöbetçinin ntfy konusu) bildirilir ve pencere bitene kadar her turda yeniden denenir.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

TR = ZoneInfo('Europe/Istanbul')
KOK = os.environ.get('TETIK_KOK', '/var/lib/ysf-tetik')
TAKVIM = os.environ.get('TETIK_TAKVIM', '/usr/local/share/ysf-tetik/takvim.txt')
API = os.environ.get('TETIK_API', 'https://api.github.com').rstrip('/')
SAHIP = os.environ.get('TETIK_SAHIP', 'ysfdurak')
PENCERE = int(os.environ.get('TETIK_PENCERE', '90'))  # dakika


def ortam_dosyasi(yol):
    """KEY=deger satırlarını (yorum ve boş satır hariç) os.environ'a ekler; zaten tanımlı olanı ezmez."""
    try:
        with open(yol, encoding='utf-8') as f:
            satirlar = f.read().splitlines()
        for s in satirlar:
            s = s.strip()
            if s and not s.startswith('#') and '=' in s:
                k, v = s.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"\''))
    except OSError:
        pass


def simdi():
    if os.environ.get('TETIK_SIMDI'):
        return dt.datetime.fromisoformat(os.environ['TETIK_SIMDI']).astimezone(TR)
    return dt.datetime.now(TR)


def takvim_oku(yol=None):
    satirlar = []
    with open(yol or TAKVIM, encoding='utf-8') as f:
        metin = f.read().splitlines()
    for no, s in enumerate(metin, 1):
        s = s.split('#', 1)[0].strip()
        if not s:
            continue
        p = s.split()
        if len(p) < 7:
            raise ValueError(f'takvim {no}. satır: en az 7 alan olmalı (dakika saat gün ay haftagünü depo akış): {s}')
        girdiler = {}
        for g in p[7:]:  # ad=deger: iş akışının workflow_dispatch girdisi (gece koşusu elle koşudan farklıysa)
            if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_-]*=\S*', g):
                raise ValueError(f'takvim {no}. satır: girdi ad=deger biçiminde olmalı: {g}')
            ad, deger = g.split('=', 1)
            girdiler[ad] = deger
        for alan in p[:5]:
            if alan != '*' and not all(x.isdigit() for x in alan.split(',')):
                raise ValueError(f'takvim {no}. satır: yalnız *, sayı ya da virgüllü sayı: {alan}')
        satirlar.append({'zaman': p[:5], 'depo': p[5], 'akis': p[6], 'girdiler': girdiler})
    return satirlar


def uyar(alan, deger):
    return alan == '*' or deger in {int(x) for x in alan.split(',')}


def eslesir(zaman, an):
    dk, sa, gun, ay, hg = zaman
    return (uyar(dk, an.minute) and uyar(sa, an.hour) and uyar(gun, an.day) and uyar(ay, an.month)
            and uyar(hg, (an.weekday() + 1) % 7))


def son_zaman(zaman, an, pencere=PENCERE):
    """an'dan geriye pencere dakika içinde takvime uyan en yakın dakika; yoksa None."""
    t = an.replace(second=0, microsecond=0)
    for _ in range(pencere + 1):
        if eslesir(zaman, t):
            return t
        t -= dt.timedelta(minutes=1)
    return None


def sonraki_zaman(zaman, an, gun=40):
    t = an.replace(second=0, microsecond=0) + dt.timedelta(minutes=1)
    for _ in range(gun * 24 * 60):
        if eslesir(zaman, t):
            return t
        t += dt.timedelta(minutes=1)
    return None


def istek(yontem, yol, govde=None):
    tok = os.environ.get('GITHUB_TOKEN', '')
    r = urllib.request.Request(API + yol, method=yontem, data=json.dumps(govde).encode() if govde is not None else None,
                               headers={'Accept': 'application/vnd.github+json', 'Authorization': f'Bearer {tok}',
                                        'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'ysf-tetik'})
    try:
        with urllib.request.urlopen(r, timeout=20) as y:
            veri = y.read()
            return y.status, (json.loads(veri) if veri else None)
    except urllib.error.HTTPError as e:
        try:
            mesaj = json.loads(e.read() or b'{}').get('message', '')
        except Exception:
            mesaj = ''
        return e.code, {'message': mesaj}
    except Exception as e:  # ağ yok, zaman aşımı
        return 0, {'message': f'{type(e).__name__}: {e}'}


_DAL = {}


def ana_dal(depo):
    if depo not in _DAL:
        kod, veri = istek('GET', f'/repos/{SAHIP}/{depo}')
        _DAL[depo] = (veri or {}).get('default_branch') if kod == 200 else None
    return _DAL[depo]


def depo_dal(ad):
    """'kesit-sql@kaynak' → ('kesit-sql', 'kaynak'); dal yazılmamışsa ('kesit-sql', None), yani ana dal."""
    depo, _, dal = ad.partition('@')
    return depo, dal or None


def tetikle(ad, akis, girdiler=None):
    """(başarılı mı, açıklama)"""
    depo, dal = depo_dal(ad)
    dal = dal or ana_dal(depo)
    if not dal:
        return False, f'{depo}: depo okunamadı (anahtar bu depoyu görmüyor ya da ağ yok)'
    govde = {'ref': dal, **({'inputs': girdiler} if girdiler else {})}
    kod, veri = istek('POST', f'/repos/{SAHIP}/{depo}/actions/workflows/{akis}/dispatches', govde)
    if kod == 204:
        return True, f'{depo}/{akis} başlatıldı ({dal})'
    return False, f'{depo}/{akis}: HTTP {kod} {(veri or {}).get("message", "")}'.rstrip()


def haber(baslik, metin):
    url = os.environ.get('NOBETCI_URL', '')
    if not url:
        print(f'BİLDİRİM (adres yok): {baslik} — {metin}', file=sys.stderr)
        return
    govde = json.dumps({'topic': url.rsplit('/', 1)[1], 'title': baslik, 'message': metin, 'priority': 4,
                        'tags': ['alarm_clock']}).encode()
    try:
        urllib.request.urlopen(urllib.request.Request(url.rsplit('/', 1)[0], data=govde,
                                                      headers={'Content-Type': 'application/json'}), timeout=10)
    except Exception as e:
        print(f'bildirim gönderilemedi: {baslik} ({e})', file=sys.stderr)


def durum_oku():
    try:
        with open(os.path.join(KOK, 'durum.json'), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {'yapildi': {}, 'haber': {}}


def durum_yaz(d):
    os.makedirs(KOK, exist_ok=True)
    sinir = (simdi() - dt.timedelta(days=45)).isoformat()
    for k in ('yapildi', 'haber'):  # 45 günden eski anahtarlar silinir (aylık satırlar için yeterli)
        d[k] = {a: z for a, z in d.get(k, {}).items() if z >= sinir}
    gecici = os.path.join(KOK, '.durum.json')
    with open(gecici, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(gecici, os.path.join(KOK, 'durum.json'))


def gunluk(metin):
    os.makedirs(KOK, exist_ok=True)
    with open(os.path.join(KOK, 'gunluk.txt'), 'a', encoding='utf-8') as f:
        f.write(f'{simdi().isoformat(timespec="seconds")} {metin}\n')


def tur():
    an, d = simdi(), durum_oku()
    hatalar = 0
    for s in takvim_oku():
        z = son_zaman(s['zaman'], an)
        if not z:
            continue
        anahtar = f'{s["depo"]}/{s["akis"]}@{z.isoformat(timespec="minutes")}'
        if anahtar in d['yapildi']:
            continue
        ok, aciklama = tetikle(s['depo'], s['akis'], s['girdiler'])
        gunluk(('TAMAM ' if ok else 'HATA ') + aciklama + f' (zaman {z:%d.%m %H:%M})')
        if ok:
            d['yapildi'][anahtar] = an.isoformat()
        else:
            hatalar += 1
            if anahtar not in d['haber']:  # aynı zaman dilimi için bir kez haber ver, sessizce yeniden dene
                haber('Tetikçi: iş akışı başlatılamadı', f'{aciklama}. Pencere ({PENCERE} dk) bitene kadar yeniden denenecek. '
                      'Kontrol: sudo ysf-tetik dene')
                d['haber'][anahtar] = an.isoformat()
    durum_yaz(d)
    return 1 if hatalar else 0


def dene():
    sorun = 0
    gorulen = set()
    for s in takvim_oku():
        k = (s['depo'], s['akis'])
        if k in gorulen:
            continue
        gorulen.add(k)
        kod, veri = istek('GET', f'/repos/{SAHIP}/{depo_dal(s["depo"])[0]}/actions/workflows/{s["akis"]}')
        if kod == 200 and (veri or {}).get('state') == 'active':
            print(f'tamam   {s["depo"]}/{s["akis"]}')
        else:
            sorun += 1
            print(f'SORUN   {s["depo"]}/{s["akis"]}: HTTP {kod} {(veri or {}).get("state") or (veri or {}).get("message", "")}')
    print(f'{len(gorulen)} iş akışı, {sorun} sorun. (Yazma izni ilk tetiklemede denenir: sudo ysf-tetik simdi ysfdurak.com is-izleme.yml)')
    haber('Tetikçi deneme bildirimi', f'{len(gorulen)} iş akışı, {sorun} sorun.')
    return 1 if sorun else 0


def goster():
    an = simdi()
    try:
        with open(os.path.join(KOK, 'gunluk.txt'), encoding='utf-8') as f:
            print(''.join(f.readlines()[-15:]), end='')
    except OSError:
        print('(henüz tetikleme yok)')
    print('\nSıradakiler:')
    sira = sorted(((sonraki_zaman(s['zaman'], an), s) for s in takvim_oku()), key=lambda x: x[0] or an)
    for z, s in sira[:8]:
        print(f'  {z:%d.%m %a %H:%M}  {s["depo"]}/{s["akis"]}')
    return 0


def main(argv):
    ortam_dosyasi('/etc/ysf-nobetci.env')
    ortam_dosyasi(os.environ.get('TETIK_ENV', '/etc/ysf-tetik.env'))
    if not os.environ.get('GITHUB_TOKEN') and (not argv or argv[0] != 'durum'):
        print('GITHUB_TOKEN yok: /etc/ysf-tetik.env (kurulum: bash ~/ysfdurak.com/sunucu/kurulum-tetik.sh)', file=sys.stderr)
        return 2
    if not argv:
        return tur()
    if argv[0] == 'dene':
        return dene()
    if argv[0] == 'simdi' and len(argv) == 3:
        girdiler = next((s['girdiler'] for s in takvim_oku() if (s['depo'], s['akis']) == (argv[1], argv[2])), None)
        ok, aciklama = tetikle(argv[1], argv[2], girdiler)
        gunluk(('TAMAM ' if ok else 'HATA ') + aciklama + ' (elle)')
        print(aciklama)
        return 0 if ok else 1
    if argv[0] == 'durum':
        return goster()
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
