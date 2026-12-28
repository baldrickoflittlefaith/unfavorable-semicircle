#!/usr/bin/env python3
"""Download Professor Kliq's Creative Commons tracks from the Internet Archive. python3 -I get_songs.py FOLDER LIST.tsv   Each in its own folder; one at a time, 3 s apart. LIST: name, address, bytes, sha256, title, seconds, licence."""
import sys,os,json,time,hashlib,urllib.request,urllib.parse
U={"User-Agent":"Mozilla/5.0 (audio research)"}; out=sys.argv[1]; rows=[]
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=U),timeout=120).read()
for it,mx in(("jamendo-049760",99),("jamendo-109465",99),("jamendo-127400",99),("jamendo-053465",6)):
    m=json.loads(get("https://archive.org/metadata/"+it)); lic=m["metadata"].get("licenseurl","not stated"); n=0
    for f in m["files"]:
        if not f["name"].endswith(".mp3") or f.get("source")!="original" or float(f.get("length") or 0)>600 or n>=mx: continue
        if it=="jamendo-127400" and "Beautiful" not in f["name"]: continue
        n+=1; u="https://archive.org/download/%s/%s"%(it,urllib.parse.quote(f["name"])); d="%s/%s_%02d"%(out,it,n); p=d+"/a.mp3"
        if not os.path.exists(p):
            os.makedirs(d); b=get(u); open(p,"wb").write(b); time.sleep(3)
        b=open(p,"rb").read(); rows.append((os.path.basename(d),u,len(b),hashlib.sha256(b).hexdigest(),f.get("title",f["name"]),f.get("length"),lic)); print(rows[-1][0],rows[-1][4],len(b),flush=True)
        open(sys.argv[2],"w").write("name\taddress\tbytes\tsha256\ttitle\tseconds\tlicence\n"+"\n".join("\t".join(map(str,r)) for r in rows)+"\n")
