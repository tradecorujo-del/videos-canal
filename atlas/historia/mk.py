import sys,json,re,shlex,os
v=sys.argv[1]; out={}; cur=None
for l in open(v+'/shots.txt'):
    l=l.strip()
    if not l or l.startswith('//'): continue
    if l[0]=='#': cur=v+l[1:3]; out[cur]=[]; continue
    p=shlex.split(l); al=p[0].split('|'); ok=[x for x in al if os.path.exists(f'{v}/img/{x}.jpg')] or al; s={'i':ok[0]}; alt=ok[0]!=al[0]; pts=[]
    p=[q for q in p if not (alt and q[:2]=='t=') and not (not alt and q[:3]=='t2=')]; p=['t='+q[3:] if q[:3]=='t2=' else q for q in p]
    for q in p[1:]:
        if q=='fit': s['fit']=1
        elif q=='col': s['color']=1
        elif q[:2]=='w=': s['w']=float(q[2:])
        elif q[:2]=='c=': a=q[2:].split('/'); s['cap']=[a[0],a[1] if len(a)>1 else '']
        elif q[:2]=='t=': s['tag']=q[2:]
        elif q[:3]=='fy=': s['fy']=float(q[3:])
        else: pts.append([float(x) for x in q.split(',')])
    if len(pts)==1: s['f']=pts[0][:2]; s['z']=pts[0][2] if len(pts[0])>2 else 1.0
    if len(pts)==2: s['a'],s['b']=[(x+[1.0])[:3] for x in pts]
    out[cur].append(s)
sc=json.load(open(v+'/sc.json')); import os,subprocess
miss=[s['id'] for s in sc if not out.get(s['id'])]; ims={s['i'] for L in out.values() for s in L}
print('escenas sin planos',miss,'| planos',sum(map(len,out.values())),'| imágenes',len(ims),'| faltan',[i for i in ims if not os.path.exists(f'{v}/img/{i}.jpg')])
json.dump(out,open(v+'/shots.json','w'))
