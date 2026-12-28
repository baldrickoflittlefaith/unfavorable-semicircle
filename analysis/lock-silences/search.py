"""Q3 of CHECKS.txt: LOCK's list of changed and silent blocks on every place of every file, 33 first bytes, both directions; whole list, halves, quarters; and shifted lists as the measure of luck.
  python -I -B search.py WORKFOLDER LIST SHIFTS > results.tsv        LIST: tag, bytes, SHA-256, path by line. Files are read as data, never run. Large files are read in parts of 20,000,000 bytes that overlap."""
import sys, os, json, time, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
W,LST,NS=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=Tools(W); c,q=heard(W+"/lock.f32"); c,q=c[FIRST:],q[FIRST:]; end=int(np.flatnonzero(q==0)[-1])+1; c,q=c[:end].copy(),q[:end].copy(); N=end
print("# LOCK's list:",N,"blocks,",int(c.sum()),"changed,",int(q.sum()),"silent",flush=True)
def cut(i,k): w=N//k; return c[i*w:(i+1)*w].copy(),q[i*w:(i+1)*w].copy()
LS=[("whole",cut(0,1),N//3)]+[("half%d"%(i+1),cut(i,2),N//2) for i in (0,1)]+[("quarter%d"%(i+1),cut(i,4),N//4) for i in range(4)]
g=np.random.default_rng(2); pool=g.integers(100,N-100,1000); stat=open(W+"/"+(sys.argv[4] if len(sys.argv)>4 else "stat.jsonl"),"w"); part=20_000_000; lap=33*N+33
for row in open(LST):
    tag,size,h,p=row.rstrip("\n").split("\t"); size=int(size); mm=np.memmap(p,"u1","r"); best={}; luck={}; zero=0; valid=0; flat=[0,0,0]; t0=time.time(); sh=pool[g.integers(0,1000,NS)]
    for st in range(0,max(1,size-lap),part):
        a=np.asarray(mm[st:st+part+lap])
        if len(a)<150000 and st: continue
        for o in range(33):
            fc,fq,fl=T.file(a,o); valid+=T.valid; ch=np.flatnonzero(fq&(np.r_[0,fq[:-1]]==0)); v=np.flatnonzero(fq==0); f0=v[0] if len(v) else len(fq); e=fl[ch[ch>f0]].astype(int); flat[0]+=int((e<-32000).sum()); flat[1]+=int((abs(e)<655).sum()); flat[2]+=int((e>32000).sum())
            if o==0:
                for w in range(0,len(fc)-N+1,N):
                    C,Q=fc[w:w+N],fq[w:w+N]; d=np.diff(np.r_[0,Q,0].astype(int)); r=np.flatnonzero(d==-1)-np.flatnonzero(d==1); k=np.flatnonzero(C); stat.write(json.dumps([tag,os.path.splitext(p)[1].lower() or "-",float(C.mean()),float(Q.mean()),int((r>=5).sum()),int(r.max()) if len(r) else 0,int(np.diff(np.r_[0,k,N]).max())])+"\n")
            for bk in (0,1):
                F=T.back(fc,fq) if bk else (fc,fq)
                for nm,L,least in LS:
                    z=T.place(L,F,least)
                    for m,j,pl in (("J",z[0],z[1]),("C",z[5],z[6])):
                        if j>best.get((nm,m),(0,))[0]: M=len(fc); best[nm,m]=(float(j),st+o+33*int(M-1-pl if bk else pl),"back" if bk else "forw",float(z[2]),float(z[3]))
                for s in sh:
                    R=(np.roll(c,s),np.roll(q,s)); z=T.place(R,F,N//3); luck["whole"]=max(luck.get("whole",(0,0)),(float(z[0]),float(z[5]))) ; luck["wC"]=max(luck.get("wC",0),float(z[5]))
                    for nm,k in (("half",2),("quarter",4)): z=T.place((R[0][:N//k].copy(),R[1][:N//k].copy()),F,N//k); luck[nm]=max(luck.get(nm,0),float(z[0])); luck[nm+"C"]=max(luck.get(nm+"C",0),float(z[5]))
    luck["whole"]=luck.get("whole",(0,0))[0]; print(json.dumps(dict(tag=tag,size=size,sha=h[:16],name=os.path.basename(p),valid=valid,flat=flat,luck=luck,best={"%s %s"%k:v for k,v in best.items()},t=round(time.time()-t0,2))),flush=True); stat.flush()
