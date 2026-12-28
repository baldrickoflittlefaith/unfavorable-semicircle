"""2c: starts and ends. python times.py copies.npz > times.txt   Strength within 8% of the note's pitch in 0.25 s steps of 0.02 s; a start is where it crosses half-way (in dB) between the note and what is there without it."""
import sys,numpy as np; from lib import *; from pitch import NOTES; from pits import PIT
S,g,p=load(sys.argv[1])
def env(x,c,ov=()):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); k=(abs(f/c-1)<.08); z=np.fft.ifft(np.r_[F*k*2,np.zeros(len(x)-len(F))]); w=np.hanning(int((.6 if c<60 else .4)*R)); e=np.convolve(np.abs(z)**2,w/w.sum(),"same"); return 10*np.log10(e[::88]+1e-12)
def edges(x,n,a,b):
    e=env(x,PIT[n]); t=np.arange(len(e))*88/R; top=np.median(e[(t>a+.2)&(t<b-.2)]); bg=np.median(e[((t>3.6)&(t<a-.5))|((t>b+.5)&(t<32))]); h=(top+bg)/2; m=np.searchsorted(t,(a+b)/2); i=m
    while i>0 and (e[i]>h or e[max(0,i-20):i].max()>h): i-=1       # dips under 0.2 s are bridged
    j=m
    while j<len(e)-1 and (e[j]>h or e[j:j+20].max()>h): j+=1
    return t[i],t[j]
sets=[("all",range(7)),("A",[0,1,5]),("B",[2,3,4,6])]+[("copy%d"%(i+1),[i]) for i in range(7)]
for n,a,b,_ in NOTES: print(n,"%.1f Hz "%PIT[n]+"  ".join("%s %.2f-%.2f"%((nm,)+edges(avg(S,g,p,ix),n,a,b)) for nm,ix in sets))
