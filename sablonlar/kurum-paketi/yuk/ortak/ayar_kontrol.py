#!/usr/bin/env python3
"""Ortak yük testinin kap ayarı, projenin gerçek kurulum ayarıyla aynı mı? (Aralık 2026)

Neden: 9 Aralık gece testinde Pusula 1000 kişide "JavaScript heap out of memory" ile düştü. Kod değil, test ayarı
yanlıştı: projeler.json Pusula'yı 512m kapta ve NODE_OPTIONS'sız açıyordu; canlıda 1g kap ve 768 MB Node yığını var.
Test canlıyı ölçmüyordu ve kimse fark etmedi (hata defteri). Bu denetim her yük testinden önce farkı yakalar.

Karşılaştırılan (projeler.json kaydı ↔ depodaki compose dosyası):
  - bellek sınırı: "mem" ↔ mem_limit
  - Node yığını: env.NODE_OPTIONS içindeki --max-old-space-size ↔ compose'taki aynı ayar (biri varsa öteki de olmalı)
Kaynak dosya: "-kurum" kayıtları ve kurum Dockerfile'ıyla kurulanlar (dockerfile: kurulum/...) → kurulum/compose.yml;
"klasor" verilen (ör. ysfdurak.com/sunucu/olcum) → <klasor>/compose.yml; ötekiler → deploy/docker-compose.ortak.yml
(canlı VPS). Kayıtta "ayar_kaynagi" alanı bunu değiştirir.

Kullanım:
  python3 ayar_kontrol.py                 # depolar GitHub'dan (raw) okunur; fark varsa çıkış 1
  python3 ayar_kontrol.py --yerel KLASOR  # depolar KLASOR/<depo-adı>/ altında klonlu (test ve çevrimdışı)
"""
import json
import os
import re
import sys
import urllib.request

BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(os.path.dirname(BURASI)))  # ysfdurak.com deposu


def mb(deger):
    """'512m', '1g', '768M', '2G', 768 → MB (int); okunamazsa None"""
    if deger is None:
        return None
    m = re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*([kKmMgG]?)[bB]?\s*', str(deger))
    if not m:
        return None
    n, b = float(m.group(1)), m.group(2).lower()
    return int(round(n / 1024 if b == 'k' else n * 1024 if b == 'g' else n))


def yigin(metin):
    m = re.search(r'--max-old-space-size=(\d+)', metin or '')
    return int(m.group(1)) if m else None


def kaynak_yolu(ad, kayit):
    if kayit.get('ayar_kaynagi'):
        return kayit['ayar_kaynagi']
    if kayit.get('klasor'):
        return kayit['klasor'].rstrip('/') + '/compose.yml'
    if ad.endswith('-kurum') or str(kayit.get('dockerfile', '')).startswith('kurulum/'):
        return 'kurulum/compose.yml'
    return 'deploy/docker-compose.ortak.yml'


def servis_ayari(metin, kap):
    """compose metninden (YAML ayrıştırıcısız, girinti ile) servis bloklarını çıkarır; kap adıyla eşleşeni,
    yoksa mem_limit'i olan ilk servisi döndürür: (mem_limit, max-old-space-size)"""
    bloklar, ad, satirlar, servislerde = {}, None, [], False
    for s in (metin or '').splitlines():
        if re.match(r'^services:\s*$', s):
            servislerde = True
            continue
        if servislerde and re.match(r'^\S', s):
            servislerde = False
        if not servislerde:
            continue
        m = re.match(r'^  ([A-Za-z0-9_.-]+):\s*$', s)
        if m:
            if ad:
                bloklar[ad] = '\n'.join(satirlar)
            ad, satirlar = m.group(1), []
        elif ad:
            satirlar.append(s)
    if ad:
        bloklar[ad] = '\n'.join(satirlar)

    def ayar(b):
        m = re.search(r'^\s+mem_limit:\s*["\']?([^"\'\s#]+)', b, re.M)
        cn = re.search(r'^\s+container_name:\s*["\']?([^"\'\s#]+)', b, re.M)
        return (m.group(1) if m else None), yigin(b), (cn.group(1) if cn else None)
    for a, b in bloklar.items():
        _, _, cn = ayar(b)
        if kap in (a, cn):
            return ayar(b)[:2]
    for b in bloklar.values():
        if ayar(b)[0]:
            return ayar(b)[:2]
    return None, None


def oku(depo, yol, yerel):
    if depo.endswith('/ysfdurak.com') and os.path.isfile(os.path.join(KOK, yol)):
        return open(os.path.join(KOK, yol), encoding='utf-8').read()
    if yerel:
        p = os.path.join(yerel, depo.split('/')[-1], yol)
        return open(p, encoding='utf-8').read() if os.path.isfile(p) else None
    try:
        with urllib.request.urlopen(f'https://raw.githubusercontent.com/{depo}/HEAD/{yol}', timeout=20) as r:
            return r.read().decode('utf-8')
    except Exception:
        return None


def denetle(projeler, yerel=None):
    fark, okunamadi = [], []
    for ad, k in projeler.items():
        yol = kaynak_yolu(ad, k)
        metin = oku(k['depo'], yol, yerel)
        if metin is None:
            okunamadi.append(f'{ad}: {k["depo"]}/{yol} okunamadı')
            continue
        mem, yg = servis_ayari(metin, k.get('kap', ad))
        test_mem, test_yg = mb(k.get('mem')), yigin((k.get('env') or {}).get('NODE_OPTIONS'))
        if mem is None:
            okunamadi.append(f'{ad}: {yol} içinde mem_limit yok')
        elif mb(mem) != test_mem:
            fark.append(f'{ad}: bellek test {k.get("mem")} ↔ {yol} {mem}')
        if yg != test_yg:
            fark.append(f'{ad}: Node yığını test {test_yg or "yok"} ↔ {yol} {yg or "yok"} (--max-old-space-size)')
    return fark, okunamadi


def main():
    yerel = sys.argv[sys.argv.index('--yerel') + 1] if '--yerel' in sys.argv else None
    projeler = json.load(open(os.path.join(BURASI, 'projeler.json'), encoding='utf-8'))['projeler']
    fark, okunamadi = denetle(projeler, yerel)
    for x in okunamadi:
        print(f'::warning::Ayar kaynağı okunamadı: {x}')
    for x in fark:
        print(f'::error::Yük testi ayarı kurulumdan farklı: {x}')
    print(f'{len(projeler)} kayıt: {len(fark)} fark, {len(okunamadi)} okunamadı.')
    sys.exit(1 if fark else 0)


if __name__ == '__main__':
    main()
