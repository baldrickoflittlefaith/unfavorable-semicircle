"""Follow-ups, decided after seeing season7.txt. Run: nice python3 -I analysis/original-series/merge/more.py track|others|check|straighten > analysis/original-series/merge/NAME.txt"""
import sys,os,io,contextlib; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+"/../parts")
from width import *
with contextlib.redirect_stdout(io.StringIO()):
    from common import load,C; from clock import K
ALL=load()[0]
def get(s,k="earlier of the two",cut=0): Q=sorted([r for r in ALL if r["season"]==s][cut:],key=K[k]); return np.array([r["rgb"] for r in Q],float)
def peaks(L,q,n=6): i=[j for j in np.argsort(-q) if q[j]==q[max(0,j-4):j+5].max()][:n]; return ", ".join(f"{L[j]} ({q[j]:.1f})" for j in i)
def track():
    rng=np.random.default_rng(3); x=get(7,cut=270); n=len(x)
    for w,st in ((1000,1000),(1500,750),(2400,1200)):
        print(f"pieces of {w}, best distance from 40 to 140")
        for p in range(0,n-w//2,st):
            y=x[p:p+w]
            if len(y)<w*.7: continue
            a,z,l,L,q=test(y,40,140,rng,N=100); print(f"  from {p}: {a} (strength {z:.1f}, luck {l:.0%}); peaks {peaks(L,q,3)}",flush=True)
def others():
    rng=np.random.default_rng(4); n=0; X={}
    for s in (5,9,13,14):
        for k in ("file time","earlier of the two"):
            x=X[s]=get(s,k); hi=min(226,len(x)//3); a,z,l,L,q=test(x,7,hi,rng,N=200); n+=1; h=len(x)//2; hs=[test(y,7,min(hi,h//3),rng,N=100)[:3] for y in (x[:h],x[h:])]
            print(f"season {s}, {k}, {len(x)} videos, 7 to {hi}: best {a} (strength {z:.1f}, luck {l:.1%}); peaks {peaks(L,q)}; halves "+"; ".join(f"{a} ({z:.1f}, {l:.0%})" for a,z,l in hs),flush=True)
    a,b=[C.Counter(map(tuple,X[s].astype(int))) for s in (13,14)]; tot=C.Counter(tuple(r["rgb"]) for r in ALL); sh=set(a)&set(b)
    print(f"13 has {len(a)} colours, 14 has {len(b)}, exactly shared {len(sh)}, of them uncommon (12 uses or fewer) {sum(tot[c]<=12 for c in sh)}; for comparison 13 shares",{s:len(set(a)&{tuple(r['rgb']) for r in ALL if r['season']==s}) for s in (3,8,11,15,16)})
    x=np.concatenate([X[13],X[14]]); a_,z,l,L,q=test(x,7,226,rng,N=200); print(f"13 and 14 joined, {len(x)}: best {a_} (strength {z:.1f}, luck {l:.1%}); peaks {peaks(L,q)}"); print("runs tested",n+1)
AT=np.array([500,1500,2500,3500,4500,5500,6550]); LEN=np.array([62,62,74,76,81,85,78.])   # from track.txt, pieces of 1000
def check():
    """known pictures, thinned as unevenly as 7b seems to be, out of order: does the count of rows come out right?"""
    from PIL import Image; rng=np.random.default_rng(6); res=residuals()["earlier of the two"]; G="analysis/pictures-study/gallery/"; good=tot=0
    for W in (94,110,132):
        o=[]
        for n in ("brother-512x512","clean-512x512","dual-769x769","harvest-750x700","lock-relock-250x250","rapid-500","stem-1000x1000","fond-200x228","broad-1000-rows-filled"):
            im=Image.open(G+n+".png").convert("RGB"); x=np.asarray(im.resize((W,97),Image.BOX),float).reshape(-1,3); N=len(x); keep=np.interp(np.arange(N)/N,(AT*1.)/7112,LEN)/W; x=disorder(x[rng.random(N)<keep],res,rng); rows=0; c=True
            for p in range(0,6001,1000):
                y=x[p:p+1000] if p<6000 else x[p:]; a,z,l,*_=test(y,40,140,rng,N=40); rows+=len(y)/a; c&=l<=.01
            ok=abs(rows/97-1)<=.08; good+=ok; tot+=1; o.append(f"{n.split('-')[0]} {rows:.0f}{'*' if ok else ''}{'' if c else '?'}")
        print(f"rows of {W}, 97 rows: counted {', '.join(o)}   (* within 8%, ? some piece not clear)",flush=True)
    print(f"right {good} of {tot}")
def straighten():
    """best effort for the eye: each row slid against the rows above (analysis/layout/layout.py), for three widths in the range. Set ALIGN_SO to a file in a temporary folder"""
    sys.path.insert(0,H+"/../../layout"); from layout import align,picture; from PIL import Image,ImageDraw,ImageFont; x=get(7,cut=270); n=len(x); P=[]; z=5; rng=np.random.default_rng(8); print('rows in 7b, adding up videos / distance:',round(sum(1/np.interp(np.arange(n),AT,LEN)),1)); f=ImageFont.load_default(18)
    d2=((x-x.mean(0))**2).sum(1).mean()
    for W in (100,110,130):
        G=int(n*(W/76.3-1)*1.25); g,g0,c=align(x,W,G,q=.3,K=4,KM=12,s2=d2*.12,iters=8,tail=.4); A=picture(x,g,W).astype(float); m=(A==(255,0,255)).all(2); print(f"{W} wide: {g[-1]} blanks put in, {len(A)} rows, cost {c[-1]:.0f}; the videos shuffled in blocks of 30: "+", ".join(f"{align(shuf(x,30,rng),W,G,q=.3,K=4,KM=12,s2=d2*.12,iters=8,tail=.4)[2][-1]:.0f}" for _ in range(3)),flush=True)
        for _ in range(60):   # blanks take the average of their filled neighbours
            if not m.any(): break
            B=np.pad(np.where(m[...,None],0,A),((1,1),(1,1),(0,0))); k=np.pad((~m).astype(float),1); q=lambda v:v[:-2,1:-1]+v[2:,1:-1]+v[1:-1,:-2]+v[1:-1,2:]; w=q(k); t=m&(w>0); A[t]=q(B)[t]/w[t][:,None]; m=m&~t
        A[m]=255; P.append((f"{W} wide, straightened",A))
    im=Image.new("RGB",(sum(a.shape[1]*z+20 for _,a in P)+20,max(a.shape[0] for _,a in P)*z+50),"white"); d=ImageDraw.Draw(im); u=20
    for nm,a in P: d.text((u,10),nm,fill="black",font=f); im.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),Image.NEAREST),(u,40)); u+=a.shape[1]*z+20
    im.save(H+"/season-7-three-widths.png")
globals()[sys.argv[1]]()
