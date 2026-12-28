"""long.py ROOT shard n: every long file x every channel: 36 characters at speed 1 (raw+whitened) + every distinct original-series noise clip at speed 1.
saves out/<name>.npz: ch (peaks: white,chan,t,char,score,runner-up), mx (per-chunk maxima per template, white, chan, t0), cl (per-chunk clip maxima)"""
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
sr=4000; N=1<<18; T=templates(sr); TL=[len(t) for t in T]; TF=[np.fft.rfft(t,N) for t in T]
O=pickle.load(open(R+"/nonchar.pkl","rb")); CK=[k for k,v in O.items() if 20 not in v[1] and 26 not in v[1] and v[4].std()>1e-4]+["cd022736"]; CX=[resamp(O[k][4][:int(12*16000)],16000,sr) for k in CK]; CX=[c[:min(len(c),int(np.flatnonzero(abs(c)>1e-3).max())+1)] for c in CX]; CF=[np.fft.rfft(c,N) for c in CX]
L=[l.rstrip("\n").split("\t") for l in open(R+"/files.tsv")][int(sys.argv[2])::int(sys.argv[3])]; step=N-12*sr
for o,ch,p in L:
    nm=os.path.basename(o)[:-4]; dst=R+"/out/"+nm+".npz"
    if os.path.exists(dst): continue
    ch=int(ch); x=np.memmap(o,np.int16,"r"); x=x[:len(x)//ch*ch].reshape(-1,ch); n=len(x)
    same=ch==2 and all(abs(x[i:i+40000,0].astype(int)-x[i:i+40000,1]).max()<=2 for i in range(0,n,40000)); P=[];MX=[];CL=[]
    for st in range(0,max(n-sr//2,1),step):
        v=np.array(x[st:st+N],float); keep=min(step,max(len(v)-sr//5,1))
        for c in ("M" if ch==1 or same else "LRD"):
            a=v[:,0] if c in "ML" else v[:,1] if c=="R" else v[:,0]-v[:,1]
            if a.std()<.3: continue
            for w in(0,1):
                C=Chunk(a,N,sr,(90,1700),w,keep); M=np.array([C.ncc(F,l) for F,l in zip(TF,TL)],np.float32); MX.append([w,"MLRD".index(c),st/sr,*M.max(1)])
                b=M.max(0); th=.2 if w else .5
                for _ in range(60):
                    i=int(b.argmax()); 
                    if b[i]<th: break
                    k=int(M[:,i].argmax()); lo=max(0,i-600); z=M[:,lo:i+600].max(1); z[k]=0; P.append((w,"MLRD".index(c),(st+i)/sr,k,M[k,i],z.max())); b[lo:i+600]=0
                C=Chunk(a,N,sr,(90,1900),w,keep)
                for j,(F,cx) in enumerate(zip(CF,CX)): q=C.ncc(F,len(cx)); i=int(q.argmax()); CL.append((w,"MLRD".index(c),(st+i)/sr,j,q[i]))
    np.savez(dst,ch=np.array(P,np.float32).reshape(-1,6),mx=np.array(MX,np.float32),cl=np.array(CL).reshape(-1,5),ck=CK); print(nm,round(n/sr),len(P),flush=True)
