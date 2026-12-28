"""The 1.1 s that DELOCK lacks, against all long soundtracks at normal speed (4 kHz, 100-1900 Hz), with the first 1.1 s of six known slices as luck.
Also: what the older search (kept/speech/out) gave for the whole clip.   python -B step4.py TMP PCM_LIST"""
import sys, os, glob, numpy as np
from scipy.signal import butter, sosfiltfilt, resample_poly
from scipy.fft import rfft, irfft
T,LST=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); SR=4000; Z=np.load(T+"/clips.npz"); so=butter(4,(100,1900),"band",fs=SR,output="sos")
old=[]
for f in glob.glob(H+"/../hunt/kept/speech/out/*.npz"):
    z=np.load(f,allow_pickle=True)
    if "cl" not in z.files or not len(z["cl"]): continue
    j=list(z["ck"]).index("cd022736"+"") if "cd022736" in list(z["ck"]) else [i for i,k in enumerate(z["ck"]) if str(k).startswith("cd022736")][0]
    q=z["cl"]; q=q[(q[:,0]==0)&(q[:,3]==j)]
    if len(q): b=q[q[:,4].argmax()]; old.append((b[4],os.path.basename(f)[:-4],b[2]))
old.sort(reverse=True); print("older whole-clip search, plain waves,",len(old),"files; best:",[(round(float(a),2),n,round(float(t),1)) for a,n,t in old[:5]])
K=["cd022736","0bc3ff03","56684d9a","8885030d","fd50872b","c9a90b31","2fab3be4"]; n=int(1.11*SR); C=[sosfiltfilt(so,resample_poly(Z[h].mean(1).astype(float),40,441))[:n] for h in K]; C=[c/np.linalg.norm(c) for c in C]; C=C+[C[0][::-1]]; K=K+["odd-backwards"]
N=1<<19; F=[np.conj(rfft(c,N)) for c in C]; res=[]
for l in open(LST):
    o,ch,p=l.rstrip("\n").split("\t"); ch=int(ch); x=np.memmap(o,np.int16,"r"); x=x[:len(x)//ch*ch].reshape(-1,ch); same=ch==1 or np.abs(x[:400000,0].astype(int)-x[:400000,1]).max()<=2; best=[(0,0,"")]*len(C)
    for s in range(0,max(1,len(x)-n),N-n):
        b=np.array(x[s:s+N],float)
        for c in "M" if same else "LRS":
            a=b[:,0] if c in "ML" else b[:,1] if c=="R" else b.mean(1)
            if a.std()<1 or len(a)<200: continue
            a=sosfiltfilt(so,a); cs=np.r_[0,np.cumsum(a*a)]; e=np.sqrt(np.maximum(cs[n:]-cs[:-n],n*4.)); X=rfft(a,N)
            for j,f in enumerate(F):
                q=np.abs(irfft(X*f,N)[:len(e)])/e; i=int(q.argmax())
                if q[i]>best[j][0]: best[j]=(q[i],(s+i)/SR,c)
    res.append((os.path.basename(p),best)); print(os.path.basename(p)[:28]," ".join("%s %.2f@%.1f"%(k[:4],b[0],b[1]) for k,b in zip(K,best)),flush=True)
print("DELOCK is the control and is left out below")
for j,k in enumerate(K): r=sorted(((b[j][0],nm,b[j][1]) for nm,b in res if "DELOCK" not in nm),reverse=True); print(k,"best over all other files:",[(round(float(a),2),nm[:20],round(t,1)) for a,nm,t in r[:3]])
print("files where the odd piece beats all six known:",[(nm,round(float(b[0][0]),2)) for nm,b in res if b[0][0]>max(q[0] for q in b[1:7])])
