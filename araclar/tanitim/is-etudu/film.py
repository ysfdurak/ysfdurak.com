import sys,subprocess,asyncio
from playwright.async_api import async_playwright
async def main():
    L=sys.argv[1]; mode=sys.argv[2]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=await b.new_page(viewport={'width':1080,'height':1920}); await g.goto(f'http://127.0.0.1:8770/{L}.html'); await g.wait_for_timeout(900)
        async def r(t): await g.evaluate(f"render({t})"); await g.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
        if mode=='snap':
            for t in sys.argv[3].split(','): await r(float(t)); await g.screenshot(path=f'p/s_{L}_{t}.png')
        else:
            for k,(a,e) in [z for z in enumerate([(4.5,7.9),(7.9,12.6),(12.6,17.4),(17.4,22),(22,26.4),(26.4,30.6)],1) if len(sys.argv)<4 or str(z[0])==sys.argv[3]]:
                n=round((e-a)*30); x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'p/{L}_{k}.t.mp4'],stdin=subprocess.PIPE)
                for i in range(n): await r(round(a+i/30,5)); x.stdin.write(await g.screenshot(type='jpeg',quality=92))
                x.stdin.close(); assert x.wait()==0; subprocess.run(['mv',f'p/{L}_{k}.t.mp4',f'p/{L}_{k}.mp4']); print(L,k,n,flush=True)
        await b.close()
asyncio.run(main())
