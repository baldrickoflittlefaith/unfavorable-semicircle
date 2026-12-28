"""Step 5, addition. python -B relock2.py"""
import lib, relock; from relock import *; from scipy.signal import welch
def point(tag,x):
    for a,b in ((70,165),(440,490),(820,870)):
        f,s=welch(x[a*SR:b*SR],SR,nperseg=4096); s=10*np.log10(s+1e-20); m=(f>400)&(f<1100); d=s-np.polyval(np.polyfit(f[m],s[m],1),f); print("   ",tag,a,b,"s: 3 dB under the line at %.0f Hz, 10 dB at %.0f"%tuple(f[(f>1100)&(d<-t)][0] for t in (3,10)))
r=stream(RS,0,1240,True)[:,0].copy(); run("RELOCK, silences taken out, left",r); point("taken out",r)
c=cut(r); run("the same, cut again by us",c); point("cut again",c)
p=stream(rel,0,1640)[:,0]; run("as posted",p); point("as posted",p)
