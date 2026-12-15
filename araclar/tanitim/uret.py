#!/usr/bin/env python3
"""Proje tanıtım videosu üreticisi (ysfdurak.com).

src/data/projects.ts'teki proje bilgisinden ve sitedeki gerçek ekran görüntülerinden
her dil için dikey (1080x1920) tanıtım videosu ve 10 sn'lik yatay döngü (1280x720) üretir,
public/video/ altına yazar ve projects.ts'e video bloğunu ekler.

  python3 araclar/tanitim/uret.py --eksik          # videosu olmayan canlı projeler
  python3 araclar/tanitim/uret.py kiyas termin-olasiligi
  python3 araclar/tanitim/uret.py --kare kiyas     # yalnız kontrol kareleri (/tmp/tanitim_*.png)
  python3 araclar/tanitim/uret.py --yalniz-en pusula   # yalnız İngilizce video ve döngü (İngilizce ekran görüntüleri gelince)
  python3 araclar/tanitim/uret.py --yalniz-tr pusula   # yalnız Türkçe video ve döngü (Türkçe ekran görüntüsü yenilenince)

Gerekenler: Node 22+, Python 3 + playwright + numpy, ffmpeg, Inter yazı tipi (fonts-inter).
"""
import asyncio, functools, http.server, json, os, re, subprocess, sys, threading, urllib.parse
from playwright.async_api import async_playwright

KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BURA = os.path.dirname(os.path.abspath(__file__))
GECICI = os.path.join(BURA, '_gecici')
VIDEO = os.path.join(KOK, 'public', 'video')
FPS = 30

PALET = {  # kategoriye göre renk
    'operasyon': ('#0d2533', '#17364a', '#1f5a6e', '#173a46', '#5fd6c0'),
    'ekip':      ('#1d1633', '#2b2150', '#4b3a8a', '#2c2350', '#b7a4ff'),
    'veri':      ('#0e1c33', '#16294a', '#1f4a7a', '#17304e', '#6fb4ff'),
    'ogrenme':   ('#2a1a10', '#3d2616', '#7a4a1f', '#4a2c16', '#ffb86b'),
}
METIN = {
    'tr': {'new': 'CANLIDA', 'what': 'NE YAPAR?', 'try': 'Ücretsiz dene', 'mcp': 'Claude ile de çalışır (MCP)', 'sec': 'saniyede'},
    'en': {'new': 'NOW LIVE', 'what': 'WHAT IT DOES', 'try': 'Try it free', 'mcp': 'Also works with Claude (MCP)', 'sec': 'seconds'},
}
SAHNE = [(0, 4.0)] + [(4.0 + 5.0 * k, 9.0 + 5.0 * k) for k in range(3)] + [(19.0, 23.2), (23.2, 27.5)]
T = SAHNE[-1][1]


def kisalt(s, n):
    """Metni n karakteri geçmeyecek şekilde, önce ; sonra , ve boşlukta keser."""
    s = s.strip().rstrip('.')
    if len(s) <= n:
        return s
    for ayrac in ['; ', ' — ', ', ']:
        i = s.rfind(ayrac, 0, n)
        if i > n * 0.45:
            return s[:i].rstrip(',;( ')
    i = s.rfind(' ', 0, n - 1)
    return s[:i].rstrip(',;( ') + '…'


def slogan(s):
    s = s.strip().rstrip('.')
    for ayrac in ['; ', ': ']:
        i = s.find(ayrac)
        if 60 < i:
            return s[:i]
    return s if len(s) <= 230 else kisalt(s, 230)


def bol(alt):
    """'Başlık: açıklama' biçimindeki ekran görüntüsü açıklamasını ikiye ayırır."""
    if ':' in alt[:40]:
        b, a = alt.split(':', 1)
        return b.strip(), a.strip()
    return kisalt(alt, 30), alt


def madde(s):
    if ':' in s[:46]:
        b, a = s.split(':', 1)
        return b.strip(), kisalt(buyuk(a.strip()), 96)
    return kisalt(s, 62), ''


def buyuk(s):
    return s[:1].upper() + s[1:] if s else s


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def sayfa(p, dil):
    m = METIN[dil]
    bg1, bg2, g1, g2, acc = PALET.get(p['category'], PALET['veri'])
    ad = p['name'][dil]
    hs = 120 if len(ad) <= 12 else 104 if len(ad) <= 18 else 88
    ns = -(-int(len(ad) * hs * 0.56) // 920)  # ad kaç satır tutar
    e = []
    a, b = SAHNE[0]
    e.append(f'<div class="e lbl" data-in="{a+.1}" data-out="{b}" style="top:560px">{esc(p["categoryLabel"][dil].upper())} · {m["new"]}</div>')
    e.append(f'<div class="e h" data-in="{a+.2}" data-out="{b}" style="top:630px;font-size:{hs}px">{esc(ad)}</div>')
    e.append(f'<div class="e sub" data-in="{a+.6}" data-out="{b}" style="top:{630+hs*1.08*ns+50:.0f}px;font-size:44px;color:var(--txt)">{esc(slogan(p["tagline"][dil]))}.</div>')
    if p['env']:
        env = p['env'][dil].split(':')[0]
        e.append(f'<div class="e" data-in="{a+1.2}" data-out="{b}" style="top:1400px"><span class="pill">{esc(env)}</span></div>')
    for k, s in enumerate(p['shots']):
        a, b = SAHNE[1 + k]
        bas, acik = bol(s['alt'][dil])
        h1 = acik.rstrip('.') if len(acik) <= 100 else kisalt(acik, 100)
        satir = -(-len(h1) // 29)
        ust = 205 + satir * 69 + 60
        rest = acik[len(h1):].lstrip(' ;,—.') if not h1.endswith('…') else ''
        e.append(f'<div class="e lbl" data-in="{a+.05}" data-out="{b}" style="top:150px">{k+1} · {esc(bas.upper())}</div>')
        e.append(f'<div class="e h" data-in="{a+.15}" data-out="{b}" style="top:205px;font-size:60px;line-height:1.14">{esc(buyuk(h1))}</div>')
        e.append(f'<div class="e card pan" data-in="{a+.45}" data-out="{b}" data-panx="{a+1.2},{b-.3}" style="top:{ust}px;left:50px;right:50px;height:{(1500 if len(rest) <= 25 else 1380) - ust}px;padding:0"><img src="/public{esc(s[dil])}"></div>')
        if len(rest) > 25:
            e.append(f'<div class="e sub" data-in="{a+1.1}" data-out="{b}" style="top:1430px">{esc(kisalt(buyuk(rest), 120))}.</div>')
    a, b = SAHNE[4]
    e.append(f'<div class="e lbl" data-in="{a+.05}" data-out="{b}" style="top:300px">{m["what"]}</div>')
    rows = ''.join(f'<div class="row"><b>✓</b><div><div class="rt">{esc(t)}</div>{f"<div class=rs>{esc(d)}</div>" if d else ""}</div></div>' for t, d in map(madde, p['solution'][dil][:4]))
    e.append(f'<div class="e stg" data-in="{a+.2}" data-out="{b}" style="top:390px">{rows}</div>')
    a, b = SAHNE[5]
    e.append(f'<div class="e" data-in="{a+.1}" style="top:600px;font-size:{hs}px;font-weight:800;line-height:1.02;letter-spacing:-.03em">{esc(ad)}</div>')
    host = p['url'].replace('https://', '').rstrip('/')
    pills = f'<span class="pill">{esc(p["hosting"][dil])}</span>' + (f'<span class="pill">{m["mcp"]}</span>' if p['mcp'] else '')
    e.append(f'<div class="e" data-in="{a+.6}" style="top:{600+hs*1.05*ns+60:.0f}px">{pills}</div>')
    e.append(f'<div class="e" data-in="{a+.9}" style="top:1150px"><div style="font-size:34px;color:var(--soft);font-weight:600;margin-bottom:18px">{m["try"]}</div><div class="url" style="font-size:{50 if len(host)<=26 else 42}px;white-space:nowrap">{esc(host)}</div></div>')
    return f'''<!DOCTYPE html><html lang="{dil}"><head><meta charset="utf-8">
<style>:root{{--bg1:{bg1};--bg2:{bg2};--glow:{g1};--glow2:{g2};--dot:rgba(255,255,255,.05);--acc:{acc};--txt:#eef3f8;--soft:#b3c0d0;--chipbg:rgba(255,255,255,.08);--chipbd:rgba(255,255,255,.3)}}</style>
<link rel="stylesheet" href="../kit.css"><style>
.row{{display:flex;gap:26px;align-items:flex-start;margin-bottom:46px}}
.row b{{flex:none;width:64px;height:64px;border-radius:20px;background:var(--acc);color:var(--bg1);font-size:38px;display:flex;align-items:center;justify-content:center}}
.pan img{{width:auto;height:100%;max-width:none}}
.rt{{font-size:46px;font-weight:800;line-height:1.15}} .rs{{font-size:34px;color:var(--soft);margin-top:8px;line-height:1.3}}
</style></head><body data-t="{T}"><div id="bg"></div><div id="tex"></div>
{chr(10).join(e)}
<div class="bar" id="bar"></div><script>
window.extra=t=>document.querySelectorAll('[data-panx]').forEach(c=>{{const[a,b]=c.dataset.panx.split(',').map(Number);const im=c.querySelector('img');const d=Math.max(0,im.offsetWidth-c.clientWidth);const x=Math.max(0,Math.min(1,(t-a)/(b-a)));const p=x*x*(3-2*x);im.style.transform=`translateX(${{-d*p}}px)`}});
</script><script src="../kit.js"></script></body></html>'''


def dongu_cfg(p, dil):
    c = []
    for k, s in enumerate(p['shots']):
        h = 1280 * s['h'] / s['w']
        c.append({'src': '/public' + s[dil], 'w': 1280, 'x0': 0, 'y0': 0, 'x1': 0, 'y1': max(0, h - 720), 's0': 1, 's1': 1.03})
    return c


def sunucu():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=KOK)
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


async def kaydet(pg, url, w, h, n, render, cikti, ses=None):
    await pg.set_viewport_size({'width': w, 'height': h})
    await pg.goto(url)
    await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
    await pg.wait_for_timeout(300)
    tmp = cikti + '.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-']
    if ses:
        cmd += ['-i', ses, '-c:a', 'aac', '-b:a', '96k', '-shortest']
    else:
        cmd += ['-an']
    cmd += ['-c:v', 'libx264', '-preset', 'slow', '-crf', '27' if ses else '29', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', tmp]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        await pg.evaluate(f'{render}({i / FPS})')
        ff.stdin.write(await pg.screenshot(type='jpeg', quality=90))
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit('ffmpeg hata verdi: ' + cikti)
    os.replace(tmp, cikti)


def poster(mp4, t, webp, olcek=None):
    vf = ['-vf', f'scale={olcek}:-1'] if olcek else []
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(t), '-i', mp4, '-frames:v', '1', *vf, '-c:v', 'libwebp', '-quality', '78', webp], check=True)


def blok_ekle(p, dosyalar):
    yol = os.path.join(KOK, 'src', 'data', 'projects.ts')
    s = open(yol, encoding='utf-8').read()
    i = s.index(f"slug: '{p['slug']}'")
    j = s.find('\n  {\n    slug:', i)
    j = len(s) if j < 0 else j
    blok = s[i:j]
    if 'video: {' in blok:
        return
    m = re.search(r"\n    ogEn: '[^']*',\n", blok) or re.search(r"\n    og: '[^']*',\n", blok)
    if not m:
        raise SystemExit('og satırı bulunamadı: ' + p['slug'])
    sec = round(T)
    def q(x):
        return x.replace('\\', '\\\\').replace("'", "\\'")
    t1 = [bol(s_['alt']['tr'])[0].lower() for s_ in p['shots']]
    t2 = [bol(s_['alt']['en'])[0].lower() for s_ in p['shots']]
    v = f"""    video: {{
      src: '/video/{dosyalar['tr']}.mp4',
      poster: '/video/{dosyalar['tr']}.webp',
      srcEn: '/video/{dosyalar['en']}.mp4',
      posterEn: '/video/{dosyalar['en']}.webp',
      w: 1080,
      h: 1920,
      caption: {{
        tr: '{q(f"{sec} saniyede {p['name']['tr']}: {p['tagline']['tr'].rstrip('.')}.")}',
        en: '{q(f"{p['name']['en']} in {sec} seconds: {p['tagline']['en'].rstrip('.')}.")}',
      }},
      loop: {{
        src: '/video/{dosyalar['ltr']}.mp4',
        poster: '/video/{dosyalar['ltr']}.webp',
        srcEn: '/video/{dosyalar['len']}.mp4',
        posterEn: '/video/{dosyalar['len']}.webp',
        w: 1280,
        h: 720,
        alt: {{
          tr: '{q(f"{p['name']['tr']} kısa döngü: {t1[0]}, {t1[1]} ve {t1[2]}")}',
          en: '{q(f"{p['name']['en']} short loop: {t2[0]}, {t2[1]} and {t2[2]}")}',
        }},
      }},
    }},
"""
    k = i + m.end()
    s = s[:k] + v + s[k:]
    open(yol, 'w', encoding='utf-8').write(s)


async def main():
    argv = sys.argv[1:]
    kare = '--kare' in argv
    diller = ['en'] if '--yalniz-en' in argv else ['tr'] if '--yalniz-tr' in argv else ['tr', 'en']
    veri = json.loads(subprocess.run(['node', os.path.join(BURA, 'veri.mjs'), *[a for a in argv if a not in ('--kare', '--yalniz-en', '--yalniz-tr')]],
                                     cwd=KOK, capture_output=True, text=True, check=True).stdout)
    if not veri:
        print('Videosu eksik proje yok.')
        return
    os.makedirs(GECICI, exist_ok=True)
    port = sunucu()
    taban = f'http://127.0.0.1:{port}/araclar/tanitim'
    exe = os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
    async with async_playwright() as pw:
        tarayici = await pw.chromium.launch(**({'executable_path': exe} if exe else {}))
        pg = await tarayici.new_page()
        for p in veri:
            print('→', p['slug'], flush=True)
            ses = os.path.join(GECICI, 'muzik.wav')
            kisa = p['slug']
            dosyalar = {'tr': f'{kisa}-tanitim-tr', 'en': f'{kisa}-promo-en', 'ltr': f'{kisa}-dongu-tr', 'len': f'{kisa}-loop-en'}
            for dil in diller:
                html = os.path.join(GECICI, f'{kisa}-{dil}.html')
                open(html, 'w', encoding='utf-8').write(sayfa(p, dil))
                url = f'{taban}/_gecici/{kisa}-{dil}.html'
                if kare:
                    await pg.set_viewport_size({'width': 1080, 'height': 1920}); await pg.goto(url)
                    await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
                    for t in [3.0, 7.5, 12.5, 17.5, 22.0, 27.0]:
                        await pg.evaluate(f'render({t})')
                        await pg.screenshot(path=f'/tmp/tanitim_{kisa}_{dil}_{t}.png')
                    continue
                seed = sum(map(ord, kisa)) % 97
                subprocess.run([sys.executable, os.path.join(BURA, 'muzik.py'), ses, str(T),
                                json.dumps([[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]]),
                                json.dumps([[a, 'pop'] for a, _ in SAHNE[1:]]), str(seed)], check=True)
                mp4 = os.path.join(VIDEO, dosyalar[dil] + '.mp4')
                await kaydet(pg, url, 1080, 1920, int(T * FPS), 'render', mp4, ses)
                poster(mp4, 6.0, mp4[:-4] + '.webp', 540)
                cfg = urllib.parse.quote(json.dumps(dongu_cfg(p, dil)))
                lmp4 = os.path.join(VIDEO, dosyalar['l' + dil] + '.mp4')
                await kaydet(pg, f'{taban}/dongu.html#{cfg}', 1280, 720, 10 * FPS, 'render', lmp4)
                poster(lmp4, 0.6, lmp4[:-4] + '.webp')
            if not kare:
                blok_ekle(p, dosyalar)
        await tarayici.close()


if __name__ == '__main__':
    asyncio.run(main())
