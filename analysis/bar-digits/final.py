"""BROTHER against the drawings, and random patterns through the same search.   PY -B analysis/bar-digits/final.py SOURCE WORK count > analysis/bar-digits/final.txt"""
import sys; sys.path.insert(0,"analysis/bar-digits"); import control as K; from control import *
F=draw.fonts(); L=library(); fam=np.array([draw.family(f) for f in F]); Z=np.load(W+"/real.npz"); LIM=float(open("analysis/bar-digits/limit.txt").read().split()[0]); rng=np.random.default_rng(77)
tot=sum(np.load(f"{W}/lib-{p}.npz")["tot"] for p in(0,1)); print("typeface, size and smoothing combinations tried, and those whose lines of ten keep one length (spread under .8 px):",{k:(int(t),len({tuple(x[:3]) for x in L[k][1].tolist()})) for k,t in zip(draw.SETS,tot)})
def fixed(t,c,p,R):
    v=232-c*(1-t[:,:4] if p else t[:,:4]); d=((v[:,None]-R[None])**2).sum(-1); near2=((v[:,None]-v[None])**2).sum(-1)<400; w=1/near2.sum(1); return float(np.sqrt((d.min(0).mean()+(w*d.min(1)).sum()/w.sum())/2)),v,d,near2,w
RA=[]
for t in range(200):
    r=rng.uniform(47,232,(10,4)); RA.append(joined(r,r,20.)[0])
null={k:np.array([score(L[k][0],r)[0].min() for r in RA]) for k in NAMES}
for k in NAMES:
    T,key=L[k]; S,C,p,J,_=score(T,Z["odd_R"]); i=int(S.argmin()); s,v,d,n2,w=fixed(T[i],C[i],p[i],Z["even_R"].astype(np.float32)); fi,em,sm,bx,sh=map(int,key[i]); sg=draw.SETS[k]; g=d.argmin(0); wd=T[i][:,5]; ww=wd[g]-wd[g].mean(); rw=Z["even_w"]-Z["even_w"].mean(); rms=float(np.sqrt(((ww-rw)**2).mean()))
    print(f"\n{k}: {len(T)} drawings. Best on the odd videos S {S[i]:.1f}, on the even {s:.1f} (limit {LIM}); random patterns: median {np.median(null[k]):.1f}, lowest 5% {np.quantile(null[k],.05):.1f}, share lower than BROTHER {(null[k]<s).mean():.3f}")
    print(f"   {os.path.basename(F[fi]).split('.')[0]} {em} px {'smooth' if sm else 'unsmoothed'}, {draw.BOX[bx]}, {draw.SHRINK[sh]}, contrast {C[i]:.0f}, {'light on dark' if p[i] else 'dark on light'}; joined signs {w.sum():.1f}; widths differ by {rms:.3f} px, correlation {np.corrcoef(ww,rw)[0,1] if ww.std()>1e-6 else float('nan'):.2f}; spread of widths predicted {ww.std():.3f}, measured {rw.std():.3f}")
    print("   signs that fall together:",sorted({"".join(sg[b] for b in np.flatnonzero(n2[a])) for a in range(len(sg))}),"| nearest sign and miss for each measured shape:",[(np.round(r).astype(int).tolist(),sg[a],round(float(np.sqrt(d[a,j])),1)) for j,(r,a) in enumerate(zip(Z["even_R"],g))])
    print("   verdict: (1) limit",s<LIM,"(2) random",(null[k]<s).mean()<=.05,"(3) seven signs",abs(w.sum()-7)<=1,"(4) widths",rms<.1)
    J7=np.abs(J-7)<=1; print(f"   lowest S with six to eight signs {S[J7].min() if J7.any() else float('nan'):.1f}; share of drawings with six to eight signs at their best contrast {J7.mean():.3f}")
T=L["printable"][0]; O=score(T,Z["odd_R"])[4]; i=int(O.argmin()); no=np.array([score(T,r)[4].min() for r in RA[:100]]); key=L["printable"][1][i]; print(f"\none-sided, 94 signs: {len(T)} drawings, best O {O[i]:.1f} ({os.path.basename(F[key[0]]).split('.')[0]} {key[1]} px); random patterns median {np.median(no):.1f}, lowest 5% {np.quantile(no,.05):.1f}")
for f in sorted(__import__("glob").glob(W+"/case-count-*.npz")):
    k=os.path.basename(f).split("-")[2]
    if k!="random": z=np.load(f); print("   known lines, one-sided:",os.path.basename(f)[11:-4],round(float(score(T,z["R"])[4].min()),1),end=";")
