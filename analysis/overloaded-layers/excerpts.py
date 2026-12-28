"""Short excerpts at a quarter of full level.  python -B excerpts.py WORK   (needs separate.py)"""
import sys,os,subprocess,numpy as np
W=sys.argv[1]+"/"; H=os.path.dirname(os.path.abspath(__file__))+"/"; SR=44100
def save(nm,x,sr=SR,br="64k"):
    x=x-x.mean(); x=np.clip(x*.25,-1,1); n=int(.01*sr); w=np.ones(len(x)); w[:n]=np.linspace(0,1,n); w[-n:]=w[:n][::-1]; subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-ac","1","-ar","44100","-b:a",br,"-map_metadata","-1",H+nm],input=(x*w).astype("f4").tobytes(),check=True)
rd=lambda n,a,b:np.memmap(W+n+".s16","i2","r")[int(a*SR):int(b*SR)]/32768.
a,b=49.7,51.69; x=rd("rapid",a,b); save("rapid-end-as-in-the-video.mp3",x); y=x.copy(); B=np.load(W+"RAPID_end.npy")[3]; i=int(51.15*SR)-int(a*SR); y[i:i+len(B)]=.94*B[:len(y)-i]; save("rapid-end-handshake-taken-off.mp3",y)
x=rd("rapid",.034,2.5); save("rapid-start-as-in-the-video.mp3",x); y=x.copy(); B=np.load(W+"RAPID_start.npy")[3]; y[:len(B)]=.94*B; save("rapid-start-handshake-taken-off.mp3",y)
x=rd("fold",.034,2.5); save("fold-start-as-in-the-video.mp3",x); y=x.copy(); B=np.load(W+"FOLD_start.npy")[2]; y[:len(B)]=np.where(B>0,-.57,-.95); save("fold-start-handshake-taken-off.mp3",y)
# the long recording of HARVEST: side of the wave, majority of the plays that reach this place (109.4 s into it = 2:01:22.6)
import importlib; Q=[l.split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.startswith("long")]; X=np.memmap(W+"harvest.s16","i2","r"); from scipy.signal import correlate
base=float(Q[14][1])-2.9; a0=112.; n=int(24*SR); a=int((base+a0)*SR); r=np.sign(X[a:a+n].astype("f4")); v=r.copy(); c=1
for i,q in enumerate(Q):
    if i==14 or float(q[4])<a0+25: continue
    b=int((float(q[1])-float(q[3])+a0)*SR); k=int(correlate(np.sign(X[b-4000:b+4000+(1<<18)].astype("f4")),r[:1<<18],"valid","fft").argmax()); p=np.sign(X[b-4000+k:b-4000+k+n].astype("f4")); v+=p; c+=1
v=np.where(v>=0,1.,-1.); print("HARVEST: %d plays, from %.1f s of the video; one play agrees with the majority at %.2f%% of samples"%(c,base+a0,100*np.mean(r==v)))
save("harvest-long-as-in-the-video-2.05-times-as-fast.mp3",X[a:a+n]/32768.,int(SR*2.0503)); save("harvest-long-separated-2.05-times-as-fast.mp3",v*.9,int(SR*2.0503))
