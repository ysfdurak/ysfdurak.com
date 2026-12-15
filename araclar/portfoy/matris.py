#!/usr/bin/env python3
"""Portföy durum tablosu: her proje için sürümler, İngilizce, kurum kiti, yük testi, gece testi, ajan, video.

Kaynak: araclar/portfoy/envanter.json (+ gece yük testi hedefleri, statik ajan listesi, site kayıtları).
Kullanım: python3 araclar/portfoy/matris.py [--projeler projeler.json] > docs/PORTFOY_DURUMU.md
projeler.json: araclar/portfoy/projeler.mjs çıktısı (sitede kartı olan projeler ve videoları).
"""
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
oku = lambda *p: json.load(open(os.path.join(KOK, *p), encoding='utf-8'))


def gece_hedefleri():
    t = open(os.path.join(KOK, '.github/workflows/ortak-yuk-testi.yml'), encoding='utf-8').read()
    m = re.search(r"inputs\.hedefler \|\| '([^']+)'", t)
    return set(m.group(1).split(',')) if m else set()


def main():
    env = oku('araclar/portfoy/envanter.json')['depolar']
    statik = {s['ad'] for s in oku('araclar/ajan/statik.json')['siteler']}
    gece = gece_hedefleri()
    pr = oku('sablonlar/kurum-paketi/yuk/ortak/projeler.json')['projeler']
    olculur = {k for k, v in pr.items() if v.get('senaryo') or (v.get('k6') or {}).get('senaryo')}
    pj = None
    if '--projeler' in sys.argv:
        pj = json.load(open(sys.argv[sys.argv.index('--projeler') + 1], encoding='utf-8'))
    video = {}
    for p in pj or []:
        for r in p['repos']:
            video[r] = ('TR+EN' if p['video'] and p['video'].get('srcEn') else 'TR' if p['video'] else 'yok', p['name'])
    IK = {'var': '✓ var', 'kismi': '◐ kısmi', 'yok': '✗ yok', 'gerekmez': '— gerekmez', 'planli': '◷ planlı'}
    KK = {'hazir': '✓ hazır', 'kismi': '◐ kısmi', 'yok': '✗ yok', 'gerekmez': '— gerekmez'}
    s = ['# Portföy durum tablosu', '',
         'Üretilen dosya: `python3 araclar/portfoy/matris.py --projeler projeler.json`. Kaynak: `araclar/portfoy/envanter.json`. '
         'Aylık portföy turu yeniden üretir; elle düzenleme, envanteri düzelt.', '',
         '| Proje | Tür | Sürümler | İngilizce | Kurum kiti | Yük testi | Gece: tek + komşu | Kullanıcı gibi ajan | Tanıtım videosu |',
         '|---|---|---|---|---|---|---|---|---|']
    notlar = []
    for depo, b in env.items():
        tur = b.get('tur', [])
        yuk = b.get('yuk') or []
        if {'gizli', 'belge'} & set(tur):
            yk, gc, aj = '—', '—', '—'
        elif {'vps', 'worker'} & set(tur):
            adlar = [y for y in yuk if not y.startswith('depo:')]
            gecede = [y for y in adlar if y in gece]
            yk = ('1000 kişi (ortak)' if any(y in olculur for y in adlar) else 'yalnız komşu olarak açılır (kendi senaryosu yok)') if adlar \
                else ('k6, depoda (haftalık)' if yuk else '✗ yok')
            gc = ('✓ her gece' + (' · kurum kipi de' if any(y.endswith('-kurum') for y in gecede) else '')) if gecede \
                else ('✓ komşu olarak her gece' if adlar else 'haftalık, yalnız tek' if yuk else '✗')
        else:
            yk, gc = 'istemci performansı (her gün)', '— (sunucusuz)'
        a = b.get('ajan')
        if {'gizli', 'belge'} & set(tur):
            aj = '—'
        elif a == 'depo' or (a or '').startswith('depo:'):
            aj = '✓ proje senaryosu' + (', yük altında her gece' if {'vps', 'worker'} & set(tur) and any(y in gece for y in yuk) else '')
        elif a in statik:
            aj = '✓ her gece (statik ajan)'
        elif depo == 'nabiz-analiz':
            aj = '— arayüz yok (API)'
        else:
            aj = '✗ yok'
        ing = b.get('ingilizce', {})
        kur = b.get('kurum', {})
        sk = b.get('site_karti') or {}
        v = video.get(depo, (('◷ kart ' + sk['tarih'] + ' sonrası' if sk.get('durum') == 'planli' else '— sitede kartı yok') if pj is not None else '?', ''))[0]
        s.append(f"| {depo} | {', '.join(tur)} | {', '.join(b.get('surumler', []))} | {IK.get(ing.get('durum'), '?')} | "
                 f"{KK.get(kur.get('durum'), '?')} | {yk} | {gc} | {aj} | {v} |")
        if ing.get('durum') in ('yok', 'kismi', 'planli') and ing.get('degerlendirme'):
            notlar.append(f"- **{depo}** İngilizce: {ing['degerlendirme']}")
        if kur.get('eksik') and kur.get('durum') in ('kismi', 'yok'):
            notlar.append(f"- **{depo}** kurum kiti: {kur['eksik']}")
    s += ['', '## Notlar', ''] + notlar
    print('\n'.join(s))


if __name__ == '__main__':
    main()
