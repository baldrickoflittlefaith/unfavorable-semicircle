"""Test 6 of CHECKS.txt: heights of the point after a 32,767. python levels.py > levels.txt  (WORK) -> levels.npz for the figure"""
from vox import *; O={}
for nm,R in (("first recording",range(600,12000,20)),("middle",range(12600,21600,20)),("second recording",range(24600,33800,20))):
    H=[];fl=[];ce=[]
    for t in R:
        a=t*5000-(t>24490); y=np.array(P5[a:a+100000],float); F=np.roll(y,-2)[:99992].reshape(-1,8)
        for q in (F,np.roll(np.r_[y[6:],y[:6]],0)[:99992].reshape(-1,8)):   # either channel
            m=(q[:,0]<-14300)&(q[:,1]<-14300)&(q[:,3]<-14300)&(abs(q[:,2]-6500)<900)
            if m.mean()<.02 or q[m,2].std()>450: continue      # quiet stretches only: the peak itself is steady (330 at first, see CHECKS)
            H.append(q[m,4]); fl.append(np.median(q[m,3])); s=y[(y>14600)&(y<16200)]; ce.append(np.median(s) if len(s)>200 else np.nan)
    f,c=np.median(fl),np.nanmedian(ce); h=(np.concatenate(H)-f)/(c-f)*100; n=lambda L: np.mean([np.mean(abs(h-x)<1.5) for x in L]); k=2*np.arange(8)+1
    V=1552*k/8/40.96; I=32767*k/8/655.36; r=lambda L: n(L)/n((L[1:]+L[:-1])/2); g=np.linspace(3,14,2201); s=[n(x*k) for x in g]; b=g[int(np.argmax(s))]
    print(nm,"%d points; floor %.0f, ceiling %.0f; at the VOX heights %.1f times as many as halfway between, at the IMA heights %.1f; best spacing of all from 3 to 14%%: %.2f (VOX %.2f, IMA %.2f)"%(len(h),f,c,r(V),r(I),b,V[0],I[0])); O[nm]=h
np.savez("levels.npz",**{k.replace(" ","_"):v for k,v in O.items()})
print("tops of the heap of heights over 7% (smoothed over 1.5%):")
for k,h in O.items():
    c,e=np.histogram(h,np.arange(-3,90,.1)); c=np.convolve(c,np.hanning(17),"same"); x=(e[1:]+e[:-1])/2; t=[x[i] for i in range(30,len(c)-30) if c[i]==c[i-30:i+31].max() and 7<x[i]<76 and c[i]>c.max()*1e-4]; q=np.polyfit(np.arange(len(t)),t,1); print("  %s:"%k,np.round(t,1).tolist(),"spacing %.2f%% (VOX 9.47, IMA 12.50)"%q[0])
