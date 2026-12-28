#!/usr/bin/env python3
"""Read the byte in each distinct sound, blind: python3 -I 2_sounds.py CLIP_FOLDER CAB.npz
Groups clips by identical decoded sound, then for one clip of each fits eight equal slots (free start, 0.46-0.56 s each) and a
two-level on/off pattern to the 6.5-10 kHz level. All 256 bytes are tried; margin = squared-error ratio of the best other byte to the best."""
import sys,subprocess,hashlib,glob,collections,numpy as np
d=np.load(sys.argv[2]);n=d["n"];o=d["off"];snd=d["snd"]
h=[hashlib.md5(snd[o[i]:o[i+1]].tobytes()).hexdigest() for i in range(len(n))]
P=((np.arange(256)[:,None]>>np.arange(7,-1,-1))&1).astype(float)
for k,(key,c) in enumerate(collections.Counter(h).most_common()):
    num=n[h.index(key)]; f=glob.glob(f"{sys.argv[1]}/* {num} - *.mp4")[0]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","44100","-ac","2","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)[:,0]
    H=441;m=len(a)//H;x=a[:m*H].astype(float);F=np.fft.rfft(x);fr=np.fft.rfftfreq(len(x),1/44100)
    b=np.fft.irfft(F*((fr>6500)&(fr<10000)),len(x)).reshape(m,H); e=20*np.log10(np.sqrt((b**2).mean(1))+1e-4)
    e=np.concatenate([np.full(60,e.min()),e,np.full(60,e.min())]); e=np.maximum(e,np.percentile(e,98)-30)
    cs=np.concatenate([[0],np.cumsum(e)]);cq=np.concatenate([[0],np.cumsum(e*e)]); lo=e.min(); best=np.full(256,1e18);par=[None]*256
    for w in range(46,57):
        for t in range(0,len(e)-8*w):
            ed=t+w*np.arange(9); s=np.diff(cs[ed]);tot=cq[-1]
            n1=P.sum(1)*w; s1=P@s; n0=len(e)-n1; s0=cs[-1]-s1   # everything outside the byte counts as off
            with np.errstate(all="ignore"): err=tot-np.where(n1>0,s1**2/np.maximum(n1,1),0)-s0**2/n0
            for j in np.where(err<best)[0]: best[j]=err[j];par[j]=(t-60,w)
    # shifts of one pattern (e.g. 01100101 and 11001010) fit alike, so list ties; ASCII letters start with 0
    q=np.argsort(best); g=lambda j:f"{j:08b}"
    let=[j for j in q if 97<=j<=122]
    print(chr(65+k),key[:6],"n=%d"%c,"first",num,"| best",[(g(j).strip('0'),round(best[j]/best[q[0]],2)) for j in q[:4]],"| best a-z:",chr(let[0]),"next",chr(let[1]),"margin",round(best[let[1]]/best[let[0]],2),"start %.2f slot %.2f"%(par[let[0]][0]/100,par[let[0]][1]/100))
