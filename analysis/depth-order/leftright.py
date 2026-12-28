"""Left against right. python3 -I leftright.py CUTS.txt FILE START SECONDS [CUTS apply]"""
import sys,subprocess,numpy as np
for f,ss,t in ((sys.argv[2],0,21.08),(sys.argv[3],0,600)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(t),"-i",f,"-vn","-ar","44100","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float);ch=2;x=x.reshape(-1,ch);l,r=x.T
    print(f.split("/")[-1][:40],"left/right: correlation %.6f"%np.corrcoef(l,r)[0,1],"| rms %.0f %.0f, of the difference %.1f"%(l.std(),r.std(),(l-r).std()),"| largest difference",int(np.abs(l-r).max()),"| at full scale L %d R %d"%((np.abs(l)>=32700).sum(),(np.abs(r)>=32700).sum()))
    if t<30:
        k=np.zeros(len(l),bool)
        for a in open(sys.argv[1]):
            p,q=map(float,a.split());k[int(p*44100):int(q*44100)]=True
        for n,v in (("left",l),("right",r),("mix",(l+r)/2)):
            F=np.fft.rfft(v);fr=np.fft.rfftfreq(len(v),1/44100);s=[]
            for a,b in ((0,80),(80,300),(300,1000),(1000,3000)):
                y=np.fft.irfft(F*((fr>=a)&(fr<b)),len(v));s.append(round(20*np.log10(y[k].std()/y[~k][:-1].std()),1))
            print("   ",n,"words over pauses, dB, at 0-80, 80-300, 300-1000, 1000-3000 Hz:",s)
