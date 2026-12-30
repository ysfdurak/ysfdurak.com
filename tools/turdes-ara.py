#!/usr/bin/env python3
"""Türdeş sayımını yapar: hatanın kalıbını kapsamdaki bütün depoların güncel hâlinde arar, defter satırını yazar.

Kullanım: python3 tools/turdes-ara.py <proje> <uygulanir> "<düzenli ifade>" ['<dosya deseni>' ...]
Örnek:    python3 tools/turdes-ara.py kalkan vps "transaction\\(" '*.js'
Çıktı:    zimmet@a1b2c3d: 2 eşleşme (public/app.js, public/kuyruk.js) · nabiz@9f8e7d6: 0 eşleşme · …

Her deponun yanındaki numara, aramanın yapıldığı commit'tir: her rafın kendi barkodu gibi, başka deponun yerine geçmez.
Okunamayan depo "?" kalır (gizli depo oturuma eklenmemiş olabilir) ve denetimden geçmez. Eşleşme hata demek değildir:
eşleşen dosyalara bakılıp yanına sonuç yazılır. Klonlar geçici klasöre taze iner; çalışma klasörlerine dokunulmaz.
Kaynağı ayrı dalda duran depoda (Kesit SQL, Python, Power BI) `kaynak` dalı aranır.
"""
import concurrent.futures
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_canli import tek_klon  # noqa: E402
from hata_defteri_etiket import UYGULANIR, turdes_listesi  # noqa: E402

DISLA = [':!*.min.js', ':!**/node_modules/**', ':!*package-lock.json']


def ara(klasor, desen, dosyalar=()):
    """(kısa commit, eşleşen dosya listesi)"""
    al = lambda *a: subprocess.run(['git', *a], cwd=klasor, capture_output=True, text=True, timeout=300)
    no = al('rev-parse', 'HEAD').stdout.strip()[:10]
    r = al('grep', '-l', '-I', '-E', '-e', desen, 'HEAD', '--', *(dosyalar or ['.']), *DISLA)
    if r.returncode > 1:   # 1: eşleşme yok; fazlası arama yapılamadı, "0" sayılmaz
        raise ValueError(r.stderr.strip()[:200])
    return no, [x.split(':', 1)[1] for x in r.stdout.splitlines()]


def satir(depo, sonuc):
    if not sonuc:
        return f'{depo}: ?'
    no, f = sonuc
    return f'{depo}@{no}: {len(f)} eşleşme' + (f' ({", ".join(f[:3])}{" …" if len(f) > 3 else ""})' if f else '')


def main(proje, kapsam, desen, *dosyalar):
    kapsam = [x.strip() for x in kapsam.split(',')]
    if not set(kapsam) <= set(UYGULANIR):
        sys.exit(f'uygulanir şunlardan biri olmalı: {", ".join(UYGULANIR)}')
    liste = turdes_listesi(kapsam, [x.strip() for x in proje.split(',')])
    with tempfile.TemporaryDirectory() as gecici:
        def bir(d):
            for dal in ('kaynak', 'main'):
                k = os.path.join(gecici, f'{d}@{dal}')
                if tek_klon(d, dal, k):
                    return ara(k, desen, dosyalar)
            return None
        with concurrent.futures.ThreadPoolExecutor(6) as h:
            sonuc = dict(zip(liste, h.map(bir, liste)))
    print(f'`git grep -E "{desen}"`: ' + ' · '.join(satir(d, sonuc[d]) for d in liste))
    eksik = [d for d in liste if not sonuc[d]]
    if eksik:
        print(f'Okunamadı ({len(eksik)}): {", ".join(eksik)}', file=sys.stderr)
    return 1 if eksik else 0


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
