# Motor documental: fotos de archivo con movimiento, tarjetas de capítulo, rótulos, grano y mezcla de audio
import json,sys,os,subprocess,math,random,glob
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1920,1080,30
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def font(sz,b='serif'):
    for p in ({'serif':['/home/claude/v/fonts/Playfair.ttf',SERIF],'sans':['/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'],'reg':['/usr/share/fonts/opentype/inter/Inter-Medium.otf']}[b]):
        if os.path.exists(p):
            f=ImageFont.truetype(p,sz)
            try: f.set_variation_by_axes([800])
            except Exception: pass
            return f
ease=lambda u:u*u*(3-2*u)
_c={}
CR=json.load(open('/home/claude/v/crop.json')) if os.path.exists('/home/claude/v/crop.json') else {}
def crop(im,p):
    k=os.path.basename(p)[:-4]; v=p.split('/')[-3]; h,w=im.shape[:2]
    b=CR.get(v+'/'+k) or ([.06,.06,.06,.06] if (k[0]=='p' and k[1:].isdigit()) or k.startswith('habs') else None)
    if b: im=im[int(b[1]*h):int(h-b[3]*h),int(b[0]*w):int(w-b[2]*w)].copy()
    return im
_f={}
def fitted(p,mono):
    # foto entera sobre su propio fondo desenfocado, con marco fino
    k=(p,mono)
    if k in _f: return _f[k]
    im=load(p,mono); h,w=im.shape[:2]; CW,CH_=2560,1440; s=min(CW*.80/w,CH_*.88/h,3.3)
    bg=view(im,.5,.4,1.05); bg=cv2.GaussianBlur(cv2.resize(bg,(320,180)),(0,0),7); bg=cv2.convertScaleAbs(cv2.resize(bg,(CW,CH_),interpolation=cv2.INTER_CUBIC),alpha=.36)
    r=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); hh,ww=r.shape[:2]; y,x=(CH_-hh)//2,(CW-ww)//2
    m=np.zeros((180,320),np.uint8); cv2.rectangle(m,(x//8-1,y//8),((x+ww)//8+1,(y+hh)//8+2),150,-1); m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(CW,CH_)); bg=cv2.multiply(bg,cv2.merge([255-m]*3),scale=1/255)
    cv2.rectangle(bg,(x-7,y-7),(x+ww+6,y+hh+6),(214,228,236),-1); bg[y:y+hh,x:x+ww]=r
    if len(_f)>4: _f.pop(next(iter(_f)))
    _f[k]=bg; return bg
def load(p,mono):
    k=(p,mono)
    if k in _c: return _c[k]
    im=crop(cv2.imread(p,cv2.IMREAD_COLOR),p)
    m=max(im.shape[:2])
    if m>3600: im=cv2.resize(im,None,fx=3600/m,fy=3600/m,interpolation=cv2.INTER_AREA)
    if mono:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
        lo,hi=np.percentile(g,(1,99)); g=np.clip((g.astype(np.float32)-lo)*255/max(1,hi-lo),0,255).astype(np.uint8)
        im=np.dstack([cv2.LUT(g,np.clip(np.arange(256)*a+b,0,255).astype(np.uint8)) for a,b in((.90,6),(.955,5),(1.0,4))])
    if not mono and np.mean(im)<95: im=cv2.LUT(im,(255*(np.arange(256)/255)**.8).astype(np.uint8))
    if len(_c)>6: _c.pop(next(iter(_c)))
    _c[k]=im; return im
def view(im,fx,fy,z):
    # ventana 16:9 centrada en (fx,fy); z=1 => la mayor ventana que cabe
    h,w=im.shape[:2]; cw=min(w,h*W/H)/z; ch=cw*H/W
    x=min(max(fx*w-cw/2,0),w-cw); y=min(max(fy*h-ch/2,0),h-ch)
    s=W/cw
    return cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.ogrid[:H,:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
VIG=cv2.merge([(255*np.clip(1-.42*np.maximum(r-.45,0)**1.5,.45,1)).astype(np.uint8)]*3)
rs=np.random.RandomState(3); GR=[cv2.resize(rs.randint(0,15,(H//2,W//2),np.uint8),(W,H),interpolation=cv2.INTER_LINEAR) for _ in range(8)]; GR=[cv2.merge([g]*3) for g in GR]
def fin(f,i): return cv2.subtract(cv2.add(cv2.multiply(f,VIG,scale=1/255),GR[i%8]),(7,7,7,0))
def rgba(draw):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); draw(im); a=np.array(im); return a[...,2::-1].copy(),a[...,3]
class Ov:
    def __init__(s,draw):
        c,a=rgba(draw); ys,xs=np.nonzero(a); s.y0,s.y1,s.x0,s.x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        s.c=c[s.y0:s.y1,s.x0:s.x1].astype(np.float32); s.a=a[s.y0:s.y1,s.x0:s.x1,None].astype(np.float32)/255
    def on(s,f,al):
        if al<=0: return
        R=f[s.y0:s.y1,s.x0:s.x1]; a=s.a*al; R[:]=(R*(1-a)+s.c*a).astype(np.uint8)
def shadow(im,fn,blur=10):
    l=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(l),(0,0,0,235)); l=l.filter(ImageFilter.GaussianBlur(blur)); im.alpha_composite(l); im.alpha_composite(l)
def cap(big,small=''):
    def d(im):
        fb,fs=font(104),font(38,'sans')
        def t(dr,c): dr.text((110,H-300),big,font=fb,fill=c); dr.text((114,H-165),small.upper(),font=fs,fill=c)
        g=np.zeros((H,W,4),np.uint8); g[...,3]=(170*np.clip(1-np.sqrt(((xx-420)/900.)**2+((yy-H+190)/330.)**2),0,1)**.8).astype(np.uint8); im.alpha_composite(Image.fromarray(g))
        shadow(im,t,14); dr=ImageDraw.Draw(im); dr.text((110,H-300),big,font=fb,fill=(255,246,226,255)); dr.text((114,H-165),small.upper(),font=fs,fill=(235,190,90,255))
    return Ov(d)
def tag(s):
    def d(im):
        f=font(28,'reg')
        w=ImageDraw.Draw(im).textlength(s,font=f); ImageDraw.Draw(im).rectangle((92,H-100,110+w+18,H-48),fill=(12,10,8,185)); ImageDraw.Draw(im).rectangle((92,H-100,97,H-48),fill=(235,190,90,255)); ImageDraw.Draw(im).text((110,H-92),s,font=f,fill=(236,232,222,235))
    return Ov(d)
def chapter(a,b):
    def d(im):
        f1,f2=font(150 if len(a)<12 else 112),font(46,'sans'); dr=ImageDraw.Draw(im)
        w1=dr.textlength(a,font=f1); w2=dr.textlength(b.upper(),font=f2)
        def t(q,c): q.text(((W-w1)/2,H/2-150),a,font=f1,fill=c); q.text(((W-w2)/2,H/2+58),b.upper(),font=f2,fill=c)
        shadow(im,t,16); dr.text(((W-w1)/2,H/2-150),a,font=f1,fill=(255,246,226,255)); dr.text(((W-w2)/2,H/2+58),b.upper(),font=f2,fill=(235,190,90,255)); dr.rectangle((W/2-70,H/2+34,W/2+70,H/2+37),fill=(235,190,90,255))
    return Ov(d)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
LEAD,TAIL,CH,XF=.15,.42,2.6,.5
def plan(v):
    """escenas -> lista de tomas con tiempos absolutos; devuelve también los puntos de la voz"""
    sc=json.load(open(f'{v}/sc.json')); sh=json.load(open(f'{v}/shots.json')); t=0; T=[];voz=[];caps=[];chs=[]
    for s in sc:
        L=sh[s['id']]; d=dur(f"tts/{s['id']}.mp3")
        if s['chapter']:
            c=L[0]; T.append(dict(c,t0=t,t1=t+CH+.0,dark=1)); chs.append((t,CH,s['chapter'])); t+=CH
        voz.append((s['id'],t+LEAD)); D=LEAD+d+TAIL; ws=[x.get('w',1) for x in L]; tt=t
        for x,w in zip(L,ws):
            e=tt+D*w/sum(ws); T.append(dict(x,t0=tt,t1=e))
            if x.get('cap'): caps.append((tt+.35,min(e-tt-.4,4.6),cap(*x['cap'])))
            if x.get('tag'): caps.append((tt+.2,min(e-tt-.3,5),tag(x['tag'])))
            tt=e
        t+=D
    t+=2.2; T[-1]['t1']=t
    return T,voz,caps,chs,t
def frame(T,k,t,v):
    s=T[k]; m=s.get('m')
    a,b=s.get('a'),s.get('b')
    if a is None:
        z=s.get('z',1.0); fx,fy=s.get('f',(.5,.45)); mv=k%3
        a,b=((fx,fy,z),(fx,fy,z*1.13)) if mv==0 else ((fx,fy,z*1.14),(fx,fy,z*1.01)) if mv==1 else ((fx-.05,fy,z*1.10),(fx+.05,fy,z*1.10))
    u=min(1,max(0,(t-s['t0']+XF/2)/(s['t1']-s['t0']+XF)))
    p=[a[i]+(b[i]-a[i])*(u if abs(a[2]-b[2])<.5 else ease(u)) for i in range(3)]
    pth=f"/home/claude/v/{v}/img/{s['i']}.jpg"
    if s.get('fit') and not s.get('dark'):
        z0,z1=(1.0,1.09) if k%2 else (1.09,1.0); f=view(fitted(pth,not s.get('color')),.5,s.get('fy',.5),z0+(z1-z0)*u)
    else: f=view(load(pth,not s.get('color')),*p)
    if s.get('dark'): f=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(480,270)),(0,0),3),(W,H)),alpha=.34)
    return f
def render(v,n0,n1,out,T,caps,chs,total):
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    k=0
    ch=[(a,d,chapter(*c)) for a,d,c in chs if a*FPS<n1+90 and (a+d)*FPS>n0-90]
    for n in range(n0,n1):
        t=n/FPS
        while k+1<len(T) and t>=T[k+1]['t0']: k+=1
        f=frame(T,k,t,v)
        if k+1<len(T) and t>T[k+1]['t0']-XF/2: f=cv2.addWeighted(f,1-(x:=(t-T[k+1]['t0']+XF/2)/XF),frame(T,k+1,t,v),x,0)
        elif k and t<T[k]['t0']+XF/2: f=cv2.addWeighted(f,(x:=(t-T[k]['t0']+XF/2)/XF),frame(T,k-1,t,v),1-x,0)
        f=fin(f,n)
        for a,d,o in caps+ch:
            if a<=t<=a+d: o.on(f,min(1,(t-a)/.45,(a+d-t)/.4))
        if t<.6: f=cv2.convertScaleAbs(f,alpha=t/.6)
        if t>total-1.6: f=cv2.convertScaleAbs(f,alpha=max(0,(total-t)/1.6))
        ff.stdin.write(f.tobytes())
    ff.stdin.close(); assert ff.wait()==0; os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    v=sys.argv[1]; T,voz,caps,chs,total=plan(v); N=int(total*FPS)
    if sys.argv[2]=='still':
        for t in map(float,sys.argv[3:]):
            render(v,int(t*FPS),int(t*FPS)+1,f'{v}/st.mp4',T,caps,chs,total); subprocess.run(['ffmpeg','-y','-v','error','-i',f'{v}/st.mp4','-frames:v','1',f'{v}/still_{t:.0f}.jpg'])
    else:
        part,of=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(f'{v}/parts',exist_ok=True); step=FPS*20
        for j,n0 in enumerate(range(0,N,step)):
            o=f'{v}/parts/{j:03d}.mp4'
            if j%of==part and not os.path.exists(o): render(v,n0,min(N,n0+step),o,T,caps,chs,total)
        print('fin',v,part)
