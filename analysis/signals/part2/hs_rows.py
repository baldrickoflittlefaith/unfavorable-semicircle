import sys,numpy as np   # envelopes.py lies in the same folder
from envelopes import *
t,x=get(sys.argv[1],16)
Fh=np.array([70.14,114.13,185.68,302.27,491.63]); k=np.arange(5); c=np.polyfit(k,np.log(Fh),1,w=[1,1,2,2,3]); r=np.exp(c[0]);b=np.exp(c[1]); print("ratio %.5f base %.3f"%(r,b),(b*r**k).round(2), "below",(b*r**np.arange(-6.,0)).round(2),"above",(b*r**np.arange(5.,14)).round(1))
Ph=np.radians([333,87,196,246,162])
# common start time?
T=np.arange(-.3,.3,.0001); 
for nm,q in(("sine",-90),("cos",0)):
    e=np.array([np.abs(np.angle(np.exp(1j*(Ph+2*np.pi*Fh*u-np.radians(q))))).max() for u in T]); print(nm,"best common start",T[e.argmin()].round(4),np.degrees(e.min()).round(1))
def phases(F,rounds=15):
    s,p,K,_=solve(t,x,F,np.zeros(len(F)),.012,.1,quad=0,pos=False); n=len(F); c=s[:n]+1j*s[n:]; P=np.angle((c*abs(c)).sum(1))
    for i in range(rounds):
        s,p,K,_=solve(t,x,F,P,.012,.1,quad=.05,pos=False); c=s[:n]+1j*s[n:]
        for j in range(n):
            if (c[j].real*abs(c[j])).sum()<0: P[j]+=np.pi; c[j]*=-1
        P=P+.8*np.angle((c*abs(c)).sum(1))
    return P%(2*np.pi),s,p
for lo,hi in((-4,5),(-5,5),(-6,5),(-4,6),(-4,7),(-4,9)):
    F=b*r**np.arange(float(lo),hi); P,s,p=phases(F); print(lo,hi,F.round(1),"phases",np.degrees(P).round(),"held %.4f fit %.4f"%held(t,x,F,P,.01,.05),flush=True)
    if (lo,hi)==(-4,5): 
        s,p,K,(h,l)=solve(t,x,F,P,.01,.05); e=(np.clip(p,l,h)-x)**2; n=int(.04*44100/16); print("rms error per 40 ms",[round(float(np.sqrt(e[i:i+n].mean())),2) for i in range(0,len(e)-n,n)])
        for q in range(len(F)): print("%6.1f"%F[q]," ".join("%2d"%round(10*v) for v in s[q]))
