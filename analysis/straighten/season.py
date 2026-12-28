"""One season: season.py SEASON scan : evidence by width, whole, halves, 20 shuffled copies. Seeds fixed. (Layouts: final.py.)"""
import sys,time;sys.path.insert(0,'analysis/straighten')
from st import *
import st; st.MODEL=open(H+'/width-model.txt').read().split()[0]   # the forecast that measures width best on known pictures (mark H)
S=sys.argv[1]; what=sys.argv[2]; x,t,names=season(S); n=len(x); bg=density(x); big=n>3000
D=2 if S in ('15','16','17') else int(os.environ.get('ST_D','2'))
WS=range(60,165,4) if S in ("16","17") else sorted(set(range(60,165,8))|{100}) if big else range(24,100,6) if n>1000 else range(12,64,4); FINE=2 if big else 1; GG=9000 if big else 3000
def show(R): return ' '.join(f'{w}:{R[w].gain:.0f}/{R[w].lost}' for w in sorted(R))
def scans():
    print(f'season {S}, {n} videos, D{D}. width:bits/lost'); R=scan(x,WS,bg,D=D,fine=FINE,G=GG); m=max(R,key=lambda v:R[v].gain); print('whole:',show(R)); print(f'  best {m}, {R[m].gain:.0f} bits, {R[m].gain/n:.2f} a video, lost {R[m].lost}, rates {[RL[k] for k in R[m].a]}',flush=True)
    parts=[('first half',0,n//2),('second half',n//2,n)]
    if S=='17': parts+=[('from video 2,600',2600,n),('up to video 2,600',0,2600)]
    if S=='16': parts+=[('from video 5,400',5400,n),('up to video 2,450',0,2450)]
    half=[]
    for nm,a,b in parts:
        Z=scan(x[a:b],WS,None,D=D,fine=FINE,G=GG); q=max(Z,key=lambda v:Z[v].gain); half.append((Z[q].lost/(Z[q].lost+b-a),q,Z,nm))
        print(f'{nm}: best {q}, {Z[q].gain:.0f} bits, {Z[q].gain/(b-a):.2f} a video, lost {Z[q].lost}\n  ',show(Z),flush=True)
    lo_,q,Z,nm=min(half[:2],key=lambda v:v[0]); src_,wd=(nm,q) if lo_<.15 else ('whole',m); Z=Z if lo_<.15 else R; wd=100 if 100 in Z and Z[wd].gain-Z[100].gain<=300 else wd; print(f'DRAW {wd} (from the {src_}, best there {q if lo_<.15 else m}, lost there {lo_:.0%} in the calmer half)',flush=True)
    rng=np.random.default_rng(5); o=[]
    for k in range(20):
        y=shuffle(x,10 if k<10 else 30,rng); Z=scan(y,list(WS)[::2],None,D=D,G=GG); q=max(Z,key=lambda v:Z[v].gain); o.append((Z[q].gain,q)); 
    print('shuffled, blocks of 10, best bits (width):',' '.join(f'{a:.0f}({b})' for a,b in o[:10])); print('shuffled, blocks of 30:',' '.join(f'{a:.0f}({b})' for a,b in o[10:])); print(f'MARK A: {"passed" if R[m].gain>50 and R[m].gain>max(o)[0] else "FAILED"} (season {R[m].gain:.0f}, best shuffled {max(o)[0]:.0f})',flush=True)
scans()
