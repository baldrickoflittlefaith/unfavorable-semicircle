"""prep.py WORKDIR : finds each clean reading in its printed text and picks the passage of 6 pieces (CHECKS.txt, 1). Reads WORKDIR/files.tsv, clean/*.json (word times of Parakeet v2) and texts/. Writes cases.json"""
import sys,json,re,difflib,statistics as st
from pathlib import Path
W=Path(sys.argv[1]); norm=lambda s:re.sub(r" +"," ",re.sub(r"[^A-Z ]"," ",s.upper().replace("'","").replace("’","").replace("Æ","AE").replace("É","E"))).strip()
def book(g):
    t=(W/"texts"/f"{g}.txt").read_text(errors="ignore"); t=t[t.index("*** START"):t.index("*** END")].split("\n")[1:]; return [(l.strip(),norm(re.sub(r"\[.*?\]|\{\d+\}"," ",l))) for l in t]
def find(words,B):
    """for each printed line, the times of its words, from the best matching stretch of the book"""
    flat=[(w,i) for i,(_,n) in enumerate(B) for w in n.split()]; tri={}
    for k in range(len(flat)-2): tri.setdefault(tuple(w for w,_ in flat[k:k+3]),[]).append(k)
    hits=[tri[t][0] for a in range(len(words)-2) if len(tri.get(t:=tuple(w for w,*_ in words[a:a+3]),[]))==1]
    if len(hits)<10: return None
    m=int(st.median(hits)); a,b=max(0,m-len(words)),min(len(flat),m+len(words)); F=flat[a:b]; T={}
    for x in difflib.SequenceMatcher(None,[w for w,_ in F],[w for w,*_ in words],autojunk=False).get_matching_blocks():
        for k in range(x.size): T[a+x.a+k]=words[x.b+k][1:]
    L={}
    for k in range(a,b): L.setdefault(flat[k][1],[]).append(T.get(k))
    return L
out=[]; seen={}
for row in (W/"files.tsv").read_text().splitlines():
    k,g,j,f,title,sec,md5=row.split("\t"); src=k; need=1 if g=="19221" else 3
    if seen.get(src,0)>=need+int(sys.argv[2] if len(sys.argv)>2 else 0): continue
    raw=json.loads((W/"clean"/(f[:-4]+".json")).read_text()); words=[(w,a,b) for x,a,b in raw for w in norm(x).split()]; B=book(g); L=find(words,B); why="not found"
    if L:
        ok=[i for i in sorted(L) if len(L[i])==len(B[i][1].split()) and sum(t is not None for t in L[i])>=.6*len(L[i])]
        prose=st.median(len(B[i][0]) for i in ok)>62 if ok else True; ok=[i for i in ok if re.search("[a-z]",B[i][0])]
        # the title and the announcement come before the first printed line of the poem: a line counts from the first run of 4 lines found in a row
        rows=[i for i in range(ok[0],ok[-1]+1) if B[i][1] and re.search("[a-z]",B[i][0])] if ok else []; first=next((n for n in range(len(rows)-3) if all(r in ok for r in rows[n:n+4])),None)
        why="prose" if prose else "no run of lines"
        if first is not None and not prose:
            rows=rows[first:]; two=st.median(len(B[i][1].split()) for i in rows)<5.5; P=[rows[n:n+2] for n in range(0,len(rows)-1,2)] if two else [[r] for r in rows]; why="no passage fits"
            for n in range(len(P)-5):
                q=P[n:n+6]; tm=[[t for r in p for t in L.get(r,[None])] for p in q]; nw=sum(map(len,tm)); al=[t for p in tm for t in p]
                if any(p[0] is None for p in tm) or al[-1] is None or sum(t is not None for t in al)<.85*nw: continue
                a,b=al[0][0],al[-1][1]
                if 38<=nw<=52 and 14<=b-a<=24:
                    near=lambda R:[B[r][1] for r in R if B[r][1] and re.search("[a-z]",B[r][0])]; join=lambda R:[" ".join(B[r][1] for r in p) for p in R]
                    out.append(dict(id=f[:-9],src=src,book=g,file=f,title=title,md5=md5,md5_ok=None,pieces=join(q),other=join(P[n+6:n+16])or join(P[:n]),starts=[p[0][0] for p in tm],a=a,b=b,words=nw,intro=" ".join(x for x,*_ in raw[:28]),poem=[B[r][1] for r in rows])); why=None; seen[src]=seen.get(src,0)+1; break
    print(f"{f:44s} {title[:34]:34s}",why or f"{out[-1]['words']} words, {out[-1]['b']-out[-1]['a']:.1f} s")
json.dump(out,open(W/"cases.json","w"),indent=1); print(len(out),"cases")
