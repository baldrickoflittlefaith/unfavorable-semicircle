"""rank2.py ITEMS.tsv SCANDIR KNOWN.tsv OUT_PREFIX: one table of best windows. Score = AST speech/singing probability x (.25+.75 min(VAD share/.3,1)); 'tail' = share of ALL windows at the same speed and treatment, over all files, that score at least as high; expected = tail x windows at that speed and treatment.
Writes PREFIX-windows.tsv.gz (every window with score > .05), PREFIX-files.tsv (per file: windows, silence, quantiles, best) ; K=matched known clip inside the window"""
import sys,os,gzip,numpy as np,collections
I=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; O=sys.argv[2]; sg=lambda v:1/(1+np.exp(-v.astype(float))); C=("mix","left","right","diff")
kn=collections.defaultdict(list)
for f in sys.argv[3].split(","):
    for l in open(f).readlines()[1:]:
        i,n,c,s,d,m,t,k,v,r=l.rstrip("\n").split("\t")
        if float(v)>(.8 if m=="raw" else .6) and k not in "6XFD": kn[i].append((float(t),k))
        elif float(v)>.9: kn[i].append((float(t),k))
D_=[];pool=collections.defaultdict(list)
for id_,sr,ch,dur,n,name,p in I:
    f=f"{O}/{id_}.npz"
    if not os.path.exists(f): continue
    d=np.load(f,allow_pickle=True); K,V,A=d["K"],d["V"],d["A"]
    if not len(K): D_.append((id_,name,float(dur),K,V,np.zeros(0),np.zeros(0),np.zeros(0))); continue
    sp=sg(A[:,:9].max(1)); si=sg(A[:,10:16].max(1)); s=np.maximum(sp,si)*(.25+.75*np.minimum(V[:,3]/.3,1)); D_.append((id_,name,float(dur),K,V,s,sp,si))
    for a in np.unique(K[:,0]):
        for q in (0,1): pool[a,q].append(s[(K[:,0]==a)&(K[:,3]==q)])
pool={k:np.sort(np.concatenate(v)) for k,v in pool.items()}; R=[]; nt=sum(len(v) for v in pool.values())
fo=open(sys.argv[4]+"-files.tsv","w"); fo.write("id\tname\tseconds\twindows\tmedian\tq99\tbest\n"); go=gzip.open(sys.argv[4]+"-windows.tsv.gz","wt"); go.write("id\tname\tspeed\tch\tdir\tden\tstart\tscore\tspeech\tsinging\tvad_share\tvad_max\ttail\tknown\n")
for id_,name,dur,K,V,s,sp,si in D_:
    fo.write(f"{id_}\t{name}\t{dur:.0f}\t{len(K)}\t"+("\t\t\n" if not len(K) else f"{np.median(s):.3f}\t{np.quantile(s,.99):.3f}\t{s.max():.3f}\n"))
    for i in np.flatnonzero(s>.05):
        p=pool[K[i,0],K[i,3]]; tail=(len(p)-np.searchsorted(p,s[i]))/len(p); w=10*K[i,0]; k="".join(dict.fromkeys(c for t,c in sorted(set(kn[id_])) if K[i,4]-.5<=t<=K[i,4]+w)); r=(id_,name,f"{K[i,0]:g}",C[int(K[i,1])],"rev" if K[i,2] else "fwd",int(K[i,3]),f"{K[i,4]:g}",f"{s[i]:.3f}",f"{sp[i]:.3f}",f"{si[i]:.3f}",f"{V[i,3]:.2f}",f"{V[i,2]:.2f}",f"{tail:.2e}",k); go.write("\t".join(map(str,r))+"\n"); R.append((tail,-s[i],r))
go.close(); print(len(D_),"soundtracks;",nt,"windows; score>.05:",len(R)); b={}
print("per speed/treatment: n, 99%, 99.9%, max",{f"x{k[0]:g}d{k[1]}":(len(v),*(round(float(z),2) for z in (np.quantile(v,.99),np.quantile(v,.999),v[-1]))) for k,v in sorted(pool.items())})
for t,m,r in sorted(R): b.setdefault(r[0],[]).append(r)
for j,(k,v) in enumerate(sorted(b.items(),key=lambda z:-float(z[1][0][7]))): 
    if ("BRILL 5" in v[0][1]): continue
    if j<130: print(f"{v[0][1][:24]:24s}"," ".join(f"[x{r[2]} {r[4]} {r[3]} d{r[5]} t{r[6]} s{r[7]} sp{r[8]} v{r[10]} {r[12]} {r[13]}]" for r in v[:2]))
