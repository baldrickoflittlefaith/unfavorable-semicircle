"""coordinator_check.py : written apart. Were RELOCK's cuts inserted (the sound goes on where it stopped) or did they replace sound (it goes on 1/6 of a period later)?
At each cut the 200 values before are continued by a straight linear prediction (order 32, fitted by least squares on the 560 values between two cuts of the SAME sounding piece); it is run on for 160 values. The first 60 clean values after the cut are compared with the prediction started at 0..160 values after the stop. The offset with the best likeness is counted, for cuts where the best is over 0.9.
Edges: 3 values on each side of a silence are left out, because compression smears them; an inserted silence should therefore give about 6, a replaced one about 126."""
import numpy as np, subprocess, glob, sys
f = glob.glob("one-offs/second-channel/*RELOCK*.webm")[0]; SR = 44100
x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout, np.float32).reshape(-1,2)
P = SR/61.0
for ch, name in ((0,"left"),(1,"right")):
    y = x[:,ch].astype(float); n = int(len(y)/P)-2
    a = np.abs(y); ph = np.zeros(724); cnt = 0
    for i in range(0, n, 7):   # where in the period is it silent
        s = int(round(i*P)); ph += a[s:s+724]; cnt += 1
    dbl = np.r_[ph, ph]; w = np.convolve(dbl, np.ones(100), "valid")[:723]; mid = (w.argmin()+50) % 723
    off = []; rng = np.random.default_rng(1)
    for i in rng.permutation(n)[:12000]:
        c = i*P+mid; e = int(round(c-60.2))-3; b = int(round(c+60.2))+3   # last clean value before, first after
        if e < 700 or b+400 > len(y): continue
        h = y[e-560:e]; g = y[b:b+60]
        if h.std() < .02 or g.std() < .02 or a[e-560:e].max() > .97: continue
        k = 32; A = np.lib.stride_tricks.sliding_window_view(h[:-1], k); t = h[k:]
        A2 = np.r_[A, .002*np.sqrt(len(t))*np.eye(k)]; co, *_ = np.linalg.lstsq(A2, np.r_[t, np.zeros(k)], rcond=None)
        z = list(h[-k:]); 
        for _ in range(230): z.append(float(np.dot(co, z[-k:])))
        z = np.array(z[k:]); 
        if not np.isfinite(z).all() or np.abs(z).max() > 5: continue
        W = np.lib.stride_tricks.sliding_window_view(z, 60)[:161]; W = W-W.mean(1, keepdims=True); G = g-g.mean(); r = W@G/(np.linalg.norm(W,axis=1)*np.linalg.norm(G)+1e-9)
        if r.max() > .9: off.append(int(r.argmax()))
    off = np.array(off); print(name, "| silence centred at", mid, "of 723 | cuts judged:", len(off), "| best offset 0 to 15 (inserted):", round(float((off<=15).mean()),3), "| 111 to 141 (replaced):", round(float(((off>=111)&(off<=141)).mean()),3), "| commonest offset:", np.bincount(off).argmax(), "| even spread would give 0.10 and 0.19")
