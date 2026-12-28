"""Later additions a, b and c.   PY -B analysis/bar-digits/more.py SOURCE WORK count > analysis/bar-digits/more.txt"""
import sys,re; sys.path.insert(0,"analysis/bar-digits"); from control import *
L=library(); Z=np.load(W+"/real.npz"); R=Z["all_R"].astype(np.float32); rng=np.random.default_rng(5)
real={k:float(score(L[k][0],R)[0].min()) for k in NAMES}; o=float(score(L["printable"][0],R)[4].min()); P7=[np.stack([rng.permutation(r) for r in R]) for _ in range(200)]
for k in NAMES: n=np.array([score(L[k][0],r)[0].min() for r in P7]); print(f"a. {k}: BROTHER {real[k]:.1f}; its shapes with levels in random places: median {np.median(n):.1f}, lowest 5% {np.quantile(n,.05):.1f}, share as low as BROTHER {(n<=real[k]).mean():.3f}",flush=True)
n=np.array([score(L["printable"][0],r)[4].min() for r in P7[:100]]); print(f"a. one-sided, 94 signs: BROTHER {o:.1f}; median {np.median(n):.1f}, lowest 5% {np.quantile(n,.05):.1f}, share as low {(n<=o).mean():.2f}",flush=True)
T=L["digits"][0][:,:,:4]; iu=np.triu_indices(10,1); d=np.sqrt(((T[:,:,None]-T[:,None])**2).sum(-1))[:,iu[0],iu[1]]; hits=[]
for c in range(40,217,8):
    x=d*c; near_=x<15; ok=(near_.sum(1)==3)&((near_|(x>=24)).all(1))
    for i in np.flatnonzero(ok):
        pr=[(iu[0][j],iu[1][j]) for j in np.flatnonzero(near_[i])]
        if len({v for q in pr for v in q})<6: continue
        for p in(0,1):
            v=232-c*(1-T[i] if p else T[i]); q=((v[:,None]-R[None])**2).sum(-1); w=1/((((v[:,None]-v[None])**2).sum(-1))<400).sum(1); hits.append((float(np.sqrt((q.min(0).mean()+(w*q.min(1)).sum()/w.sum())/2)),i,c,p,pr))
print(f"b. drawings of the digits with exactly three near pairs, the rest 24 or more apart, at some contrast: {len({h[1] for h in hits})} of {len(T)}; their best S {min(h[0] for h in hits) if hits else float('nan'):.1f}")
for h in sorted(hits,key=lambda h:h[0])[:3]: print("   S",round(h[0],1),"contrast",h[2],"pairs",[f"{a}={b}" for a,b in h[4]])
s=Z["all_n"]; N=6092*8
for m in(10,16,26): k=np.maximum(np.round(s*m),1); print(f"c. shares {s.round(3).tolist()} against the nearest multiples of 1/{m}: {k.astype(int).tolist()} (sum {int(k.sum())}); largest miss {np.abs(s-k/m).max():.4f}, middle miss {np.median(np.abs(s-k/m)):.4f}; counting error of a tenth {np.sqrt(.09/N):.4f}")
K_=re.findall(r"^(digits|hex|lower|binary) .*?left out: (\{.*?\}).*?kept in: (\{.*?\})",open("analysis/bar-digits/control-count.txt").read(),re.M)
for k in NAMES: a=[eval(x[1])[k] for x in K_ if x[0]==k]; b=[eval(x[2])[k] for x in K_ if x[0]==k]; print(f"known {k}: S of the right set, typeface family left out {sorted(a)}; kept in {sorted(b)}; as bad as BROTHER ({real[k]:.1f}) {sum(x>=real[k] for x in a)} and {sum(x>=real[k] for x in b)} of {len(a)}")
