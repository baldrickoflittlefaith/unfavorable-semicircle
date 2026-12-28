"""1l: first channel, one start for each video: title as number 1 to 60, letter as another.  Use: python3 -B title_letter.py LIBRARY VIDEOS > title_letter.txt"""
import sys,ctypes; sys.path.insert(0,"analysis/mnat-round3"); from net import *; AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A,B,_=coefs(60); so=ctypes.CDLL(sys.argv[1]); P=np.ctypeslib.ndpointer; so.score.argtypes=[ctypes.c_int,ctypes.c_int,P(np.int64),P(np.int64),P(np.int64),P(np.int64),ctypes.c_int,ctypes.c_int64,P(np.float64),P(np.float64)]
z=np.load("analysis/layout/tab.npz"); w=np.array([AL.find(c) if len(c)==1 else -1 for c in z["ch"]]); s=z["season"]; ok=(w>=0)&(z["num"]>=0)&(z["num"]<10**6)&np.isin(s,(3,4,5,8,11,13,14,16))|((s==7)&(np.cumsum(s==7)>270)&(w>=0)); g=np.random.default_rng(1); i=np.sort(g.permutation(np.flatnonzero(ok))[:int(sys.argv[2])]); print(len(i),"videos of seasons with 36 characters")
def sc(t,x,kt): T,V=np.zeros(60),np.zeros(60); so.score(len(t),36,t.astype(np.int64),x.astype(np.int64),A.copy(),B.copy(),kt,pow(int(A[kt]),-1,M),T,V); Z=T/np.sqrt(V+1e-9); Z[kt]=0; return Z
t,x=z["num"][i],w[i].copy(); r=[run(int(v),9) for v in g.integers(0,M,len(i))]; f=np.arange(len(i))%5==0; tp=t.copy(); xp=x.copy(); tp[f]=np.array([int(a[2]*1000000//M) for a in r])[f]; xp[f]=np.array([int(a[7]*36//M) for a in r])[f]; Z=sc(tp,xp,2); print("planted, 1 in 5, title 3rd and letter 8th: highest at",int(Z.argmax())+1,round(float(Z.max()),1),flush=True)
o=[]
for k in range(60): Z=sc(t,x,k); o+=[(round(float(v),1),k+1,j+1) for j,v in enumerate(Z)]
o.sort(reverse=True); print("real: 3,540 orders, highest (standard errors, title at, letter at):",o[:4])
