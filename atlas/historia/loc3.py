import json,os,sys,time
from loc2 import get
import urllib.parse
db=json.load(open('loc.json')) if os.path.exists('loc.json') else {}
for q in open(sys.argv[1]).read().split('\n'):
    if not q or q in db: continue
    d=get('https://www.loc.gov/pictures/search/?'+urllib.parse.urlencode(dict(q=q,fo='json',c=40)))
    if d is None: continue
    db[q]=[dict(t=r.get('title',''),d=(r.get('created_published_date') or '')[:40],item=r.get('links',{}).get('item'),img=r.get('image',{}).get('full','')) for r in d.get('results',[])]
    json.dump(db,open('loc.json','w')); n=[x for x in db[q] if 'notdigit' not in x['img']]
    print('##',q,len(n),flush=True)
    for x in n[:26]: print('  ',x['t'][:78],'|',x['d'][:16],'|',x['img'].split('/pnp/')[-1],flush=True)
    time.sleep(3)
