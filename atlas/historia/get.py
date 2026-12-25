import json,sys,os,io,subprocess,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
B="https://tile.loc.gov/storage-services/"
UA={"User-Agent":"AtlasDocsResearch/1.0 (educational video research)"}
def fetch(u,t=150):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
def one(a):
    k,p,out=a
    if os.path.exists(out): return k,'ok'
    p=p.replace('_150px.jpg','').replace('.jpg','')
    base=p[:-1] if p.endswith('r') else p
    for u in (B+"master/pnp/"+base+"u.tif",B+"service/pnp/"+base+"v.jpg",B+"service/pnp/"+base+"r.jpg",B+"service/pnp/"+base+"_150px.jpg"):
        for i in range(2):
            try:
                im=Image.open(io.BytesIO(fetch(u)))
                if im.mode in('I;16','I;16B','I'): 
                    import numpy as np; im=Image.fromarray((np.asarray(im).astype('float')/257).clip(0,255).astype('uint8'))
                im=im.convert('RGB'); im.thumbnail((3400,3400),Image.LANCZOS); im.save(out,quality=92); return k,im.size
            except Exception as e:
                err=str(e)
                if '404' in err: break
    return k,'FAIL '+err
if __name__=='__main__':
    v=sys.argv[1]; os.makedirs(v+'/img',exist_ok=True)
    L=[l.split() for l in open(v+'/loc.txt') if l.strip() and l[0]!='#']
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(one,[(k,p,f'{v}/img/{k}.jpg') for k,p in L]): print(*r,flush=True)
