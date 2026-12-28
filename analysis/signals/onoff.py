#!/usr/bin/env python3
"""Half-second on/off bytes. python3 -I onoff.py env LIST.tsv ENVDIR SECONDS SHARD/OF | onoff.py clips noise.pkl CAB_FOLDER | onoff.py score ENVDIR
env: 10 ms levels (dB) of L, R, L-R, total and above 2 kHz, at 16 kHz.   Score: eight equal slots split into loud and quiet; R2 = part of the level's variance inside the 8 slots
that the two-level pattern explains; needs >=3 changes and >=8 dB. Slot widths 0.30-0.80 s are all scored, so 0.46-0.56 s can be compared with the rest."""
import sys,os,time,glob,hashlib,pickle,subprocess,numpy as np
R=16000;Q=160
def lev(x):
    n=len(x)//Q; x=x[:n*Q]; hp=np.fft.irfft(np.fft.rfft(x)*(np.fft.rfftfreq(len(x),1/R)>2000),len(x)); f=lambda y:20*np.log10(np.sqrt((y.reshape(-1,Q)**2).mean(1))+1e-4); return f(x),f(hp)
def score(e,ws,hop=2):
    e=e.astype(float); c=np.concatenate([[0],np.cumsum(e)]); q=np.concatenate([[0],np.cumsum(e*e)]); out={}
    for w in ws:
        t=np.arange(0,len(e)-8*w+1,hop)
        if len(t)==0: continue
        m=np.stack([c[t+(k+1)*w]-c[t+k*w] for k in range(8)],1)/w; tot=q[t+8*w]-q[t]-(c[t+8*w]-c[t])**2/(8*w); s=np.sort(m,1); g=s.mean(1,keepdims=True); cs=np.cumsum(s,1); k=np.arange(1,8); lo=cs[:,:-1]/k; hi=(cs[:,-1:]-cs[:,:-1])/(8-k); b=w*(k*(lo-g)**2+(8-k)*(hi-g)**2); j=b.argmax(1); a=np.arange(len(t)); th=(s[a,j]+s[a,j+1])/2; p=m>th[:,None]; ch=np.abs(np.diff(p.astype(int),axis=1)).sum(1); r=b[a,j]/(tot+1e-9)*(ch>=3)*(hi[a,j]-lo[a,j]>=8); out[w]=(t,r,p)
    return out
def best(e,ws):
    B=(0,0,0,"")
    for w,(t,r,p) in score(e,ws,1).items():
        k=int(r.argmax()); 
        if r[k]>B[0]: B=(round(float(r[k]),3),w/100,round(t[k]/100,2),"".join(map(str,p[k].astype(int))))
    return B
WS=list(range(46,57))
if __name__=="__main__":
    if sys.argv[1]=="env":
        T=time.time()+float(sys.argv[4]); a,b=map(int,sys.argv[5].split("/")); os.makedirs(sys.argv[3],exist_ok=True)
        for i,l in enumerate(open(sys.argv[2])):
            f=l.rstrip("\n").split("\t")[2]; o=sys.argv[3]+"/"+hashlib.md5(f.encode()).hexdigest()[:10]+".npz"
            if i%b!=a or os.path.exists(o): continue
            if time.time()>T: print("more"); sys.exit()
            p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","f32le","-"],stdout=subprocess.PIPE); E={}
            while True:
                d=p.stdout.read(R*60*8); x=np.frombuffer(d[:len(d)//8*8],np.float32).reshape(-1,2).astype(float)
                if len(x)<Q: break
                for c,y in(("L",x[:,0]),("R",x[:,1]),("D",x[:,0]-x[:,1])):
                    u,v=lev(y); E.setdefault(c+"t",[]).append(u.astype(np.float16)); E.setdefault(c+"h",[]).append(v.astype(np.float16))
                if len(d)<R*60*8: break
            E={k:np.concatenate(v) for k,v in E.items()}; same=np.abs(E["Lt"]-E["Rt"]).max()<.05 and E["Dt"].max()<-60; np.savez(o,src=f,**{k:v for k,v in E.items() if k[0]=="L" or not same})
        print("done")
    elif sys.argv[1]=="clips":
        def rs(x,sr): F=np.fft.rfft(x); m=int(len(x)*R/sr); return np.fft.irfft(F[:m//2+1],m)*m/len(x)
        def show(n,x):
            x=np.concatenate([np.zeros(R//2),x[:R*20],np.zeros(R//2)]); u,v=lev(x); u=np.maximum(u,u.max()-45);v=np.maximum(v,v.max()-45); A,B=best(u,WS),best(v,WS); C=max(best(u,range(30,45)),best(v,range(30,45)),best(u,range(58,81)),best(v,range(58,81))); print("%-30s total %s | >2k %s | other widths %s"%(n,A,B,C[:2])); return max(A[0],B[0]),max(A[0],B[0])-C[0]
        g={}
        for k,o in pickle.load(open(sys.argv[2],"rb")).items():
            if o["label"]!="silence": g.setdefault(o["seasons"][0],[]).append(show("s%d %s %s"%(o["seasons"][0],k[:6],o["label"][:12]),rs(o["a"][:,0].astype(float),o["sr"])))
        for n in(0,34,35,18,31,2,13,6,3,14,5,21,1,20,48,62,7,19):
            f=glob.glob(sys.argv[3]+"/* %d - *.mp4"%n)[0]; g.setdefault("CAB",[]).append(show("CAB %d"%n,np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(R),"-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)))
        for k,v in g.items(): v=np.array(v); print(k,len(v),"median best R2 %.2f max %.2f; beats other widths in %d"%(np.median(v[:,0]),v[:,0].max(),(v[:,1]>0).sum()))
    else:
        W=list(range(30,81,2)); tot=np.zeros(len(W)); rows=[]
        for fn in sorted(glob.glob(sys.argv[2]+"/*.npz")):
            z=np.load(fn); nm=str(z["src"]).rsplit("/",1)[1].split("-")[0][:22]
            for c in z.files:
                if c=="src": continue
                s=score(np.maximum(z[c],-70),W,5)
                cnt=[]
                for i,w in enumerate(W):
                    if w not in s: cnt.append(0); continue
                    t,r,p=s[w]; h=np.flatnonzero(r>.8); n=0; last=-10**9
                    for k in h:
                        if t[k]-last>=8*w: n+=1; last=t[k]
                    cnt.append(n); tot[i]+=n
                    if 46<=w<=56 and len(t): k=int(r.argmax()); rows.append((round(float(r[k]),3),nm,c,w/100,round(t[k]/100,2),"".join(map(str,p[k].astype(int)))))
                if sum(cnt)>=5: a=np.mean([n for n,w in zip(cnt,W) if 46<=w<=56]); b=np.mean([n for n,w in zip(cnt,W) if not 44<=w<=58]); print("%-22s %s R2>0.8 per width: near half second %.1f, elsewhere %.1f; most at %.2f s (%d)"%(nm,c,a,b,W[int(np.argmax(cnt))]/100,max(cnt)))
        print("all files, windows per slot width:",dict(zip([w/100 for w in W],tot.astype(int).tolist()))); rows.sort(reverse=True); seen={}
        for r in rows:
            if seen.setdefault(r[1],0)<1: seen[r[1]]+=1; print(*r) if len(seen)<26 else 0
