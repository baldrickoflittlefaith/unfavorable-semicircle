"T6: the tables of AES, calculated from the standard, looked for in BROAD's sound. Run from the project folder."
import numpy as np,subprocess,glob,resource
from scipy.signal import fftconvolve
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a=(a<<1)^(0x11b if a&128 else 0);b>>=1
    return r
inv=[0]*256
for a in range(1,256):
    if not inv[a]:
        b=next(b for b in range(1,256) if mul(a,b)==1);inv[a]=b;inv[b]=a
rl=lambda x,k:((x<<k)|(x>>(8-k)))&255
S=[rl(b,0)^rl(b,1)^rl(b,2)^rl(b,3)^rl(b,4)^0x63 for b in inv];I=[0]*256
for i,s in enumerate(S):I[s]=i
assert S[0]==0x63 and S[0x53]==0xed
T={"substitution":S,"inverse":I}
E=[[mul(s,2),s,s,mul(s,3)] for s in S];D=[[mul(s,14),mul(s,9),mul(s,13),mul(s,11)] for s in I]
for n,B in(("Te",E),("Td",D)):
    for k in range(4):
        w=[b[-k:]+b[:-k] if k else b for b in B];T[n+str(k)+" high byte first"]=sum(w,[]);T[n+str(k)+" low byte first"]=sum([x[::-1] for x in w],[])
f=[g for g in glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BROAD 0-*.webm")][0]
F=11025;R=4419.19;x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-af","pan=mono|c0=c0","-ar",str(F),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
print("seconds:",len(x)/F)
def wave(b):
    b=np.asarray(b,float)-128;n=len(b);t=np.arange(int(n/R*F))/F*R;h=.95;o=np.zeros(len(t))
    for j in range(-30,31):
        k=np.floor(t).astype(int)+j;u=t-k;g=(k>=0)&(k<n);o[g]+=b[k[g]]*(h*np.sinc(h*u[g])*np.cos(np.pi*np.clip(u[g]/31,-.5,.5)))
    return np.clip(o,-128,127)
def best(b,m=1):
    q=wave(b).astype(np.float32);q-=q.mean();n=len(q);z=[];st=60*F
    for a in range(0,len(x)-n,st):
        y=x[a:a+st+n-1].astype(np.float64)
        if len(y)<n:break
        c=fftconvolve(y,q[::-1],"valid");s=np.r_[0,np.cumsum(y)];s2=np.r_[0,np.cumsum(y*y)];v=np.sqrt(np.maximum((s2[n:]-s2[:-n])-(s[n:]-s[:-n])**2/n,1e-2*n/100)*(q@q));r=c/v
        for _ in range(m):
            i=int(np.argmax(np.abs(r)));z.append((float(r[i]),a+i));r[max(0,i-n//2):i+n//2]=0
    z.sort(key=lambda t:-abs(t[0]));return z[:m]
rng=np.random.default_rng(3)
for n,b in T.items():
    g=best(b,3);c=[abs(best(b[::-1])[0][0])]+[abs(best(rng.permutation(b))[0][0]) for _ in range(5 if len(b)==256 else 2)]
    print("%-26s %s | backwards %.2f, random orders up to %.2f"%(n," ".join("%.3f at %.4f s = byte %.1f;"%(r,i/F,i/F*R) for r,i in g),c[0],max(c[1:])),flush=True)
