#!/usr/bin/env python3
"""Bozma testi: koda bilerek tek bir yanlış yazar, projenin testlerini koşar. Testler yeşil kalıyorsa o kuralı kimse beklemiyordur.

Projeye kopyalanmaz: projede yalnız kural listesi (tests/bozma.json) ve haftalık çağıran iş akışı durur, aracı ortak iş akışı
(.github/workflows/bozma.yml) bu depodan alır. Yalnız Python standart kitaplığı.

Neden (31 Aralık 2026): Emanet'in 506 testi yeşildi; 50 kural tek tek bozulunca 19'unu hiçbir test görmedi (hata defteri).

Kullanım (projenin klasöründe): python3 ../ysfdurak.com/araclar/bozma/bozma.py [--yalniz kural|rastgele] [--dilim 1/4]
                                [--sec R01,R02] [--tohum 20270102] [--adet 20] [--liste] [--bayat]
  --bayat  test koşmaz: listedeki her "eski" metin kodda tam bir kez geçiyor ve bozulunca derleniyor mu (PR'da, saniyeler)
Ayar ve ekleme adımları: README.md
Çıkış: 0 her kural korunuyor · 1 korunmayan ya da bayat kural var · 2 denetlenemedi (temiz kodda test kırmızı, ayar hatalı).
"""
import argparse
import fnmatch
import json
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

SURUM = 1
KOPYALANMAZ = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '.venv', 'venv', 'dist', 'tmp', '.wrangler'}
# (desen, yerine): rastgele bölümün yanlışları. Boşluklu karşılaştırma: ok (=>), tür ve HTML işaretleri karışmasın.
YANLISLAR = [(r' >= ', ' > '), (r' <= ', ' < '), (r' > ', ' >= '), (r' < ', ' <= '), (r' === ', ' !== '), (r' !== ', ' === '),
             (r' == ', ' != '), (r' != ', ' == '), (r' && ', ' || '), (r' \|\| ', ' && '), (r' and ', ' or '), (r' or ', ' and '),
             (r'\breturn true\b', 'return false'), (r'\breturn false\b', 'return true'),
             (r'\breturn True\b', 'return False'), (r'\breturn False\b', 'return True')]


class AyarHatasi(Exception):
    pass


def maskele(metin, uzanti):
    """Yorum ve tırnak içi boşlukla örtülür (uzunluk aynı kalır): yanlış yalnız koda yazılır, iletiye değil."""
    if uzanti == '.py':
        d = r'("""|\'\'\')(?:\\[\s\S]|(?!\1)[^\\])*\1|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|#[^\n]*'
    else:
        d = r'`(?:\\.|[^`\\])*`|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|/\*[\s\S]*?\*/|(?<![:\\])//[^\n]*'
    return re.sub(d, lambda m: re.sub(r'[^\n]', ' ', m.group(0)), metin)


def rastgele_yanlislar(kok, kaynaklar, tohum, adet, haric=()):
    """kaynaklar: dosya desenleri. Aynı tohum aynı yanlışları verir."""
    aday = []
    for klasor, alt, dosyalar in os.walk(kok):
        alt[:] = sorted(a for a in alt if a not in KOPYALANMAZ)
        for ad in sorted(dosyalar):
            yol = os.path.relpath(os.path.join(klasor, ad), kok).replace(os.sep, '/')
            if not any(fnmatch.fnmatch(yol, k) for k in kaynaklar) or any(fnmatch.fnmatch(yol, h) for h in haric):
                continue
            metin = oku(os.path.join(kok, yol))
            ortulu = maskele(metin, os.path.splitext(yol)[1])
            for desen, yeni in YANLISLAR:
                aday += [(yol, m.start(), m.end(), yeni) for m in re.finditer(desen, ortulu)]
    if not aday:
        raise AyarHatasi(f'rastgele bölümde yanlış yazılacak yer yok: {", ".join(kaynaklar)}')
    aday.sort()
    sonuc = []
    for yol, bas, bit, yeni in random.Random(tohum).sample(aday, min(adet, len(aday))):
        metin = oku(os.path.join(kok, yol))
        satir = metin.count('\n', 0, bas) + 1
        sonuc.append(dict(id=f'{yol}:{satir}', dosya=yol, konum=(bas, bit), yeni=yeni,
                          kural=f'`{metin[bas:bit].strip()}` → `{yeni.strip()}`: {metin.splitlines()[satir - 1].strip()[:110]}'))
    return sonuc


def oku(yol):
    with open(yol, encoding='utf-8', newline='') as f:
        return f.read()


def yaz(yol, metin):
    with open(yol, 'w', encoding='utf-8', newline='') as f:
        f.write(metin)


def boz(metin, k):
    if 'konum' in k:
        bas, bit = k['konum']
        return metin[:bas] + k['yeni'] + metin[bit:]
    n = metin.count(k['eski'])
    if n != 1:
        raise AyarHatasi(f'"eski" metni {n} kez geçiyor, tam bir kez geçmeli: kod değişmiş, kuralı güncelle')
    if k['eski'] == k['yeni']:
        raise AyarHatasi('"eski" ile "yeni" aynı')
    return metin.replace(k['eski'], k['yeni'])


def derlenir_mi(yol):
    """Yazım hatası her testi düşürür ve "yakalandı" gibi görünür; böyle bir yanlış hiçbir şey sınamaz."""
    if yol.endswith('.py'):
        try:
            compile(oku(yol), yol, 'exec')
        except SyntaxError as e:
            return str(e)
    elif yol.endswith(('.js', '.mjs', '.cjs')) and shutil.which('node'):
        r = subprocess.run(['node', '--check', yol], capture_output=True, text=True)
        if r.returncode:
            return (r.stderr.strip().splitlines() or ['node --check'])[-1]
    return None


def kos(komut, kok, sure):
    """(çıkış kodu ya da None: süre doldu, saniye, çıktı). Süre dolunca alt süreçler de kapanır."""
    t = time.time()
    ortam = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', BOZMA_TESTI='1')
    p = subprocess.Popen(komut, shell=True, cwd=kok, env=ortam, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding='utf-8', errors='replace', start_new_session=True)
    try:
        cikti, _ = p.communicate(timeout=sure)
        return p.returncode, time.time() - t, cikti
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        cikti, _ = p.communicate()
        return None, time.time() - t, cikti or ''


def hata_satirlari(cikti):
    onemli = [x for x in cikti.splitlines() if re.search(r'^not ok|^FAILED|^ERROR|Error:|^E  ', x)]
    return '\n'.join(onemli[:30]) or cikti[-2500:]


def kopyala(kok, hedef):
    shutil.copytree(kok, hedef, symlinks=True, ignore=lambda d, adlar: [a for a in adlar if a in KOPYALANMAZ])
    for klasor, alt, _ in os.walk(kok):
        if 'node_modules' in alt:   # kopyalamak yerine bağla: büyük ve değişmiyor
            os.symlink(os.path.join(os.path.abspath(klasor), 'node_modules'),
                       os.path.join(hedef, os.path.relpath(klasor, kok), 'node_modules'))
        alt[:] = [a for a in alt if a not in KOPYALANMAZ]
    if shutil.which('git') and os.path.isdir(os.path.join(kok, '.git')):   # git grep ile kaynak tarayan testler depo ister (Pusula)
        for komut in (['init', '-q'], ['add', '-A'], ['-c', 'user.name=bozma', '-c', 'user.email=bozma@localhost', 'commit', '-qm', 'kopya']):
            subprocess.run(['git', *komut], cwd=hedef, check=True, capture_output=True)


def ayar_oku(yol):
    a = json.loads(oku(yol))
    if not a.get('komut'):
        raise AyarHatasi('"komut" (testleri koşan komut) yok')
    gorulen = set()
    for k in a.get('kurallar', []):
        eksik = [x for x in ('id', 'dosya', 'eski', 'yeni', 'kural') if not isinstance(k.get(x), str) or (x != 'yeni' and not k[x])]
        if eksik:
            raise AyarHatasi(f'{k.get("id", "?")}: eksik alan {", ".join(eksik)}')
        if k['id'] in gorulen:
            raise AyarHatasi(f'{k["id"]}: aynı ad iki kez')
        gorulen.add(k['id'])
    return a


def calistir(kok, ayar, kurallar, yazdir=print):
    """Her kuralı temiz kopyada bozar. Döner: [{id, kural, durum, sn, ayrinti}]; durum: yakalandi, sure, acik, denk, bayat."""
    gecici = tempfile.mkdtemp(prefix='bozma-')
    kopya = os.path.join(gecici, os.path.basename(os.path.abspath(kok)))
    try:
        kopyala(kok, kopya)
        komutlar, taban = {k.get('test') or ayar['komut'] for k in kurallar} | ({ayar['hizli']} if ayar.get('hizli') else set()), {}
        for komut in sorted(komutlar):   # önce temiz kod: burada kırmızıysa hiçbir sonuç anlam taşımaz
            kod, sn, cikti = kos(komut, kopya, ayar.get('sure_siniri', 900))
            if kod != 0:
                raise AyarHatasi(f'temiz kodda test {"bitmedi" if kod is None else "kırmızı"}: {komut}\n{hata_satirlari(cikti)}')
            taban[komut] = sn
            yazdir(f'TEMİZ     {sn:5.0f} sn  {komut}')
        sonuc = []
        for k in kurallar:
            komut, yol = k.get('test') or ayar['komut'], os.path.join(kopya, k['dosya'])
            r = dict(id=k['id'], kural=k['kural'], sn=0, ayrinti='')
            try:
                asil = oku(yol)
                yaz(yol, boz(asil, k))
            except (AyarHatasi, OSError) as e:
                r.update(durum='bayat', ayrinti=str(e))
            else:
                try:
                    hata = derlenir_mi(yol)
                    if hata:
                        r.update(durum='bayat', ayrinti=f'bozulan dosya derlenmiyor: {hata}')
                    else:
                        sira = [ayar['hizli']] if ayar.get('hizli') and not k.get('test') else []   # kısa takım yakalarsa bütün takım koşmaz
                        for komut_ in [*sira, komut]:
                            kod, sn, _ = kos(komut_, kopya, max(60, taban[komut_] * 4))
                            r['sn'] += sn
                            if kod != 0:
                                break
                        durum = 'sure' if kod is None else ('yakalandi' if kod else ('denk' if k.get('denk') else 'acik'))
                        r.update(durum=durum, ayrinti=k.get('denk', '') if durum == 'denk' else '')
                finally:
                    yaz(yol, asil)
            sonuc.append(r)
            ad = {'yakalandi': 'YAKALANDI', 'sure': 'YAKALANDI (süre doldu)', 'acik': 'AÇIK', 'denk': 'DENK', 'bayat': 'BAYAT'}[r['durum']]
            yazdir(f'{ad:9} {r["sn"]:5.0f} sn  {k["id"]}: {k["kural"]}' + (f'  [{r["ayrinti"]}]' if r['ayrinti'] else ''))
        return sonuc
    finally:
        shutil.rmtree(gecici, ignore_errors=True)


def bayat_kurallar(kok, kurallar):
    """Kod değişince uymayan kurallar: haftayı beklemeden, kodu değiştiren PR'da görünür."""
    sonuc = []
    with tempfile.TemporaryDirectory() as g:
        for k in kurallar:
            try:
                gecici = os.path.join(g, os.path.basename(k['dosya']))
                yaz(gecici, boz(oku(os.path.join(kok, k['dosya'])), k))
                # ES modülü ".js" geçici klasörde CommonJS sayılır; uzantı söylenir. Paketin türü projeden okunur.
                if gecici.endswith('.js') and '"type": "module"' in _paket(kok, k['dosya']):
                    os.replace(gecici, gecici[:-3] + '.mjs')
                    gecici = gecici[:-3] + '.mjs'
                hata = derlenir_mi(gecici)
                if hata:
                    raise AyarHatasi(f'bozulan dosya derlenmiyor: {hata}')
            except (AyarHatasi, OSError) as e:
                sonuc.append((k['id'], str(e)))
    return sonuc


def _paket(kok, dosya):
    d = os.path.dirname(dosya)
    while True:
        p = os.path.join(kok, d, 'package.json')
        if os.path.exists(p):
            return oku(p)
        if not d:
            return ''
        d = os.path.dirname(d)


def ozetle(sonuc, bolum):
    say = lambda *d: sum(r['durum'] in d for r in sonuc)  # noqa: E731
    satir = f'ÖZET {bolum}: {len(sonuc)} yanlış yazıldı, {say("yakalandi", "sure")} yakalandı, {say("acik")} açık, {say("denk")} denk, {say("bayat")} bayat'
    print(satir)
    hedef = os.environ.get('GITHUB_STEP_SUMMARY')
    if hedef:
        with open(hedef, 'a', encoding='utf-8') as f:
            f.write(f'### Bozma testi, {bolum}\n{satir}\n\n')
            f.writelines(f'- **{r["durum"].upper()}** {r["id"]}: {r["kural"]} {r["ayrinti"]}\n' for r in sonuc if r['durum'] in ('acik', 'bayat'))
    return say('acik'), say('bayat')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--ayar', default='tests/bozma.json')
    p.add_argument('--kok', default='.')
    p.add_argument('--yalniz', choices=['kural', 'rastgele'], default='kural')
    p.add_argument('--dilim', default='1/1', help='kaçıncı/kaç parça; CI’da işi böler')
    p.add_argument('--sec', default='', help='virgüllü kural adları')
    p.add_argument('--tohum', default=time.strftime('%Y%m%d'))
    p.add_argument('--adet', type=int, default=20)
    p.add_argument('--liste', action='store_true')
    p.add_argument('--bayat', action='store_true')
    a = p.parse_args(argv)
    try:
        ayar = ayar_oku(os.path.join(a.kok, a.ayar))
        if a.yalniz == 'kural':
            kurallar = [k for k in ayar.get('kurallar', []) if not a.sec or k['id'] in a.sec.split(',')]
        else:
            r = ayar.get('rastgele') or {}
            kurallar = rastgele_yanlislar(a.kok, r.get('kaynak') or [], int(a.tohum), a.adet, r.get('haric', []))
            kurallar = [dict(k, test=r.get('test')) for k in kurallar]
        i, n = (int(x) for x in a.dilim.split('/'))
        if not 1 <= i <= n:
            raise AyarHatasi(f'dilim geçersiz: {a.dilim}')
        kurallar = kurallar[i - 1::n]
        if not kurallar:
            raise AyarHatasi('denenecek kural yok (boş liste yeşil sayılmaz)')
        if a.liste:
            print('\n'.join(f'{k["id"]}\t{k["dosya"]}\t{k["kural"]}' for k in kurallar))
            return 0
        if a.bayat:
            eski = bayat_kurallar(a.kok, kurallar)
            print('\n'.join(f'BAYAT {i}: {n}' for i, n in eski) or f'Bozma testi: {len(kurallar)} kural kodla uyuşuyor.')
            return 1 if eski else 0
        acik, bayat = ozetle(calistir(a.kok, ayar, kurallar, lambda s: print(s, flush=True)), a.yalniz)
    except (AyarHatasi, OSError, ValueError) as e:
        print(f'DENETLENEMEDİ: {e}')
        return 2
    # Rastgele bölüm rapordur: rastgele yanlışın bir kısmı davranışı değiştirmez, bunu insan ayırır; açık çıkan kural listeye taşınır.
    return 1 if (acik or bayat) and a.yalniz == 'kural' else 0


if __name__ == '__main__':
    sys.exit(main())
