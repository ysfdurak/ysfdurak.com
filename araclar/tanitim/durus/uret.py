"""Duruş tanıtımı (1920×1080, müzikli) ve sessiz kısa döngü (1280×720, 10 sn), TR ve EN.
python3 uret.py <cek.py çıktısı> [--kare sn,sn,…]   Sonuç: public/video/durus-*.mp4 ve kapakları."""
import functools, http.server, json, shutil, subprocess, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
E = Path(sys.argv[1]).resolve(); B = Path(__file__).resolve().parent; VID = B.parents[2] / 'public/video'; C = E.parent / 'film'; C.mkdir(exist_ok=True)
ff = lambda *a: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *map(str, a)], check=True)
(C / 'k').mkdir(exist_ok=True)
if not any((C / 'k').iterdir()): ff('-i', B / 'kaynak.mp4', '-r', '30', '-q:v', '3', C / 'k/%04d.jpg')
N = len(list((C / 'k').iterdir())); shutil.copy(B / 'sahne.html', C); (C / 'e').unlink(missing_ok=True) if (C / 'e').is_symlink() else None; (C / 'e').symlink_to(E)
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(S, directory=str(C))); threading.Thread(target=srv.serve_forever, daemon=True).start()
AD = {'tr': ('durus-tanitim-tr', 'durus-dongu-tr'), 'en': ('durus-promo-en', 'durus-loop-en')}
with sync_playwright() as p:
    b = p.chromium.launch()
    for dil in ('tr', 'en'):
        g = b.new_page(viewport={'width': 1920, 'height': 1080}); g.goto(f'http://127.0.0.1:{srv.server_port}/sahne.html')
        T = g.evaluate('([a,b,c])=>kur(a,b,c)', [dil, json.loads((E / dil / 'veri.json').read_text()), N]); g.wait_for_timeout(1200); Z = g.evaluate('SAHNE')
        def ciz(t): g.evaluate('async t=>{render(t);await Promise.all([...document.images].filter(i=>i.id==="f"||!i.complete).map(i=>i.decode().catch(()=>0)))}', t)
        if '--kare' in sys.argv:
            for t in sys.argv[sys.argv.index('--kare') + 1].split(','): ciz(float(t)); g.screenshot(path=str(C / f's_{dil}_{float(t):05.1f}.png'))
            print(dil, T, Z); continue
        ad, dongu = AD[dil]; ham = C / f'{dil}.gecici.mp4'
        x = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '26', '-preset', 'slow', '-pix_fmt', 'yuv420p', str(ham)], stdin=subprocess.PIPE)
        for i in range(round(T * 30)): ciz(i / 30); x.stdin.write(g.screenshot(type='jpeg', quality=92))
        x.stdin.close(); assert x.wait() == 0
        subprocess.run([sys.executable, str(B.parent / 'muzik.py'), str(C / 'm.wav'), str(T), json.dumps([[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]), '[]', '11'], check=True)
        ff('-i', ham, '-i', C / 'm.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=0.45', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', VID / f'{ad}.mp4')
        ff('-ss', Z[5][0] + 2.2, '-i', ham, '-frames:v', '1', '-q:v', '80', VID / f'{ad}.webp')
        # Döngü: tarama, açılar, sonuç, senaryo sahnelerinden toplam 10 sn
        d = [(Z[3][0] + .45, 3.0), (Z[4][0] + .45, 2.8), (Z[5][0] + .45, 2.2), (Z[6][0] + .45, 2.0)]
        fl = ';'.join(f'[0:v]trim={a:.3f}:{a + s:.3f},setpts=PTS-STARTPTS[v{i}]' for i, (a, s) in enumerate(d)) + ';' + ''.join(f'[v{i}]' for i in range(len(d))) + f'concat=n={len(d)},scale=1280:720:flags=lanczos[v]'
        ff('-i', ham, '-filter_complex', fl, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', VID / f'{dongu}.mp4')
        ff('-ss', '7', '-i', VID / f'{dongu}.mp4', '-frames:v', '1', '-q:v', '80', VID / f'{dongu}.webp'); print(ad, T, 'sn'); g.close()
    b.close()
