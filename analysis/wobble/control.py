"""Step 1 E of CHECKS.txt: can match.py find a clip that is really there? The clip is slowed 73.85 times (650 old samples a second), sent through the 4.92 Hz filter,
put in the place of LOCK's right channel at LOCK's loudness, coded with LOCK's left channel as Opus at LOCK's rate, and decoded again.
  nice PY -I -B analysis/wobble/control.py W/LOCK.f32 W KBITS > analysis/wobble/control.txt"""
import sys, subprocess, numpy as np
sys.path[:0]=["analysis/wobble","analysis/lock-right"]; import match as M
from scipy.signal import lfilter, resample_poly
src,W,kb=sys.argv[1:4]; y=np.fromfile(src,"<f4").reshape(-1,2); n=len(y); loud=y[:,1].std(); START=1000*160+15
for k,(x,lab,cnt) in M.sounds("forty").items():
    o=M.grid(x); on=np.flatnonzero(abs(x)>.01); a=o+max(0,(on[0]-o))//160*160; f=x[a:a+(on[-1]+1-a)//160*160].reshape(-1,160)
    for back in (0,1):
        q=f.ravel()[::-1] if back else f.ravel(); u=resample_poly(q,8,1)                 # band-limited, then laid out on LOCK's samples
        t=np.arange(n)/M.P-START; s=np.interp(t,np.arange(len(u))/8,u,left=0,right=0); w=np.exp(-2*np.pi*4.92/48000); s=lfilter([1,-1],[1,-w],s); z=y.copy(); z[:,1]=s*loud/s.std()*.9
        raw=f"{W}/control.f32"; z.astype("<f4").tofile(raw); c=["ffmpeg","-nostdin","-v","error","-y"]
        subprocess.run(c+["-f","f32le","-ar","48000","-ac","2","-i",raw,"-c:a","libopus","-b:a",kb+"k",f"{W}/control.opus"],check=True); subprocess.run(c+["-i",f"{W}/control.opus","-f","f32le",raw],check=True)
        F=M.Finder(raw); r=M.pattern(raw); r[:140]=0
        for b in (0,1):
            rows,skip=M.slices(F,f,b); j=M.judge(F,rows,b); g=M.changed(f).astype(float); p=M.phi(r,g[::-1] if b else g)
            print(f"{k} planted {'backwards' if back else 'forwards'}, looked for {'backwards' if b else 'forwards'}: slices {len(rows)}; line puts {j[1]} inside, on it {j[2]}, longest row {j[3]}, median {j[4]:.3f}: {j[5]}; clip starts at old sample {j[0]:.1f} (planted at {START}); changes phi {p[0]:.3f}",flush=True)
