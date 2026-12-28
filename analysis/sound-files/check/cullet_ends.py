"""Separate check of where CULLET's text starts and stops.   python3 -I analysis/sound-files/check/cullet_ends.py VIDEO"""
import sys,subprocess,numpy as np,re
f=sys.argv[1]; rgb=np.fromfile("viewer/composites/one-offs/cullet.rgb",np.uint8).reshape(-1,3).astype(int)
def snd(t,d): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",f,"-t",str(d),"-map","a:0","-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,"<f4").astype(float)
OK=np.array(list(b"0123456789,\r\n"))
def read(x):
    best=min(((np.abs((x[ph::147]*128+128)[:,None]-OK).min(1).mean(),ph) for ph in range(0,147,3)))
    return "".join(chr(OK[np.abs(OK-v).argmin()]) for v in x[best[1]::147]*128+128)
def lines(s): return [tuple(map(int,l.split(","))) if re.fullmatch(r"\d{1,3},\d{1,3},\d{1,3}",l) and max(map(int,l.split(",")))<256 else None for l in s.split("\r\n")]
e=snd(17300,90); a=np.abs(e); w=441; loud=np.flatnonzero(a[:len(a)//w*w].reshape(-1,w).max(1)>1e-4); end=17300+(loud[-1]+1)*w/44100
print(f"sound file lasts to about {17300+len(e)/44100:.2f} s; last sound at {end:.2f} s = {end/60:.3f} minutes; loudest after that {a[int((end-17300)*44100)+441:].max():.6f}")
s=snd(0,20); L=lines(read(s)[:]); idx=[i for i,p in enumerate(L) if p]; m=[(np.mean([np.abs(rgb[i+o]-L[i]).max()<=6 for i in idx[:300]]),o) for o in range(0,40)]; print("start: lines read",len(idx),"| best place for the first line: frame",max(m)[1],f"({max(m)[0]:.2f} of 300 lines match) | reads",repr(read(s)[20:75]))
t=snd(17320,end-17320); L=lines(read(t)); idx=[i for i,p in enumerate(L) if p][:300]; m=[(np.mean([np.abs(rgb[i+o]-L[i]).max()<=6 for i in idx]),o) for o in range(470000,480000)]; b=max(m); print(f"end: {len(L)} lines from 17320 s, best place frame {b[1]} ({b[0]:.2f} match) -> last line is about frame {b[1]+len(L)}")
