import numpy as np, wave, sys, json
out,T,chords,clicks,seed=sys.argv[1],float(sys.argv[2]),json.loads(sys.argv[3]),json.loads(sys.argv[4]),int(sys.argv[5])
sr=44100; N=int(sr*T); o=np.zeros(N); note=lambda m:440*2**((m-69)/12); bar=2.4
for bi in range(int(T/bar)+1):
    ch=chords[bi%len(chords)]; s=int(bi*bar*sr)
    if s>=N: break
    e=min(N,int((bi+1)*bar*sr)+int(.3*sr)); tt=np.arange(e-s)/sr
    env=np.minimum(1,tt/0.4)*np.exp(-tt*0.3)*np.clip((bar+0.3-tt)/0.3,0,1)
    for m in ch: f=note(m-12); o[s:e]+=0.055*env*(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*2*f*tt))
    seq=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+24,ch[2]+12,ch[1]+12,ch[0]+12,ch[2]+12]
    for j,m in enumerate(seq):
        s2=s+int(j*bar/8*sr); L=int(.3*sr)
        if s2+L>N: continue
        t2=np.arange(L)/sr; f=note(m); o[s2:s2+L]+=0.04*np.exp(-t2*10)*(np.sin(2*np.pi*f*t2)+0.3*np.sin(2*np.pi*3*f*t2)*np.exp(-t2*25))
    for j in range(4):
        s3=s+int(j*bar/4*sr); L=int(.22*sr)
        if s3+L>N or bi==0: continue
        t3=np.arange(L)/sr; o[s3:s3+L]+=0.16*np.sin(2*np.pi*(52+85*np.exp(-t3*30))*t3)*np.exp(-t3*15)
rng=np.random.default_rng(seed)
for k,kind in clicks:
    s=int(k*sr)
    if kind=='key': L=int(.035*sr); t4=np.arange(L)/sr; o[s:s+L]+=0.12*rng.standard_normal(L)*np.exp(-t4*140)
    else: L=int(.15*sr); t4=np.arange(L)/sr; o[s:s+L]+=0.12*np.sin(2*np.pi*1320*t4)*np.exp(-t4*25)
fade=np.ones(N); fi=int(.4*sr); fo=int(1.8*sr); fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
o*=fade; o/=np.abs(o).max()/0.7
st=np.stack([o,np.roll(o,int(.012*sr))*0.9+o*0.1],1)
w=wave.open(out,'wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
