"""Loud stretches ("words") in each sound: start and end, seconds from the clip's true edge. python3 -I events.py EDGES.npz FOLD.npz OUT.npz"""
import sys,numpy as np
m=np.load(sys.argv[1])["med"].astype(float);Z=np.load(sys.argv[2]);S=Z["S0"].copy();S[35]-=798      # 36 opens with silence, so its edge comes from its end only
H=441;n=99328//H;ev=[]
for j in range(100):
    v=m[j][S[j]:S[j]+99328];e=np.sqrt(np.convolve(v**2,np.ones(2205)/2205,"same"))[H//2::H][:n];L=e>4000;L[:3]=L[3];L[-3:]=L[-4]
    d=np.diff(np.r_[0,L.astype(int),0]);a=np.flatnonzero(d==1);b=np.flatnonzero(d==-1);r=[]
    for p,q in zip(a,b):
        if r and p-r[-1][1]<18:r[-1][1]=q
        else:r.append([p,q])
    ev.append([(p/100,q/100) for p,q in r if q-p>=8 or p==0 or q==n])
T=n/100
on=[];qu=[];lo=[]
for r in ev:
    on+=[r[k+1][0]-r[k][0] for k in range(len(r)-1) if r[k][0]>0];qu+=[r[k+1][0]-r[k][1] for k in range(len(r)-1)];lo+=[q-p for p,q in r if p>0 and q<T-.01]
print("start to next start, inside a sound: n",len(on),np.sort(np.round(on,2)).tolist());print("quiet between: n",len(qu),np.sort(np.round(qu,2)).tolist());print("loud length: n",len(lo),np.sort(np.round(lo,2)).tolist())
np.savez(sys.argv[3],ev=np.array([",".join(f"{p:.2f}-{q:.2f}" for p,q in r) for r in ev]))
