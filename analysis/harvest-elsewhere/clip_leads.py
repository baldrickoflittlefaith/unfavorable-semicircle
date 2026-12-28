"""The clips over the best backwards score (0.150), cut in four and searched again over the recording at speeds within 3%: do the quarters fall in line (0.5 s)? python clip_leads.py LIST > clip_leads.txt"""
from lib import *; L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
for nm,name,c,low,q0 in (("early","harvest_5x_3455",0,0,5.053),("early","harvest_500x_14",0,0,6.94),("long","DIFF.webm",1,0,1.0618),("late","OUS_LOCK_SPED",1,1,.0506),("late","BRILL 50023",0,0,1.22)):
  for r in [r for r in L if name in r[4].split("/")[-1]][:1]:
    x=recording(nm); z=np.load(W+"f/%s.npz"%r[0]); c=min(c,int(z["use"])-1); rate=2000 if low else 8000; P={}
    for q in q0*(1+np.arange(-.03,.0301,.01)):
        F=feat(z["low" if low else "mid"][c]); H=len(F)//4; G=feat(power(resample(x,next_fast_len(int(len(x)/8820/q*rate))).astype(np.float32),rate,bool(low))); m=next_fast_len(len(G)+H,True); FG=rfft(G,m,axis=0); c2=np.cumsum(np.r_[0.,(G*G).sum(1).astype(float)]); e=np.sqrt(np.maximum(c2[H:]-c2[:-H],.3*H*NB*.5))
        for j in range(4):
            p=F[j*H:j*H+H]; p=p/np.sqrt((p*p).sum()+1e-9); s=irfft((FG*rfft(p,m,axis=0).conj()).sum(1),m)[:len(e)]/e; k=int(s.argmax())
            if s[k]>P.get(j,(0,))[0]: P[j]=(float(s[k]),k/4,q)
    u=[P[j][1]-j*H/4 for j in sorted(P)]; print("%s against %s, about %.2f times: quarters of %.1f s, %d of 4 in line; scores %s; starts %s s"%(r[4].split("/")[-1],nm,q0,H/4,max(sum(abs(a-b)<.5+.03*30 for b in u) for a in u)," ".join("%.2f"%P[j][0] for j in sorted(P))," ".join("%.1f"%v for v in u)))
