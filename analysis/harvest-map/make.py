"""Pictures and sounds. python make.py WORK   -> tones-first.png, tones-second.png, two averaged MP3s, one MP3 of plain tones made by us"""
import sys,json,subprocess,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=8820; M=json.load(open("main.json")); TOP=560
for nm,lab in (("early","first"),("late","second")):
    x=np.load(sys.argv[1]+"/avg_%s.npz"%nm)["avg"].astype(float)[:int(175*R)]; n=int(.4*R); h=int(.05*R); nf=16384; f=np.fft.rfftfreq(nf,1/R); K=(f<TOP); P=10*np.log10(np.array([np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n),nf)[K])**2 for i in range(0,len(x)-n,h)]).T+1); P-=.6*np.median(P,1,keepdims=True); lo,hi=np.percentile(P,40),np.percentile(P,99.7)
    fig,ax=plt.subplots(3,1,figsize=(14,11))
    for a,A in zip((0,58.4,116.8),ax):
        A.imshow(P,origin="lower",aspect="auto",extent=(.2,(P.shape[1]-1)*.05+.2,0,TOP),cmap="gray_r",vmin=lo,vmax=hi); A.set_xlim(a,a+58.4); A.set_ylabel("Pitch, Hz"); A.spines[["top","right"]].set_visible(False)
        for q in M[nm]:
            if q["b"]>a and q["a"]<a+58.4:
                sure=q["st"]=="SURE"; A.plot([q["a"],q["b"]],[q["f"]+(13)]*2,color="#eb6834",lw=2.4,ls="-" if sure else (0,(1.5,1))); u=max(q["a"],a); 
                if q["a"]>=a-.5: A.text(u,q["f"]+20,"%.0f"%q["f"],color="#b8410f",fontsize=9.5,weight="bold",va="bottom",clip_on=True)
    ax[0].set_title("The %s tone recording: its plays averaged. The line over each tone gives its length, the number its pitch in Hz (dotted: less sure)"%lab,loc="left",fontsize=12); ax[2].set_xlabel("Seconds into the recording"); fig.tight_layout(); fig.savefig("tones-%s.png"%lab,dpi=90); plt.close(fig)
    y=x-x.mean(); F=np.fft.rfft(y); g=np.fft.rfftfreq(len(y),1/R); F[g<20]=0; y=np.fft.irfft(F,len(y)); y*=.65/abs(y).max(); y=y.astype(np.float32)
    subprocess.run(["ffmpeg","-y","-nostdin","-v","error","-f","f32le","-ar",str(R),"-ac","1","-i","-","-ar","22050","-b:a","56k","harvest-tone-recording-%s-averaged.mp3"%lab],input=y.tobytes(),check=True)
o=[]
for nm in ("early","late"):
    y=np.zeros(int(176*22050))
    for q in M[nm]: n=int((q["b"]-q["a"])*22050); t=np.arange(n)/22050; e=np.minimum(1,np.minimum(t,t[::-1])/.05); i=int(q["a"]*22050); s=2**(q["slide"]/1200); fr=q["f"]*s**(t/t[-1]-.5); y[i:i+n]+=e*np.sin(2*np.pi*np.cumsum(fr)/22050)*(1.3 if q["f"]<130 else .8)
    o.append(y[:int(175*22050)])
    # first and second are kept apart: we don't know which came first
y=np.r_[o[0],np.zeros(22050*3),o[1]]; y*=.65/abs(y).max(); subprocess.run(["ffmpeg","-y","-nostdin","-v","error","-f","f32le","-ar","22050","-ac","1","-i","-","-b:a","32k","harvest-tones-as-plain-tones-made-by-us.mp3"],input=y.astype(np.float32).tobytes(),check=True)
