"""Reach: known pictures with videos taken out. controls.py SIZE(big|mid|small) > controls-SIZE.txt . One line for each control; widths and bits go to controls-SIZE.csv"""
import sys,time;sys.path.insert(0,'analysis/straighten')
from st import *
size=sys.argv[1]; rng=np.random.default_rng({'big':11,'mid':12,'small':13}[size]); n,(w0,w1),Ws,G=({'big':(5400,(80,125),(60,68,76,84,92,100,108,116,124,132,142,152,162),9000),'mid':(1400,(35,65),tuple(range(24,95,6)),3000),'small':(650,(20,40),tuple(range(12,61,4)),1500)})[size]
F=open(f'{H}/controls-{size}.csv','w'); F.write('picture,true_width,loss,burst,clock,width,bits,lost\n')
print('size',size,'videos',n); print('picture width loss burst clock | bits best_width bits_at_true | upright pairs within 1 and 3: D2, D4, D2 at the true width | agreement between draws (D2) | seconds')
for r in ((.02,.1,.2,.35,.45) if size=='small' else (.1,.2,.35,.45)):
    for ck in (('17','4') if size=='small' or r<.4 else ('4',)):
        for i,nm in enumerate(CTRL):
            t=time.time(); W=int(rng.integers(w0,w1+1)); burst=bool(i%2); x,tr=simulate(nm,W,n,r,ck,rng,burst); bg=density(x); R=scan(x,Ws,bg,D=2,fine={'big':3,'mid':2,'small':1}[size],G=G); b=base(x,bg)
            for w_,v in sorted(R.items()): F.write(f'{nm},{W},{r},{int(burst)},{ck},{w_},{v.gain:.1f},{v.lost}\n')
            F.flush(); m=max(R,key=lambda v:R[v].gain); n0=min(R,key=lambda v:abs(v-W)); z=[]; ag=0
            for q,(ww,D,sw) in enumerate(((m,2,0),(m,4,0),(n0,2,0))):
                o,lp,_,_=draw(x,ww,R[ww].g,D=D,bg=bg,rate=R[ww].rate,moves=100000,swap=sw,smax=4); p_=[place(*v) for v in o]; c,v=middle(p_,ww); z.append(up(c,tr,ww,W)); ag=v if q==0 else ag
            print(f'{nm:8} {W:3} {r:.2f} {int(burst)} {ck:>2} | {R[m].gain:6.0f} {m:3} {R[n0].gain:6.0f} |',' '.join(f'{a:.2f}/{c:.2f}' for a,c in z),f'| {ag:.2f} | {time.time()-t:.0f}',flush=True)
