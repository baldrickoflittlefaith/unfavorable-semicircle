"""Test 7 of CHECKS.txt. python middle_test.py > middle_test.txt  (WORK, after decode_all.py)"""
from vox import *; from scipy.signal import resample_poly,butter,sosfiltfilt
num=np.load("num.npy",mmap_mode="r"); ok=np.load("err.npy")[:,0]<1.5; so=butter(4,[60,2000],"band",fs=5000,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float))
g=np.array(num[170*44100:315*44100],float); g=resample_poly(g,50,441,axis=0); L=170     # the read middle at 5,000 a second, both channels
g*=(np.repeat(ok,625)[170*44100:315*44100][(np.arange(len(g))*8.82).astype(int)])[:,None]; allok=lambda s: ok[int(s*70.56):int((s+1)*70.56)+1].mean()>=.7
for st,a,b in ((7784.1185,174,311),(10369.574,174,184),(11179.941,180,292),(4331.619,185,265)):
    t0=st+a-2; n=int((b-a+4)*5000); i=int(round(t0*5000)); i-=(i-2)%8; z=(np.array(P5[i:i+n],float)-30)/7.5; c,f=search(z,sig=110,B=64,start=0,prior=0.); rest=z-f; raw=z; R=[];M=[];W=[];X=[]
    r_=lp(np.clip(rest,-400,400)); w_=lp(raw)
    for s in np.arange(a,b-1,1.):
        if not allok(s): continue
        q=lp(g[int((s-L)*5000)-500:int((s-L)*5000)+5500].mean(1))[500:5500]; k=int(round((st+s)*5000))-i
        if q.std()<1: continue
        cc=lambda u,o,w=3: max((np.corrcoef(q,u[k+o+d:k+o+d+5000])[0,1] for d in range(-w,w+1)),key=abs) if 0<=k+o-w and k+o+w+5000<=len(u) else np.nan
        R.append(cc(r_,0)); W.append(cc(w_,0)); M+= [cc(r_,o) for o in (-15000,-10000,-5000,5000,10000,15000)]
    if not len(R): print('play from',st,': no piece'); continue
    R=np.array(R); M=np.array(M); print("play from %.1f s, %d to %d s of the recording: %d pieces; likeness with the rest: average %.3f, middle %.3f, best %.3f; with the untouched sound %.3f; moved by 1 to 3 s: average %.3f, largest %.3f"%(st,a,b,len(R),np.nanmean(R),np.nanmedian(R),np.nanmax(R) if len(R) else 0,np.nanmean(W),np.nanmean(M),np.nanmax(abs(M))),flush=True)
