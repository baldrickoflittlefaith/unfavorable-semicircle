import re,html,csv,sys,collections
D=sys.argv[1]; F={}
for r in re.findall(r'<tr>\s*<td>(.*?)</tr>',open("7z.html",errors="replace").read(),re.S):
    p=[q.strip() for q in html.unescape(re.sub(r'<[^>]+>','\t',r)).split('\t') if q.strip()]
    if p and (m:=re.search(r"([\w-]{11})(\.f\d+)?\.(mp4|webm|mkv|m4a|flv|3gp)$",p[0])): F.setdefault(m[1],[]).append((p[0],m[3],int(p[-1]) if p[-1].isdigit() else 0))
print("files",sum(map(len,F.values())),"ids",len(F),"ext",dict(collections.Counter(x[1] for v in F.values() for x in v)),"GB",round(sum(x[2] for v in F.values() for x in v)/1e9,2))
man=[r for r in csv.reader(l for l in open(D+"/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")) if len(r)>=8]
ids=[re.sub(r"(\.f\d+)?\.\w+$","",r[7])[-11:] for r in man]; M=set(ids)
br={r["youtube_id"] for r in csv.DictReader(open(D+"/brill.csv",encoding="utf-8"))}
print("unnamed in manifest",len(man),"available",sum(i in F for i in ids)); u=[i for i,r in zip(ids,man) if r[6]=="unknown"]; print("unknown",len(u),"available",sum(i in F for i in u))
ab={k for k,v in F.items() if "BRILL" in v[0][0]}; print("BRILL available",len(ab),"transcribed",len(br),"of which available",len(br&ab),"available but untranscribed",len(ab-br))
o=[v[0][0] for k,v in F.items() if k not in ab and k not in M]; print("others not in manifest",len(o),o[:14])
