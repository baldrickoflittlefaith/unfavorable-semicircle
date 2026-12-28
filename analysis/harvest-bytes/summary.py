"""After decode_all.py: share readable, likeness with the known recordings and with the play that holds the middle, listening copy. python summary.py HARVESTMAP OUT.mp3 > summary.txt (WORK)"""
from vox import *; import sys,subprocess; from scipy.signal import resample_poly,butter,sosfiltfilt
num=np.load("num.npy",mmap_mode="r"); err=np.load("err.npy")[:,0]; ok=err<1.5; so=butter(4,[60,2000],"band",fs=44100,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float))
def truth(k): z=np.load(sys.argv[1]+"/avg_%s.npz"%k); return resample_poly(np.nan_to_num(z["avg"].astype(float)),5,1)
print("readable: %.1f%% of 35,000 s"%(100*ok.mean())); 
for nm,a,b in (("first tone recording",0,12240),("middle",12240,21660),("second",21660,33847)): print("  %s: %.1f%%"%(nm,100*ok[a:b].mean()))
P=lambda t0,t1: resample_poly(np.array(P5[int(t0*5000):int(t1*5000)],float),441,50)
pl=P(7784.1185+145,7784.1185+345); C={"first tone recording":(truth("early"),29469,(0,12240)),"second":(truth("late"),-13528832,(24600,33800)),"middle, one play at normal speed":(pl,-145*44100,(12400,21600))}
for nm,(s,B,(a,b)) in C.items():
    r=[];l=[];ch=[]
    for t in range(a,b-16,16):
        if not ok[t:t+16].all(): continue
        i=t*625+B; 
        if i<44101 or i+10000+44100>len(s): continue
        v=np.array(num[t*625:t*625+10000],float); q=lp(v.mean(1)); u=lp(s[i+1:i+10001]); r.append(np.corrcoef(q,u)[0,1]); l.append(np.corrcoef(q,lp(s[i+44001:i+54001]))[0,1]); ch.append([np.corrcoef(lp(v[:,k]),u)[0,1] for k in (0,1)]+[np.corrcoef(lp(v[:,0]),lp(v[:,1]))[0,1]])
    r=np.array(r); print("%s: %d stretches of 16 s wholly readable; likeness middle %.3f, quarter points %.3f %.3f, over 0.9 in %.0f%%; moved by 1 s: middle size %.3f; mean of all %.4f against %.4f moved; channels alone %.2f %.2f, with each other %.2f"%(nm,len(r),np.median(r),*np.percentile(r,[25,75]),100*(r>.9).mean(),np.median(np.abs(l)),r.mean(),np.mean(l),*np.median(ch,0)))
v=np.array(num[::50]); g=np.repeat(ok,625)[::50]; w=v[g[:len(v)]].astype(int); print("of the readable numbers at 32,767 or -32,768: %.2f, over 32,000 either way: %.2f; the channels differ by more than 1,000 in %.2f"%(((w==32767)|(w==-32768)).mean(),(abs(w)>32000).mean(),(abs(w[:,0]-w[:,1])>1000).mean()))
# longest readable runs, for listening: 20 s (1,411 s of HARVEST) with the most readable seconds in each part
o=[];L=1411
for nm,a,b in (("first",0,12240),("middle",12400,21500),("second",24600,33800)):
    c=np.cumsum(np.r_[0,ok]); k=max(range(a,b-L),key=lambda t:c[t+L]-c[t]); m=np.repeat(ok[k:k+L],625).astype(float); m=np.convolve(m,np.hanning(221)/np.hanning(221).sum(),"same"); x=np.array(num[k*625:(k+L)*625],float); x=(x-0)*m[:,None]; o+=[x*.35,np.zeros((22050,2))]; print("listening copy, %s: HARVEST %d:%02d:%02d on, %.1f s, %.0f%% readable, the rest silent"%(nm,k//3600,k//60%60,k%60,L/70.56,100*ok[k:k+L].mean()))
subprocess.run(["ffmpeg","-y","-nostdin","-v","error","-f","s16le","-ar","44100","-ac","2","-i","-","-b:a","112k",sys.argv[2]],input=np.concatenate(o).astype("<i2").tobytes(),check=True)
