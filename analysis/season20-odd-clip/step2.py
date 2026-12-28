"""The clip's exact place, and what comes before DELOCK's start.   python -B step2.py TMP"""
import sys, numpy as np
T=sys.argv[1]; SR=44100; Z=np.load(T+"/clips.npz"); D=np.load(T+"/D.npy").mean(1).astype(float); c=Z["cd022736"].mean(1).astype(float); P=2*SR
def ncc(D,a):
    n=len(a); N=1<<(len(D)+n).bit_length(); q=np.fft.irfft(np.fft.rfft(D,N)*np.conj(np.fft.rfft(a,N)),N)[:len(D)-n+1]; cs=np.r_[0,np.cumsum(D*D)]; return q/(np.sqrt(np.maximum(cs[n:]-cs[:-n],1e-7*n))*np.linalg.norm(a)+1e-12)
a=c[2*SR:int(3.9*SR)]; r=ncc(D[:10*SR],a); i=int(np.abs(r).argmax()); off=2*SR-i; print("part of the clip from 2.0 to 3.9 s lies at %.4f s in DELOCK, score %.4f; so DELOCK starts %d samples = %.4f s into the clip"%(i/SR,r[i],off,off/SR))
print("starts of all known slices, seconds:",end=" "); st=[]
for h in Z:
    if h=="cd022736": continue
    x=Z[h].mean(1).astype(float); q=ncc(np.pad(D,P),x); m=int(np.abs(q).argmax()); st.append((m-P)/SR)
st=sorted(st); print(" ".join("%.3f"%x for x in st)); k=np.round((np.array(st)-3.8)/5); s,b=np.polyfit(k,st,1); res=np.array(st)-(s*k+b); print("line: %.4f + %.5f n; spread %.3f s, largest %.3f; line at n=-1: %.3f, the clip: %.3f"%(b,s,res.std(),abs(res).max(),b-s,-off/SR))
print("level of the clip before the join: %.4f, after: %.4f"%(c[:off].std(),c[off:].std()))
print("t in DELOCK | clip level | DELOCK level | score | gain clip/DELOCK")
w=SR//50
for j in range(-56,26):
    u=c[off+j*w:off+(j+1)*w]; 
    if j<0: print("%.2f %.4f"%(j*.02,np.sqrt((u*u).mean())),end="; "); continue
    v=D[j*w:(j+1)*w]; print("\n%.2f  %.4f  %.4f  %.3f  %.2f"%(j*.02,np.sqrt((u*u).mean()),np.sqrt((v*v).mean()),u@v/np.sqrt((u@u)*(v@v)+1e-15),u@v/(v@v+1e-15)),end="")
print("\ngain per quarter second of the clip after the join:")
for j in range(11):
    u=c[off+j*SR//4:off+(j+1)*SR//4]; v=D[j*SR//4:j*SR//4+len(u)]; print("%.2f s gain %.2f score %.4f"%(j/4,u@v/(v@v),u@v/np.sqrt((u@u)*(v@v))))
D2=D; h1=c[:off-SR//50]; L=len(h1); 
f=lambda x:np.abs(ncc(D2,x))
for nm,x in(("before the join",h1),("before the join, backwards",h1[::-1])): r=f(x); m=int(r.argmax()); e=len(D)-L; print(nm,"best in DELOCK %.2f at %.2f; just before DELOCK's end %.2f"%(r[m],m/SR,r[max(0,e-SR//10):].max()))
W=[]
for h in Z:
    if h=="cd022736": continue
    x=Z[h].mean(1).astype(float); q=np.abs(ncc(np.pad(D,P),x)); m=int(q.argmax())-P; r=f(x[:L]); o=r[max(0,m-50):m+50].max(); r[max(0,m-SR//2):m+SR//2]=0; W.append((r.max(),o))
W=np.array(W); print("first %.2f s of the 26 known: own place %.2f-%.2f; best wrong place median %.2f, max %.2f"%(L/SR,W[:,1].min(),W[:,1].max(),np.median(W[:,0]),W[:,0].max()))
