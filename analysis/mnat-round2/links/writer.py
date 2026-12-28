"T2: version of the writing library noted in every held video file. Run from the project folder; standard library only."
import os,re,collections,sys
B="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"
C=collections.defaultdict(collections.Counter);n=0
def serie(p):
    f=os.path.basename(p);d=os.path.basename(os.path.dirname(p));m=re.search(r"[A-Z][A-Z_]{1,}(?: B)?",f.split("-")[0].split(".")[0]);return d+"/"+(m[0] if m else "numbered")
for top in (B,"archive-org/unfavorablesemicircle_201912/youtube2","archive-org/first-channel-clips","one-offs","stabilitory-newing-BROTHER","stabilitory-newing-BELT","brine"):
    for r,_,F in os.walk(top):
        for f in F:
            if not f.lower().endswith((".mp4",".webm",".mkv",".m4a")):continue
            p=os.path.join(r,f);s=os.path.getsize(p);n+=1
            with open(p,"rb") as h:
                b=h.read(200000)
                if s>200000:h.seek(max(200000,s-200000));b+=h.read()
            t=sorted(set(x.decode() for x in re.findall(rb"Lavf[0-9.]+|google",b)));C[(top.split("/")[0]+":"+serie(p))][" ".join(t) or "none"]+=1
print(n,"files")
T=collections.defaultdict(list)
for k,c in sorted(C.items()):
    for t,q in c.items():T[t].append((k,q))
for t,l in sorted(T.items(),key=lambda x:sum(q for _,q in x[1])):print("%s: %d files in %d groups: %s"%(t,sum(q for _,q in l),len(l),", ".join("%s %d"%x for x in l[:40])))
