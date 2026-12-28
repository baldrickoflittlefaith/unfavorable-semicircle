# noise clips (loudest 1.5 s) vs a long file played v times faster. args ROOT shard n regex vlo vhi step
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); A=pickle.load(open(S+"/clips.pkl","rb"))[0]; O["4d5ae083"]=("mislabelled 3",[15],23,"",A[[k for k in A if k.startswith("4d5ae083")][0]])
sh,ns,rx,lo,hi,st=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],*map(float,sys.argv[5:8]); sr=4000
K=[k for k,v in O.items() if not {20,26}&set(v[1]) and v[4].std()>1e-4 and v[0]!="nameless"]; X=[]
for k in K:
    c=resamp(O[k][4][:19*16000],16000,sr); w=int(1.5*sr); e=np.cumsum(np.r_[0,c**2]); i=int((e[w:]-e[:-w]).argmax()); X.append(c[i:i+w])
o,ch,p=[l.rstrip("\n").split("\t") for l in open(R+"/files.tsv") if rx in l][0]; ch=int(ch); x=np.fromfile(o,np.int16).reshape(-1,ch).astype(float); out=[]
import subprocess
if rx=="LOCK-P5": pass
pad=1<<int(np.ceil(np.log2(len(x)))); chs=range(ch if ch==2 and abs(x[:,0]-x[:,1]).max()>2 else 1); FX=[np.fft.rfft(x[:,c],pad) for c in chs]
for v in np.exp(np.arange(np.log(lo),np.log(hi),st))[sh::ns]:
    n=int(pad/v/2)*2; m=min(n//2,pad//2); N=1<<int(np.ceil(np.log2(n+w))); 
    FC=[np.fft.rfft(t,N) for t in X]
    for c in chs:
        G=np.zeros(n//2+1,complex); G[:m]=FX[c][:m]; y=np.fft.irfft(G,n)[:int(len(x)/v)]
        for wh in(0,1):
            C=Chunk(y,N,sr,(60,1900),wh,max(len(y)-w//2,1))
            for j,F in enumerate(FC): q=C.ncc(F,w); i=int(q.argmax()); out.append((j,c,wh,v,i/sr*v,q[i]))
np.save(R+f"/ls_{rx}_{lo:g}_{sh}.npy",np.array(out)); pickle.dump(K,open(R+"/ls_keys.pkl","wb")); print(rx,lo,hi,sh,len(out))
