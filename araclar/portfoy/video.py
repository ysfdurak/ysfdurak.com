#!/usr/bin/env python3
"""Tanıtım videosu güncel mi? Video dosyasının son değişikliğinden bu yana projede kaç değişiklik oldu?

Kullanım: GITHUB_TOKEN=... python3 araclar/portfoy/video.py projeler.json
projeler.json: araclar/portfoy/projeler.mjs çıktısı. Ölçüt: video 45 günden eski VE sonrasında projede en az 10
commit; ya da yaşına bakmadan 40 commit. Bunlar "yeniden çek" önerisidir (video-making becerisi), karar aylık turda.
"""
import datetime
import json
import os
import sys
import urllib.request

SAHIP = 'ysfdurak'
GUN, AZ, COK = 45, 10, 40


def api(yol):
    istek = urllib.request.Request(f'https://api.github.com/{yol}', headers={
        'Accept': 'application/vnd.github+json', **({'Authorization': f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get('GITHUB_TOKEN') else {})})
    with urllib.request.urlopen(istek, timeout=30) as y:
        return json.load(y)


def son_degisim(depo, yol):
    c = api(f'repos/{SAHIP}/{depo}/commits?path={urllib.request.quote(yol)}&per_page=1')
    return c[0]['commit']['committer']['date'] if c else None


def sonra_commit(depo, tarih):
    n, sayfa = 0, 1
    while True:
        c = api(f'repos/{SAHIP}/{depo}/commits?since={tarih}&per_page=100&page={sayfa}')
        n += len(c)
        if len(c) < 100 or sayfa >= 5:
            return n
        sayfa += 1


def main():
    P = json.load(open(sys.argv[1], encoding='utf-8'))
    bugun = datetime.datetime.now(datetime.timezone.utc)
    print('## Tanıtım videoları\n')
    eski = 0
    for p in P:
        if not p.get('video'):
            print(f"- **{p['name']}**: video yok")
            eski += 1
            continue
        t = son_degisim('ysfdurak.com', 'public' + p['video']['src'])
        if not t:
            print(f"- **{p['name']}**: video dosyasının geçmişi okunamadı")
            continue
        gun = (bugun - datetime.datetime.fromisoformat(t.replace('Z', '+00:00'))).days
        try:
            n = sum(sonra_commit(r, t) for r in p['repos'])
        except OSError as e:
            print(f"- **{p['name']}**: depo geçmişi okunamadı ({e}): denetlenemedi")
            continue
        en = '' if p['video'].get('srcEn') or not p['en'] else ' · İngilizce sürüm var ama İngilizce video yok'
        if (gun >= GUN and n >= AZ) or n >= COK or en:
            eski += 1
            print(f"- **{p['name']}**: video {gun} gün önce, sonrasında {n} commit{en} → yeniden çekilsin mi?")
    print(f'\nYenilenmesi önerilen: {eski}')


if __name__ == '__main__':
    main()
