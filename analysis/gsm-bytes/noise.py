"""Step 1a: is the coding noise under the 8/32768 to which GSM output is cut? And is the noise of the test files that of the clips?  PY -I -B noise.py WORK > noise.txt   (project folder)"""
import sys, json, pickle, numpy as np
W = sys.argv[1]; G = json.load(open("analysis/season15/files/gsm_frames.json")); N = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")); D = {}
for k, nm in (("f47ccf3f", "621998"), ("5e1085c4", "781246")): D[nm] = ([o["a"][:, 0] for m, o in N.items() if m.startswith(k)][0].astype(float)[1152:], G[k]["accepted_frames"] + [G[k]["frames"]], None)
for nm in ("program", "unreal", "jpeg"): d = np.load(f"{W}/{nm}.npz"); D[nm] = (d["y"], list(d["A"]) + [len(d["y"])//160], d["s"]/32768)
for nm, (y, A, s) in D.items():
    R = []; T = []; C = []; reps = np.diff(A)
    for a, c in zip(A, A[1:]):
        if c - a < 5: continue
        f = y[(a+1)*160:(c-1)*160].reshape(-1, 160); m = f.mean(0)
        if abs(m).max() < .01: continue
        F = np.fft.rfft(f, axis=1)[:, 1:55]; M = F.mean(0); R.append(10*np.log10((abs(M)**2).sum()/((abs(F-M)**2).sum()/(len(F)-1)))); C.append((abs(m) > .93).mean())
        if s is not None: e = np.fft.rfft(m - s[a*160:a*160+160]); e[58:] = 0; T.append(np.fft.irfft(e, 160).std()*32768)
    print(f"{nm}: good frames {len(reps)}, with 1 or 2 repeats {(reps<3).mean():.0%}; sound over noise in one repeat, below 15 kHz, median {np.median(R):.1f} dB; samples near full scale, median {np.median(C):.0%}" + (f"; error left after averaging, median {np.median(T):.0f} of 32768 (GSM output is cut to steps of 8)" if T else ""))
