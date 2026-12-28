import sys,subprocess,numpy as np
from collections import Counter
f,sec,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-map","a:0","-t",str(sec),"-ar","44100","-f","f32le","-"],capture_output=True).stdout,"<f4").astype(float)*128+128
bg=np.median(x); print("background",round(bg,2))
def bad(v): e=np.abs(v-bg); return ((e>4)&(e<22)).mean()
r=sorted((bad(x[p::441]),p) for p in range(0,441,3)); print("best instants",[(p,round(b,4)) for b,p in r[:5]],"worst",round(r[-1][0],4))
v=x[r[0][1]::441]-bg+32; np.save(out,v); c=np.round(v).astype(int)
print("commonest",Counter(c.tolist()).most_common(12))
print("letters read:",repr("".join(chr(k) if 32<=k<127 else "\n" if k==10 else "" if k==13 else "~" for k in c)[:1500]))
