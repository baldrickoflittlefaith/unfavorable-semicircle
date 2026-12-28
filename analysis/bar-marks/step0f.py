"""Step 0f: do rare marks link the line with its end?   PY -B analysis/bar-marks/step0f.py WORK > analysis/bar-marks/step0f.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import table; W=sys.argv[1]; Z=np.load(W+"/marks.npz"); T7,S7,sh=table(Z); rare=Z["T"][[k for k in range(10) if Z["T"][k][1]>232 and Z["T"][k][3]<215]]
print("rare marks, levels:",rare.round().astype(int).tolist())
ends=lambda a:np.mean([phi(a[:,p],a[:,z],7) for p in range(1,7) for z in(8,9)]); inner=lambda a:np.mean([phi(a[:,p],a[:,z],7) for p in range(0,6) for z in range(p+3,8)])
def err(a,f): r=np.random.default_rng(0); v=[f(np.stack([r.permutation(a[:,p]) for p in range(10)],1)) for _ in range(12)]; return np.std(v,ddof=1)
for n in("brother","belt","rate"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=strip(y); i=full(s); f=s[i]; c=cells(f); w=30-np.argmax((f[:,2:4]>60).any(1)[:,::-1],1); T9=np.concatenate([T7,rare]); a9,_,_=shapes(c,T9,np.concatenate([S7,np.zeros((2,4))])); a,_,_=shapes(c,T7,S7); has=(a9[:,:9]>=7).any(1); num=(a9[:,:9]>=7).sum(1); col=f[:,2:4,19].mean(1)
    print(f"\n{n}: lines with a rare mark {has.sum()}, with two or more {(num>1).sum()}; 19 wide {(w==19).sum()}; both {((w==19)&has).sum()}; of the lines with a rare mark {((w==19)&has).sum()/max(has.sum(),1):.3f} are 19 wide, of the 19 wide {((w==19)&has).sum()/(w==19).sum():.3f} hold one")
    print("  rare marks by place 0 to 9:",[int((a9[:,p]>=7).sum()) for p in range(10)],"| 19 wide lines: mean level of the last column",col[w==19].mean().round(1),", others",col[w==20].mean().round(1))
    for t,m in(("all lines",w>0),("20 wide",w==20),("19 wide",w==19),("20 wide, no rare mark",(w==20)&~has),("with a rare mark",has)):
        if m.sum()>200: print(f"  {t:24s} {m.sum():6d} lines: L of places 1 to 6 with the last two {ends(a[m]):6.2f} +- {err(a[m],ends):.2f} | between places 0 to 7, three or more apart {inner(a[m]):6.2f} +- {err(a[m],inner):.2f}",flush=True)
    if n=="brother":
        print("  mean picture of the line, rows 39 and 40, 19 wide against 20 wide:"); [print("   ",f[m][:,r,:22].mean(0).round().astype(int).tolist()) for m in(w==19,w==20) for r in(2,3)]
        for k in np.flatnonzero(w==19)[:12]: print("   19 wide, set",i[k],"row 39",f[k,2,:21].round().astype(int).tolist(),"row 40",f[k,3,:21].round().astype(int).tolist())
