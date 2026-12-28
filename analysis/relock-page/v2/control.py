"""The stretch 15:00 to 17:30, where the forecast of sound.py cannot decide.  Control: 30 s of it, silences out, then put back in (inserted) or laid over it (replaced), MP3 and Vorbis, same forecast.
And the breaks, by a separate rule.  python -B analysis/relock-page/v2/control.py FOLDER > .../control.txt"""
import sys,io,contextlib,subprocess,re,numpy as np
src=open("analysis/relock-page/v2/sound.py").read().split("print(\"\\n2 forecast")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
W=sys.argv[1]; Rr=R; dd=dead
def show(nm,c,k0,k1):
    n,r,w,rep=part(c,k0,k1); i=int(np.argmin(r)); print("%-34s %s cuts %4d | best extra distance %3d | miss at 0: %.3f (inside %.3f; if %d lost %.3f) | at %d: %.3f | all %s"%(nm,"LR"[c],n,gs[i]-17,r[0],w[0],G,rep,G,r[9],np.round(r,3).tolist()),flush=True)
sg=np.cumsum(~dd)*(P-G)/SR; print('tone stretches of sound.py, posted time in s:',[(u,round(float(np.searchsorted(sg,u)/61))) for u in (584,593,650,661,675,687,1141,1149)])
for t in (905,965,765,830,310):
    k0=int(t*61); n=30*61; per=np.arange(k0,k0+n+700); kp=per[~dd[per]]
    y=np.concatenate([Rr[a[k]+3:a[k]+int(P-G)-3] for k in kp]).astype(float); n0=len(y)   # the sound without silences
    for c in (0,1): show("RELOCK %d s"%t,c,k0,k0+n)
    for mode in ("inserted","replaced"):
        N=int(n*P)+SR; z=np.zeros((N,2)); p=0
        for j in range(n):
            s=int(round(j*P+E)); m=int(P-G)
            if mode=="replaced":
                if s+m<=len(y) and not dd[k0+j]: z[s:s+m]=y[s:s+m]
            elif not dd[k0+j] and p+m<=len(y): z[s:s+m]=y[p:p+m]; p+=m
        b=np.clip(z,-32767,32767).astype("<i2").tobytes()
        subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar","44100","-ac","2","-i","-","-c:a","libmp3lame","-b:a","128k",W+"/c.mp3"],input=b,check=True); subprocess.run(["ffmpeg","-v","error","-y","-i",W+"/c.mp3","-c:a","libvorbis","-q:a","4",W+"/c.ogg"],check=True)
        q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",W+"/c.ogg","-ac","2","-ar","44100","-f","s16le","-"],capture_output=True).stdout,"<i2").reshape(-1,2).astype(float)
        # delay of the codecs, from the loudness
        d=max(range(-60,61),key=lambda d:(np.abs(q[2000+d:2000+d+400000,0])*np.abs(z[2000:402000,0])).sum()); q=np.roll(q,-d,0)
        R=q; dead=np.r_[dd[k0:k0+n],np.ones(10,bool)]; K=n
        for c in (0,1): show("  control %s, delay %d"%(mode,d),c,1,n-2)
    R=Rr; dead=dd; K=int(len(Rr)/P)-1
# breaks: two silent runs of 1 or more with exactly one sounding period between them; keep those with the next such place 470 to 545 periods on
r=np.flatnonzero(np.diff(np.r_[0,dd.astype(int),0])); s0,e0=r[::2],r[1::2]; i=np.flatnonzero(s0[1:]-e0[:-1]==1); c=e0[i]; tot=(e0-s0)[i]+(e0-s0)[i+1]
ok=[j for j in range(len(c)) if ((c-c[j]>=470)&(c-c[j]<=545)).any() or ((c[j]-c>=470)&(c[j]-c<=545)).any()]; c=c[ok]; tot=tot[ok]; cs=np.cumsum(~dd)
so=np.diff(cs[c]); g=np.diff(c); near=(g>=470)&(g<=545)
print("\nbreaks",len(c),"first %.1f s, last %.1f s"%(c[0]/61,c[-1]/61),"| neighbours",near.sum(),"| sounding periods between them: median",np.median(so[near]),"mean %.2f spread %.2f"%(so[near].mean(),so[near].std()),"| distance %.2f to %.2f s"%(g[near].min()/61,g[near].max()/61))
q=np.polyfit(c/61,tot,1); print("silent periods in a break = %.2f + %.4f x seconds (%.2f a minute), correlation %.3f"%(q[1],q[0],q[0]*60,np.corrcoef(c,tot)[0,1]))
u=[(e-s) for s,e in zip(s0,e0)]; print("runs of one silent period",sum(x==1 for x in u),"| silent periods in all",dd.sum())
one=s0[(e0-s0)==1]; dist=np.diff(cs[one]); dist=dist[dist<60]; print("sounding periods from one single silence to the next: median",np.median(dist),"middle 80%",np.percentile(dist,[10,90]).tolist(),"smallest and largest under 60:",dist.min(),dist.max(),"| outside 14 to 28: %.2f"%((dist<14)|(dist>28)).mean())
