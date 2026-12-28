"""Does a steady tone inside RELOCK's sound stand still during the silences?  And the bands of the restored sound.  python -B tone.py WORK RELOCK.webm"""
import sys
from across import *
W,f=sys.argv[1:3]; R=load(f); kept=np.load(W+"/kept.npy"); n=590
def seg(a,b): i=(np.array([a,b])*SR/(P-G)).astype(int); return kept[i[0]:i[1]]
near=lambda v,c,m:np.abs((v-c+m/2)%m-m/2)<=8
for c in (0,1):
    for a,b in ((584,593),(650,661),(675,687),(1141,1149)):
        k=seg(a,b); s=np.round(E0+k*P+5).astype(int); x=R[s[:,None]+np.arange(n),c]*np.hanning(n); t=np.arange(n)-n/2; fr=np.arange(680,712,.25); f0=fr[(np.abs(x@np.exp(-2j*np.pi*np.outer(t,fr)/SR))**2).sum(0).argmax()]; z=x@np.exp(-2j*np.pi*t*f0/SR); m=SR/f0; o=[]
        for st,ex in ((1,G),(2,G+P)):
            j=np.flatnonzero(np.diff(k)==st); d=s[j+1]-s[j]; v=(-np.angle(z[j+1]*np.conj(z[j])*np.exp(-2j*np.pi*f0*d/SR))/2/np.pi*m)%m; mid=(np.angle(np.exp(2j*np.pi*v/m).mean())/2/np.pi*m)%m
            o.append("%s n %d: stood still %.2f, ran on %.2f, middle %.1f (stood still = %.1f)"%("cuts" if st==1 else "silent periods",len(j),near(v,ex,m).mean(),near(v,0,m).mean(),mid,ex%m))
        print("side %d, %d-%d s restored, tone %.2f Hz | "%(c,a,b,f0)+" | ".join(o))
fr=np.arange(200,1200,.5); w=np.exp(-2j*np.pi*np.outer(np.arange(n)-n/2,fr)/SR)
def peak(c,a,b,lo,hi):
    k=seg(a,b); s=np.round(E0+k*P+5).astype(int); x=R[s[:,None]+np.arange(n),c]; A=(np.abs(((x-x.mean(1,keepdims=True))*np.hanning(n))@w)**2).mean(0); m=(fr>=lo)&(fr<=hi); i=np.flatnonzero(m)[A[m].argmax()]; q=np.polyfit(fr[i-30:i+31]-fr[i],np.log(A[i-30:i+31]),2); return fr[i]-q[1]/2/q[0]
for nm,mult,lo,hi,T in (("1/8",8,310,385,((584,593),(650,661),(1141,1149))),("1/4",4,655,730,((584,593),(650,661),(675,687),(1141,1149))),("1/3",3,890,955,((596,640),(1155,1186))),("3/8",8/3,1005,1075,((584,593),(650,661),(1141,1149)))):
    v=[peak(c,a,b,lo,hi)*mult for c in (0,1) for a,b in T]; print("band at %s of the rate: rate %.1f, spread %.1f, from"%(nm,np.mean(v),np.std(v)),np.round(v,1).tolist())
