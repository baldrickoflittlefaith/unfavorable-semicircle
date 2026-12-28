import re,html,json,collections
G=collections.defaultdict(lambda:[set(),0,0,[]])
def add(src,name,size):
    x=re.sub(r"\.\w+$","",name); x=re.sub(r"-[\w-]{11}$","",x)
    m=re.match(r"^(.*?)[\s_]*(\d+)$",x); k,n=(m[1],int(m[2])) if m else (x,None)
    g=G[(src,k)]; g[1]+=1; g[2]+=size; g[3].append(name)
    if n is not None: g[0].add(n)
for f in json.load(open("ia2.json"))["files"]:
    if f["source"]=="original" and "/" in f["name"] and re.search(r"\.(mp4|webm|mkv)$",f["name"]):
        d,b=f["name"].rsplit("/",1); add(d,b,int(f["size"]))
for r in re.findall(r'<tr>\s*<td>(.*?)</tr>',open("7z.html",errors="replace").read(),re.S):
    t=html.unescape(re.sub(r'<[^>]+>','\t',r)); p=[q.strip() for q in t.split('\t') if q.strip()]
    if p and re.search(r"\.(mp4|webm|mkv|flv)$",p[0]): add("first",p[0].split("/",1)[-1],int(p[-1]) if p[-1].isdigit() else 0)
rows=[]
for (s,k),(n,c,b,ex) in G.items():
    if c<3: continue
    lo,hi=(min(n),max(n)) if n else (0,0); miss=(hi-lo+1-len(n)) if n else -1
    rows.append((s,k,c,len(n),lo,hi,miss,round(b/1e6,1),ex[0][:45],sorted(set(range(lo,hi+1))-n)[:8] if 0<miss<5000 else ''))
rows.sort(key=lambda r:(r[0],-r[2]))
for s in ("youtube2","stabilitory newing","first"):
    q=[r for r in rows if r[0]==s]; print("##",s,len(q),"groups; files distinct-nums lo hi missing MB")
    for r in q[:70]: print(*r[1:],sep=" | ")
