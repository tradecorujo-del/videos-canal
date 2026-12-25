import sys,eng,subprocess
from PIL import Image
v=sys.argv[1]; T,_,_,_,tot=eng.plan(v); R=sys.argv[2:] ; a,b=int(R[0]),int(R[1])
ts=[round((x['t0']+x['t1'])/2,1) for x in T][a:b]; import cv2
S=Image.new('RGB',(6*320,-(-len(ts)//6)*180))
T,voz,caps,chs,total=eng.plan(v); c=[(x,d,eng.chapter(*z)) for x,d,z in chs]; k=0
for i,t in enumerate(ts):
    k=max(j for j,x in enumerate(T) if x['t0']<=t); f=eng.fin(eng.frame(T,k,t,v),0)
    for x,d,o in caps+c:
        if x<=t<=x+d: o.on(f,1)
    S.paste(Image.fromarray(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA)[...,::-1].copy()),(i%6*320,i//6*180))
S.save('t.jpg',quality=86)
