#!/usr/bin/env python3
"""Aylık portföy turu (Aralık 2026): bütün otomatik taramaların sonucunu tek karar listesine toplar.

Haftalık ve günlük işler (güvenlik + kapsam, statik ajan, istemci performansı, gece yük testi, iş izleme, durum)
kendi issue'larını açar. Tur bunları okur ve kullanıcıya "evet/hayır" sorulacak kararlara çevirir:
  1. Açık otomatik issue'lar (etiketlere göre): her biri "düzeltelim mi?" kararı.
  2. Önümüzdeki 30 günde süresi dolacak istisna ve muafiyetler: "uzatalım mı, kaldıralım mı?" kararı.
  3. Kapsam denetimi (kapsam.py) sonucu: envantere girmemiş depo ya da eksik tarama.
Her ayın 1'inde çalışan zamanlanmış görev (Claude) bu issue'yu okur ve kararları soru olarak sorar.

Kullanım: python3 tur.py [--issues issues.json] [--kapsam kapsam.md]
"""
import datetime
import json
import os
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ETIKETLER = {'guvenlik': 'Güvenlik/kapsam taraması', 'durdu': 'Duran zamanlanmış iş', 'yuk': 'Yük testi',
             'istemci': 'İstemci performansı', 'ajan': 'Kullanıcı gibi gezen ajan', 'durum': 'Durum belgesi',
             'derleme': 'Cloudflare derlemesi'}


def secenek(ad):
    for i, a in enumerate(sys.argv):
        if a == f'--{ad}' and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def yaklasan(bugun, gun=30):
    sinir = (datetime.date.fromisoformat(bugun) + datetime.timedelta(days=gun)).isoformat()
    out = []
    ist = json.load(open(os.path.join(KOK, 'araclar/guvenlik/istisnalar.json'), encoding='utf-8'))
    for depo, liste in ist.items():
        for i in liste:
            if i.get('bitis') and i['bitis'] <= sinir:
                out.append((i['bitis'], depo, f"güvenlik istisnası `{i['kural']}`", i.get('neden', '')))
    env = json.load(open(os.path.join(KOK, 'araclar/portfoy/envanter.json'), encoding='utf-8'))['depolar']
    for depo, b in env.items():
        for t, m in (b.get('muaf') or {}).items():
            if m.get('bitis') and m['bitis'] <= sinir:
                out.append((m['bitis'], depo, f'kapsam muafiyeti `{t}`', m.get('gerekce', '')))
    return sorted(out)


def rapor(issues, kapsam_md, bugun):
    s = [f'# Portföy turu · {bugun[:7]}', '',
         'Her madde bir karar: Claude her ayın 1'inde bunları evet/hayır sorusu olarak sorar.', '']
    n = 0
    s += ['## 1. Açık otomatik bulgular', '']
    gruplu = {}
    for i in issues:
        for e in i.get('labels', []):
            ad = e['name'] if isinstance(e, dict) else e
            if ad in ETIKETLER:
                gruplu.setdefault(ad, []).append(i)
    if not gruplu:
        s.append('- Açık otomatik bulgu yok.')
    for ad, liste in gruplu.items():
        for i in liste:
            n += 1
            s.append(f"- [ ] **K{n}** {ETIKETLER[ad]}: [{i['title']}]({i.get('html_url') or i.get('url', '')}) (açılış {i.get('created_at', '')[:10]}) · düzeltelim mi?")
    s += ['', '## 2. Süresi dolacak istisna ve muafiyetler (30 gün)', '']
    y = yaklasan(bugun)
    if not y:
        s.append('- Yok.')
    for bitis, depo, ne, neden in y:
        n += 1
        durum = 'DOLDU' if bitis < bugun else f'{bitis} bitiyor'
        s.append(f'- [ ] **K{n}** {depo}: {ne} ({durum}) · gerekçe: {neden[:140]} · uzatalım mı (hayır = kuralı uygula)?')
    s += ['', '## 3. Kapsam denetimi', '', (kapsam_md or '_kapsam.py çıktısı verilmedi_').strip(), '']
    s.append(f'Toplam karar: {n}')
    return '\n'.join(s), n


def main():
    bugun = datetime.date.today().isoformat()
    issues = json.load(open(secenek('issues'), encoding='utf-8')) if secenek('issues') else []
    kapsam_md = open(secenek('kapsam'), encoding='utf-8').read() if secenek('kapsam') else ''
    metin, _ = rapor(issues, kapsam_md, bugun)
    print(metin)


if __name__ == '__main__':
    main()
