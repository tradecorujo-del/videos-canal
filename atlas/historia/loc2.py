import urllib.request,urllib.parse,json,sys,time
def get(u):
    for a in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'AtlasDocsResearch/1.0'}),timeout=50))
        except Exception as e: print('  err',str(e)[:60],flush=True); time.sleep(10)
if __name__=="__main__":
  for q in sys.argv[1:]:
      d=get('https://www.loc.gov/collections/historic-american-buildings-landscapes-and-engineering-records/?'+urllib.parse.urlencode(dict(q=q,fo='json',c=5,at='results'))) if q[0]!='*' else get('https://www.loc.gov/pictures/search/?'+urllib.parse.urlencode(dict(q=q[1:],fo='json',c=60)))
      if not d: continue
      print('##',q)
      for r in d.get('results',[]):
          i=r.get('image_url') or r.get('image',{}); print('  ',r.get('title','')[:90],'|',r.get('id') or r.get('links',{}).get('item'),'|',(i[-1] if isinstance(i,list) and i else i.get('full') if isinstance(i,dict) else ''),flush=True)
      time.sleep(4)
