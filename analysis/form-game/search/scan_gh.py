"""File trees of public GitHub repositories (sizes come with the listing). python3 -I scan_gh.py OUT < list of owner/name"""
import json,sys,os,re
exec(open("arc.py").read().split("if __name__")[0])
T={"A 34":11884496,"B 46":8039696,"C 47":8215600,"D 51":8914800}; out=sys.argv[1]; seen=set(l.split("\t")[0] for l in open(out)) if os.path.exists(out) else set(); o=open(out,"a"); n=0
for R in (l.strip() for l in sys.stdin):
    if R in seen or not R: continue
    try: t=json.loads(get("https://api.github.com/repos/%s/git/trees/HEAD?recursive=1"%R))
    except Exception as e:
        print("fail",str(e)[:60],flush=True)
        if "403" in str(e) or "429" in str(e): break
        continue
    L=t.get("tree",[]); v=[(f["path"],f.get("size",0)) for f in L if f["path"].lower().endswith(".vtf")]; h=[(k,f["path"],f["size"]) for f in L for k,s in T.items() if 24<=f.get("size",0)-s<=600]; n+=1
    o.write("%s\t%d\t%d\t%s\n"%(R,len(L),len(v),json.dumps(h))); o.flush()
    if h or t.get("truncated"): print("HIT" if h else "cut short",len(L),len(v),h[:8],flush=True)
print("repositories",n,"bytes",NET[0])
