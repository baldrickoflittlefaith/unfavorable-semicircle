"""2b: pitch, level and overtones of each note. python pitch.py copies.npz > pitch.txt
Pitch = strength-weighted mean frequency within 7% either side, per copy, per part of the note, and for whole multiples and half multiples of the main tone."""
import sys,numpy as np; from lib import *
NOTES=[("a",4.4,6.8,51),("b",6.9,8.3,128),("c",8.4,11.8,53),("d",11.9,14.3,311),("e",14.3,16.3,154.5),("f",16.4,18.5,91.5),("g",18.6,21.0,311.6),("h",20.9,22.7,124.6),("i",22.9,27.0,36),("j",27.0,29.8,129),("k",29.9,32.1,88)]
def cen(x,a,b,f0,w=.07,full=False):
    y=x[int(a*R):int(b*R)]*np.hanning(int(b*R)-int(a*R)); n=1<<18; P=np.abs(np.fft.rfft(y,n))**2; f=np.fft.rfftfreq(n,1/R)
    c=f0
    for _ in range(4): k=(f>c*(1-w))&(f<c*(1+w)); bg=np.median(P[(f>c/1.33)&(f<c*1.33)]); q=np.clip(P[k]-2*bg,0,None); c=(f[k]*q).sum()/max(q.sum(),1e-30); 
    return c,10*np.log10(P[k].mean()/bg),np.sqrt((q*(f[k]-c)**2).sum()/max(q.sum(),1e-30))
if __name__=="__main__":
    S,g,p=load(sys.argv[1]); M=avg(S,g,p,range(7))
    for nm,a,b,f0 in NOTES:
        c,h,w=cen(M,a,b,f0); m=(a+b)/2; each=[cen(x,a,b,c)[0] for x in S]; good=[each[i] for i in(1,3,4)]; one,two=cen(M,a,m,c)[0],cen(M,m,b,c)[0]; ct=lambda v:1200*np.log2(v/c); lv=20*np.log10(np.sqrt(2)*np.std(np.fft.irfft(np.where((np.fft.rfftfreq(int((b-a)*R),1/R)>c*.93)&(np.fft.rfftfreq(int((b-a)*R),1/R)<c*1.07),np.fft.rfft(M[int(a*R):int(a*R)+int((b-a)*R)]),0))))
        print("%s %.1f-%.1f s  %.2f Hz  height %.1f dB  width %.1f Hz  level %.1f dB of full scale | clean copies %+.0f..%+.0f cents, all copies %s | first half %+.0f, second %+.0f cents"%(nm,a,b,c,h,w,lv,min(map(ct,good)),max(map(ct,good)),[int(round(ct(v))) for v in each],ct(one),ct(two)))
        o=[]
        for r in (.5,1.25,1.5,2,2.5,3,3.5,4,5,6,7,9,11,13):
            if r*c<1700 and all(abs(r*c-z)>10 for z in(625,1250)): v,hh,_=cen(M,a,b,r*c,.035); o.append("%g: %+.0f c, %.0f dB"%(r,1200*np.log2(v/(r*c)),hh))
        print("    times the main tone (off by cents, height): "+" | ".join(o))
