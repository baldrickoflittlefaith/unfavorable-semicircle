"""Second route, by jumps. python -B second_route.py   (from the project folder). Odd seconds only; no file of the other scripts is used."""
import subprocess,numpy as np; R=44100
def rd(f,c): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",f,"-map","0:a:0","-f","s16le","-"],capture_output=True).stdout,"<i2").reshape(-1,c)/32768.
m=rd("viewer/mp4/one-offs/revi.mp4",1)[:,0]; s=rd("sources/web-finds/youtube-reuploads/UY7M225eQ8A.mp4",2); K=np.hanning(9)/np.hanning(9).sum(); sm=lambda v: np.convolve(v,K,"same")
e=lambda v: np.abs(v).reshape(-1,1)[: len(v)//64*64].reshape(-1,64).mean(1)
p,q=m[3*R:5*R]-m[3*R:5*R].mean(),s[3*R-4000:5*R+4000].sum(1); d=int(np.argmax(np.correlate(q,p,"valid")))-4000; print("the mono file's sample n is the stereo file's n%+d"%d)
y=sm(m); st=np.where(y>.6,1,np.where(y<-.6,-1,np.where(np.abs(y)<.3,0,9))); i=np.nonzero(st!=9)[0]; j=np.nonzero(st[i[1:]]!=st[i[:-1]])[0]; ev=[((i[k]+i[k+1])//2,int(st[i[k+1]]-st[i[k]])) for k in j if i[k+1]-i[k]<14]
def hold(t,g):      # 12 samples of rest before and after the jump (added after the first run)
    a,b=st[t-20:t-8],st[t+8:t+20]; return np.all(a==a[0]) and np.all(b==b[0]) and a[0]!=9 and b[0]!=9 and b[0]-a[0]==g
ev=[(t,g) for t,g in ev if (t//R)%2==1 and t>100 and t+6000<len(m) and abs(g)==1 and hold(t,g)]
for off in (0,1000,-1000):
    c=[sm(s[:,k])>0 for k in (0,1)]; one=both=none=wrong=0
    for t,g in ev:
        u=t+d+off; h=[int(v[u+9])-int(v[u-9]) for v in c]; n=sum(z!=0 for z in h)
        if n==1 and sum(h)==g: one+=1
        elif n==1: wrong+=1
        elif n==2: both+=1
        else: none+=1
    n=len(ev); print("laid %+5d: %d jumps by one height; one channel changes, the right way %.2f%%; the wrong way %.2f%%; both %.2f%%; none %.2f%%"%(off,n,*[100*v/n for v in (one,wrong,both,none)]))
