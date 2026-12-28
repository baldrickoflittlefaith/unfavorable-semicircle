"""Tests 4 and 5 of CHECKS.txt. python known_test2.py HARVESTMAP > known_test2.txt"""
from vox import *; import sys; from scipy.signal import resample_poly,butter,sosfiltfilt
from fractions import Fraction
def truth(k): z=np.load(sys.argv[1]+"/avg_%s.npz"%k); return resample_poly(np.nan_to_num(z["avg"].astype(float)),5,1)
def play(t0,d): y=np.array(P5[int(t0*5000):int((t0+d)*5000)],float); return resample_poly(y,441,50)
mid0=170.; S={"first":(truth("early"),29469,(500,1500,2500,4500,8500,11500)),"second":(truth("late"),-13528832,(25100,26500,28050,29050,30500,32050)),"middle":(play(7784.1185+mid0,145),-int(mid0*44100),(13100,14500,16700,21600))}
so=butter(4,[60,2000],"band",fs=44100,output="sos"); lp=lambda v: sosfiltfilt(so,np.asarray(v,float)); G,A=7.5,30.; N=25000
K=[("VOX",0,2,1,1),("VOX, start 1 (or 5)",0,1,1,1),("VOX, start 0 (or 4)",0,0,1,1),("VOX, start 3 (or 7)",0,3,1,1),("IMA",1,2,1,1),("wrong step table",2,2,1,1),("points backwards",0,2,-1,1),("points upside down",0,2,1,-1)]
for nm,(s,B,T) in S.items():
    tab={k[0]:[] for k in K}
    for t in T:
        a=t*5000-(t>24490); y=(np.array(P5[a:a+8*N],float)-A)/G; i=t*625+B; x=lp(s[i-22050:i+N+22050])
        for k,kind,st,dr,up in K:
            z=y[::dr]*up; c,f=search(z,sig=70,B=200,kind=kind,start=st,prior=3000.); v=numbers(c,st); 
            v=v[::dr]; w=[v.mean(1),v[:,0],v[:,1]]; r=[]
            if k=="VOX":  # small error of place: found once with the mean, used for all
                q=lp(w[0]); lag=max(range(-60,61),key=lambda d:abs(np.corrcoef(q[200:-200],x[22050+d+200:22050+d+len(q)-200])[0,1]))
            for u in w: q=lp(u); r.append(np.corrcoef(q[200:-200],x[22050+lag+200:22050+lag+len(q)-200])[0,1])
            r.append(np.corrcoef(lp(w[0])[200:-200],x[2050+200:2050+len(w[0])-200])[0,1]); e=z-f; tab[k].append([np.median(abs(e))/40.96,e.std()/40.96,rough(v),*r,lag,np.mean((v==32767)|(v==-32768))])
    print(nm); 
    for k,v in tab.items(): m=np.median(v,0); print("  %-22s error %.2f / %.2f %%, roughness %.2f, with the copy: mean %+.3f, channels %+.3f %+.3f, moved by 0.45 s %+.3f | unexplained %.3f | place %s | at the largest numbers %.2f | each: %s"%(k,*m[:7],1-m[3]**2,[int(q[7]) for q in v],m[8],np.round([q[3] for q in v],3).tolist()))
    sys.stdout.flush()
# 5
for nm in ("first","second"):
    s,B,_=S[nm]; R=(range(600,12000,100) if nm=="first" else range(24600,33800,100)); th=np.percentile(s[44100:-88200],95); F=[]
    for t in R:
        a=t*5000-(t>24490); i=t*625+B; x=s[i:i+20*625]; m=x>th; m=m&np.roll(m,1)&np.roll(m,2)&np.roll(m,-1)&np.roll(m,-2); m[:3]=m[-3:]=False; F.append(np.array(P5[a:a+100000],float).reshape(-1,8)[m])
    F=np.concatenate(F); print("test 5,",nm,"%d frames; middle value of each point, %% of the way from floor to ceiling (fixed scale):"%len(F),((np.median(F,0)-A)/G/4096*100+50).round(1),"quarter points",((np.percentile(F,[25,75],axis=0)-A)/G/4096*100+50).round(1).tolist())
for k,n in ((0,"VOX"),(1,"IMA"),(2,"wrong table")): f=decode(np.tile([15,15,7,15],200),k); print("  predicted by",n,":",((f[-6:].tolist()+f[-8:-6].tolist())/np.float64(40.96)+50).round(1))
