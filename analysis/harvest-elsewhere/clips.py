"""A2 for soundtracks of 4 to 60 s: the whole clip is the piece, laid over the three recordings played at every speed. python clips.py LIST > clips.txt    Score x root(length / 60 s), as in speed.py."""
from lib import *; from speed import SP
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; C={0:[],1:[]}; few=0; n=0
for r in L:
    if not 4<=float(r[1])<60: continue
    n+=1; z=np.load(W+"f/%s.npz"%r[0])
    for low,key in ((0,"mid"),(1,"low")):
        for c in range(int(z["use"])):
            F=feat(z[key][c]) if len(z[key][c])>=8 else None
            if F is None or not F.any(): continue
            u=(F*F).sum(1)
            if u.sum()**2/max((u*u).sum(),1e-9)/len(F)<.25: few+=1; continue
            C[low].append((r[4].split("/")[-1][:30],"LR"[c],F/np.sqrt((F*F).sum())))
print("%d soundtracks of 4 to 60 s; sides and ranges used %d, too empty %d"%(n,len(C[0])+len(C[1]),few)); best={}
for nm in ("long","early","late"):
    x=recording(nm)
    for low in (0,1):
        rate=2000 if low else 8000
        for q in SP:
            if (q>1.2) if low else (q<.4): continue
            y=resample(x,next_fast_len(int(len(x)/8820/q*rate))).astype(np.float32)
            if len(y)<NF*3: continue
            G=feat(power(y,rate,bool(low)))
            if G is None: continue
            T=[t for t in C[low] if len(t[2])<=len(G)]
            if not T: continue
            m=next_fast_len(len(G)+240,True); FG=rfft(G,m,axis=0); c2=np.cumsum(np.r_[0.,(G*G).sum(1).astype(float)])
            for t in T:
                l=len(t[2]); e=c2[l:]-c2[:-l]; w=np.sqrt(l/240)/np.sqrt(np.maximum(e,.3*l*NB*.5))
                for d in (0,1):
                    s=irfft((FG*rfft(t[2][::-1] if d else t[2],m,axis=0).conj()).sum(1),m)[:len(e)]*w; k=int(s.argmax()); v=float(s[k])
                    if v>best.get((t[0],t[1],low,d),(0,))[0]: best[t[0],t[1],low,d]=(v,nm,round(k/4*q,1),round(1/q,3),l/4)
for d in (0,1): v=sorted(((b,k) for k,b in best.items() if k[3]==d),reverse=True); print({0:"forwards",1:"backwards"}[d],len(v),"; middle %.3f; best "%v[len(v)//2][0][0]+"; ".join("%.3f %s %s: %s at %.1f s, clip is the recording at %.2f times its speed, %.0f s"%(b[0],k[0],k[1],b[1],b[2],1/b[3],b[4]) for b,k in v[:6]))
