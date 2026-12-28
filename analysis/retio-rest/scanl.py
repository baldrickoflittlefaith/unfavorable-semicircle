"""scanl.py HERE SOUND.npy RECORD LONG T0 T1 Q : first search for pieces with the stretch free (replaced by saws.py)"""
import sys; sys.path.insert(0,sys.argv[1]); from scanp import *
def ex(t,C,q,L,P,dl,phases=16,w=9):
    x0=t%P; r=[]
    for ph in range(phases):
        x=(x0-ph*P/phases)%P; i=np.round((x*(q-1/L)-t*dl)*1000/SR+D).astype(int); o=(i>25)&(i<2*D-25); K=np.flatnonzero(o); r.append([C[K,i[o]+e].mean() for e in range(-24,25,3)])
    r=np.array(r); v=np.stack([np.convolve(z,np.ones(3)/3,"valid") for z in r]); E=v-v.mean(0); return E.max()
b=read(sys.argv[3]); a=np.load(sys.argv[2]).astype(float); b=shift(b,3810.67,0,len(a)); L=float(sys.argv[4]); t0,t1=float(sys.argv[5]),float(sys.argv[6])
for q in [float(v) for v in sys.argv[7:]]:
    t,C=cmap(a,b,q,L,t0,t1); g=np.isfinite(C[:,0]); t,C=t[g],C[g]; 
    # drift of the plain ridge
    m=[np.nanmean(C[(t>=u)&(t<u+20*SR)],0) for u in np.arange(t0*SR,t1*SR-19*SR,20*SR)]; print(q,"ridge place by 20 s:",[int(np.convolve(x-np.convolve(x,np.ones(61)/61,"same"),np.ones(9)/9,"same")[35:-35].argmax()+35-D) for x in m])
    res=[]
    for dL in np.arange(-.0006,.00061,.0002):
        for P in np.r_[np.arange(1848,1859,.5),np.arange(3516,3546,1)]: res.append((ex(t,C,q,L,P,-dL),L+dL,P))
    v=np.array(res); 
    for lo,hi in((1840,1870),(3500,3560)):
        w=v[(v[:,2]>lo)&(v[:,2]<hi)]; z=(w[:,0]-np.median(w[:,0]))/(1.48*np.median(abs(w[:,0]-np.median(w[:,0])))); o=np.argsort(-z)[:6]; print("  ",[(round(w[i,1],4),w[i,2],round(z[i],1)) for i in o])
