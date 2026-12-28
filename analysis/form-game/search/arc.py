import json,sys,urllib.request,urllib.parse,time,re
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) Firefox/128.0"}
NET=[0]
def get(u,t=60):
    import gzip
    b=urllib.request.urlopen(urllib.request.Request(u,headers=dict(UA,**{"Accept-Encoding":"gzip"})),timeout=t); z=b''; t0=time.time()
    while 1:
        c=b.read1(1<<18)
        if not c: break
        z+=c
        if time.time()-t0>150: raise TimeoutError('too slow')
    NET[0]+=len(z); return gzip.decompress(z) if b.headers.get("Content-Encoding")=="gzip" else z
if __name__=="__main__":
    m=json.loads(get("https://archive.org/metadata/"+sys.argv[1])); 
    for f in m.get("files",[]): print(f["name"],f.get("size"),f.get("format"))
