"""The two best matches again, by a third program: wave against wave, nothing but a plain resampling, a low-pass and a correlation.   AU=folder of .npy  python -B coordinator_check.py
For each: likeness at the stated place and speed; the best anywhere else in the soundtrack (more than 0.5 s away); the best with the sample played backwards."""
import os,csv,numpy as np
from scipy.signal import butter,sosfiltfilt,fftconvolve
A=os.environ["AU"]; R=list(csv.DictReader(open(os.path.dirname(os.path.abspath(__file__))+"/matches.tsv"),delimiter="\t"))
for br in ("BR13","BR32"):
    q=max((r for r in R if r["soundtrack"].startswith(br) and r["kind"]=="FILE" and (br=="BR13" or r["reference"].startswith("BE15"))),key=lambda r:float(r["likeness"]))
    n=q["soundtrack"]; k,t0=q["reference"].split(); sp=float(q["speed"]); L=float(q["length"]); T=float(q["time"]); s0=float(t0)+float(q["ref_start"])
    lp=butter(4,(80,1500),"band",fs=44100,output="sos"); y=sosfiltfilt(lp,np.load(f"{A}/{n[:-1]}.npy",mmap_mode="r")[:, "LR".index(n[-1])].astype(float))[::5]
    src=np.load(f"{A}/{k[:-1]}.npy",mmap_mode="r")[:, "LR".index(k[-1])]; i=int((s0-.2)*44100); x=src[max(i,0):i+int((L*sp+.4)*44100)].astype(float); off=s0-max(i,0)/44100
    m=int(L*8820); out={}
    for d in np.linspace(-.004,.004,17):
        t=(off+np.arange(-400,m+400)/8820*sp*(1+d))*44100; w=np.interp(t,np.arange(len(x)),x); w=sosfiltfilt(butter(4,(80,1500),"band",fs=8820,output="sos"),w)[400:-400]
        for nm,z in (("f",w),("b",w[::-1])):
            z=z-z.mean(); c=fftconvolve(y,z[::-1],"valid"); e=np.convolve(y*y,np.ones(m),"valid"); c=np.where(e>.02*np.median(e),c/np.sqrt(np.maximum(e,1e-9)*(z@z)),0); j=int(T*8820); near=np.abs(np.arange(len(c))-j)<600; far=np.abs(np.arange(len(c))-j)>4410
            out[nm,"near"]=max(out.get((nm,"near"),0),c[near].max()); out[nm,"far"]=max(out.get((nm,"far"),0),c[far].max())
    print(f"{n} at {T:.2f} s with {q['reference']} at speed {sp}: likeness {out['f','near']:.2f}; elsewhere {out['f','far']:.2f}; backwards {max(out['b','near'],out['b','far']):.2f}")
