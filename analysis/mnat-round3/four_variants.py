"""1b and 1l again with the four overflow variants.  Use: python3 -B four_variants.py FOLDER_WITH_AB0-3 T1B_LIBRARY TITLE_LETTER_LIBRARY VIDEOS_1B VIDEOS_1L > four_variants.txt"""
import sys,ctypes; sys.path.insert(0,"analysis/mnat-round3"); from net import *; K=60; P=np.ctypeslib.ndpointer; I8=P(np.int64); F8=P(np.float64); AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
V4=[np.loadtxt(f"{sys.argv[1]}/AB{i}.txt",dtype=np.int64)[:K] for i in range(4)]; V4=[(v[:,0].copy(),v[:,1].copy()) for v in V4]; g=np.random.default_rng(1)
sh=np.zeros(5,int)
for s in g.integers(0,M,1000): r=run(int(s),K); e=[int(all(min((a*int(s)+b-x)%M,(x-a*int(s)-b)%M)<=1 for a,b,x in zip(A.tolist(),B.tolist(),r.tolist()))) for A,B in V4]; sh[e.index(1) if 1 in e else 4]+=1
print("share of 1,000 random starts by variant 0 to 3, none:",sh.tolist(),flush=True)
so=ctypes.CDLL(sys.argv[2]); so.score.argtypes=[ctypes.c_int]+[I8]*5+[ctypes.c_int,ctypes.c_int64,F8,F8]; tl=ctypes.CDLL(sys.argv[3]); tl.score.argtypes=[ctypes.c_int]*2+[I8]*4+[ctypes.c_int,ctypes.c_int64,F8,F8]
def one(n,x,y,kt,v): A,B=V4[v]; T=np.zeros((K,K)); V=np.zeros((K,K)); so.score(len(n),n,x,y,A,B,kt,pow(int(A[kt]),-1,M),T,V); m=M/1e6/2500; Z=(T-len(n)*m)/np.sqrt(np.maximum(V-T*T/len(n),len(n)*m*.5)); Z[np.eye(K,dtype=bool)]=0; return Z
def let(n,x,kt,v): A,B=V4[v]; T,V=np.zeros(K),np.zeros(K); tl.score(len(n),36,n,x,A,B,kt,pow(int(A[kt]),-1,M),T,V); Z=T/np.sqrt(V+1e-9); Z[kt]=0; return Z
def top(L,n=3): return sorted(L,reverse=True)[:n]
z=np.load("analysis/layout/tab.npz"); ok=(z["season"]<26)&(z["depth"]>12)&(z["num"]>=0)&(z["num"]<10**6); i=np.sort(g.permutation(np.flatnonzero(ok))[:int(sys.argv[4])]); n,x,y=(z[k][i].astype(np.int64) for k in ("num","dx","dy"))
w=np.array([AL.find(c) if len(c)==1 else -1 for c in z["ch"]]); s=z["season"]; okl=(w>=0)&(z["num"]>=0)&(z["num"]<10**6)&(np.isin(s,(3,4,5,8,11,13,14,16))|((s==7)&(np.cumsum(s==7)>270))); j=np.sort(g.permutation(np.flatnonzero(okl))[:int(sys.argv[5])]); nl,xl=z["num"][j].astype(np.int64),w[j].astype(np.int64)
f=lambda r,k,q:int(r[k])*q//M
for d in (10,5,2):
    a,b,c=n.copy(),x.copy(),y.copy()
    for q in range(0,len(a),d): r=run(int(g.integers(0,M)),8); a[q],b[q],c[q]=f(r,2,10**6),f(r,4,50),f(r,5,50)
    print("1b planted 1 in",d,": title 3rd, column 5th, row 6th:",top([(round(float(Z.max()),1),"column",int(Z.argmax())//K+1,"row",int(Z.argmax())%K+1,"variant",v) for v in range(4) for Z in [one(a,b,c,2,v)]],4),flush=True)
    a,b=nl.copy(),xl.copy()
    for q in range(0,len(a),d): r=run(int(g.integers(0,M)),9); a[q],b[q]=f(r,2,10**6),f(r,7,36)
    print("1l planted 1 in",d,": title 3rd, letter 8th:",top([(round(float(Z.max()),1),"letter",int(Z.argmax())+1,"variant",v) for v in range(4) for Z in [let(a,b,2,v)]],4),flush=True)
L=[]
for v in range(4):
    for k in range(K): L+=[(round(float(q),1),"title",k+1,"letter",m+1,"variant",v) for m,q in enumerate(let(nl,xl,k,v))]
print("1l real:",len(nl),"videos,",len(L),"orders, highest",top(L),flush=True)
L=[]
for v in range(4):
    for k in range(K): Z=one(n,x,y,k,v); L.append((round(float(Z.max()),1),"title",k+1,"column",int(Z.argmax())//K+1,"row",int(Z.argmax())%K+1,"variant",v))
print("1b real:",len(n),"videos,",4*K*K*(K-1),"orders, highest",top(L))
