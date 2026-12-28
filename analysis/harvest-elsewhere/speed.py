"""A2: one change of speed, 1/20 to 20 (pitch follows). python speed.py LIST PART PARTS OUT CTLDIR. Loudness by pitch, 4 rows a second; pieces last 60 s in the other video.
Row: soundtrack, side, range, piece, direction, score x root(length/60 s), place s, speed. One row per piece and direction: its best speed."""
from lib import *; import time
SP=np.exp(np.arange(-150,151)*.02); NB2=2048; T0=time.time()
def templates():
    out=[]; src=[(n,recording(n),8820,60 if n=="long" else 30) for n in ("long","early","late")]
    d=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+"one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4","-ac","1","-ar","8820","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); src.append(("control-DELOCK",d,8820,(5,40,75,110)))
    for nm,x,sr,ev in src:
        dur=len(x)/sr; ts=ev if isinstance(ev,tuple) else np.arange(0,dur-2,ev)
        for low in (0,1):
            rate=2000 if low else 8000; tail=NF/rate
            for q in SP:
                if (q>1.2) if low else (q<.4): continue
                for t in ts:
                    n=min((60+tail)*q,dur-t)
                    if n/q<15+tail or (n<(60+tail)*q*.6 and t>0): continue
                    s=x[int(t*sr):int((t+n)*sr)]; y=resample(s,next_fast_len(int(len(s)/sr/q*rate))); F=feat(power(y.astype(np.float32),rate,bool(low)))
                    if F is None or len(F)<50: continue
                    F=F[:240]; u=(F*F).sum(1)
                    if u.sum()**2/max((u*u).sum(),1e-9)/len(F)<.25: continue
                    v=len(s)/sr/(len(y)/rate); out.append((low,nm+"@%.0f"%t,v,(F/np.sqrt((F*F).sum())).astype(np.float32)))
        print(nm,len(out),"pieces, %.0f s"%(time.time()-T0),flush=True)
    return out
def blocks(F):
    n=len(F); st=np.arange(0,max(1,n-20),NB2-240); return st,np.stack([np.pad(F[s:s+NB2],((0,NB2-len(F[s:s+NB2])),(0,0))) for s in st])
if __name__=="__main__":
    import pickle; c=W+"templates.pkl"
    if os.path.exists(c): TT=pickle.load(open(c,"rb"))
    else: TT=templates(); pickle.dump(TT,open(c,"wb"))
    L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])][int(sys.argv[2])::int(sys.argv[3])]; o=open(sys.argv[4],"w"); META=[]; X={0:[],1:[]}; EN={0:[],1:[]}
    for r in L:
        z=np.load(W+"f/%s.npz"%r[0])
        for low,key in ((0,"mid"),(1,"low")):
            for c in range(int(z["use"])):
                F=feat(z[key][c]) if len(z[key][c])>=8 else None
                if F is None or not F.any(): continue
                st,B=blocks(F); X[low].append((r[0],"LR"[c],st,B))
    for low in (0,1):
        D=X[low]; ids=np.concatenate([[i]*len(d[2]) for i,d in enumerate(D)]); ST=np.concatenate([d[2] for d in D]); BB=[b for d in D for b in d[3]]; print("range",low,len(BB),"blocks",flush=True); best={}
        TL=[t for t in TT if t[0]==low]
        for g0 in range(0,len(BB),700):
            B=np.stack(BB[g0:g0+700]); st=ST[g0:g0+700]; idc=ids[g0:g0+700]; nb=len(B); FX=np.ascontiguousarray(rfft(B,axis=1).transpose(1,2,0)).astype(np.complex64)      # pitch-frequency x band x block
            c2=np.cumsum(np.pad((B*B).sum(2).astype(float),((0,0),(1,0))),1); del B
            for lo in range(0,len(TL),48):
                g=TL[lo:lo+48]; A=np.stack([np.pad(f,((0,NB2-len(f)),(0,0))) for _,_,_,t in g for f in (t,t[::-1])]); FA=rfft(A,axis=1).conj().transpose(1,0,2).astype(np.complex64); Y=np.matmul(FA,FX)     # f x pieces x blocks
                for j in range(len(g)):
                    l=len(g[j][3]); m=NB2-l+1; e=c2[:,l:]-c2[:,:-l]; w=np.sqrt(l/240)/np.sqrt(np.maximum(e,.3*l*NB*.5)); 
                    for d in (0,1):
                        s=irfft(Y[:,2*j+d].T,NB2,axis=1)[:,:m]*w; k=s.argmax(1); v=s[np.arange(nb),k]; order=np.argsort(v); vb={}
                        for i in order: vb[idc[i]]=i
                        for i0,i in vb.items():
                            q=(i0,g[j][1],d); 
                            if v[i]>best.get(q,(0,))[0]: best[q]=(float(v[i]),(st[i]+k[i])/4,g[j][2])
                if lo%960==0: print(g0,lo,"of",len(TL),"%.0f s"%(time.time()-T0),flush=True)
        for (i,nm,d),(v,p,q) in best.items(): o.write("%s\t%s\t%s\t%s\t%s\t%.4f\t%.2f\t%.4f\n"%(D[i][0],D[i][1],("mid","low")[low],nm,"fb"[d],v,p,q))
        o.flush()
    print("done %.0f s"%(time.time()-T0))
