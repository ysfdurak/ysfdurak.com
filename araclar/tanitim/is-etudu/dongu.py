import cv2,numpy as np,subprocess,sys
L=sys.argv[1]; F=30; N=300
S=[(f'sh/{L}2_calismalar.png',(0,150),(0,270)),(f'sh/{L}2_olcum.png',(0,0),(0,110)),(f'sh/{L}2_analiz_tam.png',(0,0),(0,330)),(f'sh/{L}2_kartlar.png',(0,60),(0,150))]
I=[cv2.copyMakeBorder(cv2.imread(a),0,400,0,0,cv2.BORDER_REPLICATE) for a,_,_ in S]
D=N//len(S); X=12
def kare(k,f):
    u=min(1,max(0,f/(D+X))); u=u*u*(3-2*u); y=S[k][1][1]+(S[k][2][1]-S[k][1][1])*u
    m=np.float32([[1,0,0],[0,1,-2*y]]); b=cv2.warpAffine(I[k],m,(2560,1440),flags=cv2.INTER_LINEAR); return cv2.resize(b,(1280,720),interpolation=cv2.INTER_AREA)
o=f'p/d_{L}.mp4'
x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','30','-i','-','-c:v','libx264','-crf','23','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=subprocess.PIPE)
for i in range(N):
    k,f=divmod(i,D); a=kare(k,f+X)
    if f<X: a=cv2.addWeighted(kare((k-1)%len(S),D+f),1-(f+1)/(X+1),a,(f+1)/(X+1),0)
    x.stdin.write(a.tobytes())
x.stdin.close(); assert x.wait()==0
