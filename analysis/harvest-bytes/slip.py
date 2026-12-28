"""The jump at 6:48: how many points are missing, and where? python slip.py HARVESTMAP > slip.txt (WORK)"""
from vox import *; import sys; from scipy.signal import resample_poly,butter,sosfiltfilt
z=np.load(sys.argv[1]+"/avg_late.npz"); s=resample_poly(np.nan_to_num(z["avg"].astype(float)),5,1); BASE=-13528832; so=butter(4,[60,2000],"band",fs=44100,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float))
def dec(a,n,st): zz=(np.array(P5[a:a+n],float)-30)/7.5; c,f=search(zz,sig=110,B=100,start=st,prior=10000.); return numbers(c,st).mean(1),zz-f
def lag(t,o):    # place of the copy at second t, for frames 8n+2+o
    v,_=dec(t*5000+o,8*625*24,2); q=lp(v)[100:-100]; i=t*625+BASE; r=[]
    for d in range(-9000,400): u=S_[i+100+d:i+100+d+len(q)]; r.append(u@q/np.sqrt((u@u)*(q@q))) if len(u)==len(q) and i+100+d>=0 else r.append(0)
    k=int(np.argmax(np.abs(r))); return k-9000,r[k]
S_=lp(s); A=[];B=[]
for t in (23700,23800,23900,24000,24050,24100): x=lag(t,0); A.append(x); print("before the jump, %d s: copy at %d (likeness %.2f)"%(t,*x),flush=True)
for t in (24600,24700,24800,24900,25100,25300): x=lag(t,-1); B.append(x); print("after it, %d s: copy at %d (likeness %.2f)"%(t,*x),flush=True)
a=np.median([x[0] for x in A if abs(x[1])>.3]); b=np.median([x[0] for x in B if abs(x[1])>.3]); K=b-a; print("frames missing %.0f, points missing 8 x %.0f + 1 = %.0f = %.4f s of HARVEST = %.1f bytes"%(K,K,8*K+1,(8*K+1)/5000,(8*K+1)/2))
for t in range(24470,24500):
    e=[np.std(np.array([1,1])*0)]; y=np.array(P5[t*5000:t*5000+5000],float); m=(y[1:-1]>5600)&(y[1:-1]<7400)&(y[:-2]<-14000)&(y[2:]<-14000); c=np.bincount((np.flatnonzero(m)+1)%4,minlength=4); print(t,"lone peaks by place in 4:",c.tolist(),"loudness %.0f"%y.std())
