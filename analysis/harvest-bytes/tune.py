import sys; from vox import *
from scipy.signal import resample_poly,butter,sosfiltfilt
def truth(k): z=np.load("%s/avg_%s.npz"%(sys.argv[1],k)); return resample_poly(np.nan_to_num(z["avg"].astype(float)),5,1)
so=butter(4,[60,2000],"band",fs=44100,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float)); E=(truth("early"),29469); L_=(truth("late"),-13528832); N=5000
for t in (900,4900,8900,25500,28900,31800):
    s,B=E if t<12000 else L_; a=t*5000-(t>24490); z=(np.array(P5[a:a+8*N],float)-30)/7.5; i=t*625+B; x=lp(s[i-22050:i+N+22050])[22051:22051+N]; o=[]
    for sig,B_ in ((70,64),(110,64),(110,200)):
      for pr in (3000,10000,30000):
        c,f=search(z,sig=sig,B=B_,start=2,prior=pr); v=numbers(c,2); q=lp(v.mean(1)); o.append("%.3f"%np.corrcoef(q[200:-200],x[200:len(q)-200])[0,1])
      o.append("|")
    print(t,*o,flush=True)
