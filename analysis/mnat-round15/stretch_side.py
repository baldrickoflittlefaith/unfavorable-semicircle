"""mnat's program for undoing a stretch beside this project's way.   PY -B analysis/mnat-round15/stretch_side.py WORK PROGRAM GOLDEN.webm VOICE-FILE > analysis/mnat-round15/stretch_side.txt    PROGRAM: stretch-main.rs, built; marks in CHECKS.txt, 10"""
import sys,subprocess,numpy as np; from scipy.signal import fftconvolve,resample_poly
W,PROG,GOLD,VOICE=sys.argv[1:5]; R=44100; rng=np.random.default_rng(0)
def read(p,a=None,n=None): r=subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1"]+(["-ss",str(a)] if a is not None else [])+["-i",p]+(["-t",str(n)] if n else [])+["-map","0:a:0","-ar",str(R),"-f","f32le","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout; ch=int(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(",")); return np.frombuffer(r,np.float32).reshape(-1,ch).mean(1).astype(np.float64)
def stretch(x,k,piece,seek):
    "pieces of a fixed length, laid end to end with a fade; the place of each piece is searched within `seek` samples (0: equal distances)"
    fade=352; adv=(piece-fade)/k; out=[x[:piece-fade]]; tail=x[piece-fade:piece]; pos=adv; 
    while pos+seek+piece<len(x):
        i=int(pos); 
        if seek: s=x[i:i+seek+fade]; c=np.correlate(s,tail,"valid"); e=np.sqrt(np.convolve(s*s,np.ones(fade),"valid")+1e-12); i+=int((c/e).argmax())
        w=np.arange(fade)/fade; p=x[i:i+piece].copy(); p[:fade]=p[:fade]*w+tail*(1-w); out.append(p[:piece-fade]); tail=p[piece-fade:]; pos+=adv
    return np.concatenate(out)
def ours(y,per,most=.75):
    "this project's way, in short: joins at a known rate; every piece is moved to where it agrees best with what is already laid"
    c=np.r_[0.,np.abs(np.diff(y,2)),0.]; ph=np.arange(len(y))%per; n=int(per); h=np.bincount((ph/per*n).astype(int).clip(0,n-1),c,n); h=np.convolve(np.r_[h,h[:300]],np.ones(300),"valid")[:n]; first=h.argmax()/n*per+150; m=int(per*.1); L=int(per)-2*m; k=0; s=first+m; out=np.zeros(len(y)+L); cnt=np.zeros(len(y)+L); at=0; hops=[]
    while s+L<len(y):
        g=y[int(round(s)):int(round(s))+L]
        if k:
            lo,hi=at+int(per*.02),at+int(per*most); a=out[lo:hi+L//4]/np.maximum(cnt[lo:hi+L//4],1); q=L-int(per*most); q=max(q,L//5); t=g[:q]; a=a[:hi-lo+q]; c=np.correlate(a,t,"valid"); e=np.sqrt(np.convolve(a*a,np.ones(q),"valid")*(t*t).sum()+1e-12); ok=np.convolve((cnt[lo:lo+len(a)]>0).astype(float),np.ones(q),"valid")>q-.5; r=np.where(ok,c/e,-1); new=lo+int(r.argmax()); hops.append(new-at); at=new
        out[at:at+L]+=g; cnt[at:at+L]+=1; k+=1; s+=per
    n=np.flatnonzero(cnt)[-1]+1; return out[:n]/np.maximum(cnt[:n],1),np.array(hops)
def like(r,x,sec=.5):
    "middle likeness of half seconds of the restored sound with the original, each at its best place"
    n=int(sec*R); v=[]
    for i in np.linspace(0,max(len(r)-n,0),24).astype(int):
        t=r[i:i+n]
        if len(t)<n or t.std()<1e-6: continue
        t=t-t.mean(); c=fftconvolve(x,t[::-1],"valid"); q=np.cumsum(np.r_[0,x*x]); m=np.cumsum(np.r_[0,x]); e=np.sqrt(np.maximum(q[n:]-q[:-n]-(m[n:]-m[:-n])**2/n,1e-9)*(t*t).sum()); v.append((c/e).max())
    return (round(float(np.median(v)),3),round(float(np.quantile(v,.1)),3)) if v else (0,0)
def his(y,name):
    y.astype("<f4").tofile(f"{W}/{name}.in"); o=subprocess.run(["nice",PROG,f"{W}/{name}.in",f"{W}/{name}.out",str(R)],capture_output=True,text=True,env={"RAYON_NUM_THREADS":"1"}).stdout.strip(); return (o,None) if o.startswith("failed") else (o,np.fromfile(f"{W}/{name}.out","<f4").astype(float))
N=60*R; src={"held steps, 4,410 a second":np.repeat(rng.integers(0,256,N//10)*(rng.random(N//10)<.4),10)/128.-.4,"tones":sum(np.sin(2*np.pi*f*np.arange(N)/R+rng.random()*6)*(.5+.5*np.sin(2*np.pi*g*np.arange(N)/R)) for f,g in zip((110,196,262,415,880),(.3,.7,.2,1.1,.5)))/6,"the sound of ZUFCHO":np.resize(read(VOICE),N)}
print("planted, 60 seconds stretched | period and hop by mnat's program, error, sections | likeness to the original, middle and lowest tenth: mnat | this project, told the period")
for n,x in src.items():
    for piece,seek,k in((5160,1102,3.193),(3616,1102,3.193),(3616,0,3.193),(5160,1102,2.)):
        y=stretch(x,k,piece,seek)+rng.normal(0,1e-3,1)[0]; y=y+rng.normal(0,1e-3,len(y)); y=y[:90*R]; o,h=his(y,"p"); per=piece-352; a=ours(y,per)[0]; print(f"  {n}, pieces of {piece} laid every {per}, search {seek}, {k} times: {o} | {like(h,x) if h is not None else None} | {like(a,x)}",flush=True)
A,B=8000.,8000.+6361.361; ya,yb=read(GOLD,A,60),read(GOLD,B,60); per=R/27.292253; oa,ha=his(ya,"a"); ob,hb=his(yb,"b"); ma,mb=ours(ya,per)[0],ours(yb,per)[0]
print("GOLDEN, the same passage twice, 6,361.361 seconds apart"); print("  as posted, likeness of half seconds:",like(ya,yb)); print("  mnat's program:",oa,"|",ob,"| likeness of the two restored playings",like(ha,hb) if ha is not None and hb is not None else None); print("  this project's way, period 1,615.843 given: likeness",like(ma,mb),f"lengths {len(ma)/R:.2f} and {len(mb)/R:.2f} s; mnat {0 if ha is None else len(ha)/R:.2f} and {0 if hb is None else len(hb)/R:.2f} s")
