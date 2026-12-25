# música original (piano, cuerdas graves, golpes de capítulo) + voz, y montaje final
import sys,json,subprocess,numpy as np,glob,os
from scipy.signal import fftconvolve,butter,sosfilt
import eng
v=sys.argv[1]; SR=44100
T,voz,caps,chs,total=eng.plan(v); N=int(total*SR)
KEY={'esp':(50,'dark'),'clark':(52,'sad'),'widener':(48,'grand'),'palace':(53,'grand'),'citi':(49,'dark')}[v]
root,mood=KEY; rng=np.random.RandomState(sum(map(ord,v)))
f=lambda m:440*2**((m-69)/12)
PRG={'dark':[(0,3,7),(-4,0,3),(-2,2,5),(0,3,7),(5,8,12),(-4,0,3),(-5,-1,2),(0,3,7)],
'sad':[(0,3,7),(-4,0,3),(3,7,10),(-2,2,5),(0,3,7),(5,8,12),(-4,0,3),(-5,-2,2)],
'grand':[(0,3,7),(3,7,10),(-4,0,3),(-2,2,5),(0,3,7),(-4,0,3),(5,8,12),(-5,-1,2)]}[mood]
BAR=7.2; L=np.zeros(N+SR*8); R=np.zeros(N+SR*8)
def add(sig,t,gl,gr):
    i=int(t*SR); 
    if i<0 or i>=N: return
    n=min(len(sig),len(L)-i); L[i:i+n]+=sig[:n]*gl; R[i:i+n]+=sig[:n]*gr
tb=np.arange(int((BAR+3.2)*SR))/SR; env=np.clip(tb/2.6,0,1)*np.clip((BAR+3.2-tb)/3.0,0,1); env=env*env*(3-2*env)
def pad(m,seed):
    o=0; r=np.random.RandomState(seed)
    for det in(-.05,.0,.06):
        w=2*np.pi*f(m+det)*tb+r.rand()*6
        o=o+np.sin(w)+.33*np.sin(2*w)+.14*np.sin(3*w)+.05*np.sin(4*w)
    return o*env*(1+.12*np.sin(2*np.pi*.23*tb+seed))
def piano(m,vel):
    n=int(4.5*SR); t=np.arange(n)/SR; fr=f(m); o=0
    for h in range(1,8):
        fh=fr*h*np.sqrt(1+.0004*h*h)
        if fh<9000: o=o+np.sin(2*np.pi*fh*t)*np.exp(-t*(.75+.55*h+fr/900))/h**(1.55-.35*vel)
    return o*vel*np.clip(t/.004,0,1)
cache={}
nb=int(total/BAR)+1; mel=[0,2,1,2,0,1,2,1]
hush=[t for t,_,_ in chs]
for b in range(nb):
    t0=b*BAR; ch=PRG[b%8]; sec=sum(1 for h in hush if h<=t0); inten=.75+.09*(sec%4)
    for j,c in enumerate(ch):
        m=root+c; k=('p',m,j)
        if k not in cache: cache[k]=pad(m,j*7+m)
        add(cache[k],t0,.050*inten*(1.15-.3*j),.050*inten*(.65+.3*j))
    k=('b',root+ch[0]-12)
    if k not in cache: cache[k]=pad(root+ch[0]-12,3)
    add(cache[k],t0,.055,.055)
    if b%8>=(2 if sec%2 else 0):
        for q in range(4 if sec%3 else 6):
            if rng.rand()<.16: continue
            st=BAR/(4 if sec%3 else 6); c=ch[mel[(q+b)%8]%3]+12+(12 if (q==2 and rng.rand()<.35) else 0)
            pan=.5+.25*np.sin(q+b); add(piano(root+c,.55+.25*rng.rand()),t0+q*st+rng.rand()*.03,.085*(1.2-pan),.085*(.4+pan))
# reverberación
n=int(3.2*SR); tt=np.arange(n)/SR
for ch_,s in ((0,1),(1,2)):
    ir=np.random.RandomState(s).randn(n)*np.exp(-tt*2.1); ir=sosfilt(butter(2,3200,'low',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
    x=L if ch_==0 else R; w=fftconvolve(x,ir)[:len(x)]
    if ch_==0: L=x*.8+w*.42
    else: R=x*.8+w*.42
# golpes y soplidos en los capítulos
def boom():
    t=np.arange(int(3.4*SR))/SR; return np.sin(2*np.pi*(38*t+16*(1-np.exp(-t*9))))*np.exp(-t*1.7)+.18*np.random.RandomState(5).randn(len(t))*np.exp(-t*26)
def whoosh():
    t=np.arange(int(1.3*SR))/SR; x=np.random.RandomState(8).randn(len(t)); x=sosfilt(butter(2,[250,2600],'band',fs=SR,output='sos'),x); return x*(t/1.3)**2.6*np.clip((1.3-t)/.05,0,1)
B,WH=boom(),whoosh()
ML,MR=L,R; L=np.zeros_like(ML); R=np.zeros_like(MR)
for t,_,_ in chs: add(WH,t-1.15,.20,.16); add(B,t+.12,.34,.34)
add(B,.15,.26,.26)
FX,FY=L,R; L,R=ML,MR
for t,_,_ in caps:  # clic grave muy suave con cada dato
    pass
V=np.zeros(N+SR*8)
for i,t in voz:
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'tts/{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
    k=int(t*SR); V[k:k+len(a)]+=a
V=sosfilt(butter(2,75,'high',fs=SR,output='sos'),V); V/=np.abs(V).max()/.86
# ducking suave
e=np.abs(V); w=int(.25*SR); e=np.convolve(np.add.reduceat(e,np.arange(0,len(e),441))/441,np.ones(35)/35,'same'); g=1-.42*np.clip(e/.035,0,1); g=np.interp(np.arange(len(V)),np.arange(len(g))*441,g)
fade=np.clip(np.arange(len(V))/SR/1.2,0,1)*np.clip((total-np.arange(len(V))/SR)/3,0,1)
m=np.sqrt((L[:N]**2).mean())/.0545*.44; mus=.44*10**((-36.5+25.3)/20)*1.0
out=np.stack([V+L/m*mus*g*fade+FX,V+R/m*mus*g*fade+FY],1)[:N]; out=np.tanh(out*.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f'{v}/mix.wav'],input=out.astype(np.float32).tobytes(),check=True)
rv=20*np.log10(np.sqrt((V[V!=0]**2).mean())); rm=20*np.log10(np.sqrt(((L/m*mus*g*fade)[:N]**2).mean())); print('voz dB',round(rv,1),'música dB',round(rm,1),'dur',round(total,1))
if len(sys.argv)>2:
    ps=sorted(glob.glob(f'{v}/parts/[0-9][0-9][0-9].mp4')); open(f'{v}/c.txt','w').write(''.join(f"file 'parts/{os.path.basename(p)}'\n" for p in ps))
    br=int(97e6*8/total/1000)-170; br=min(br,2600)
    subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i {v}/c.txt -i {v}/mix.wav -map 0:v -map 1:a -c:v libx264 -preset faster -crf 23 -maxrate {br}k -bufsize {br*2}k -pix_fmt yuv420p -af loudnorm=I=-14.5:TP=-2.5:LRA=11 -ar 48000 -c:a aac -b:a 160k -movflags +faststart {v}/final.mp4",shell=True,check=True)
    print(os.path.getsize(f'{v}/final.mp4')/1e6,'MB',br)
