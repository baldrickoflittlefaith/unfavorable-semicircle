"""coordinator_check2.py : how much of the sound passed at each cut? No model of the wave.
The wave moves further the longer one waits. For known gaps of 0 to 240 values INSIDE the sounding pieces, the mean square step between the 12 values before and the 12 after is measured. The same step across the silences is then looked up on that curve.
4 smeared values are left out on each side of a silence: "inserted" should read about 8, "replaced" about 128. Read separately in 11 parts of 150 seconds; a part counts only if gaps of 8 and 128 differ by at least a third.
(A first version used the slope of the wave; it failed on known gaps and was dropped.)"""
import numpy as np, subprocess, glob
f = glob.glob("one-offs/second-channel/*RELOCK*.webm")[0]; SR = 44100; P = SR/61
x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout, np.float32).reshape(-1,2).astype(float)
G = np.arange(0, 241, 8)
for ch, name, mid in ((0,"left",196),(1,"right",199)):
    y = x[:,ch]; c1 = np.r_[0, np.cumsum(y)]; m12 = lambda s: (c1[s+12]-c1[s])/12
    i = np.arange(2, int(len(y)/P)-3); c = i*P+mid; e = np.round(c-60.2).astype(int)-4; b = np.round(c+60.2).astype(int)+4
    q = np.abs(y); c2 = np.r_[0, np.cumsum(q)]; loud = lambda s, n: (c2[s+n]-c2[s])/n
    ok = (loud(e-400, 400) > .03) & (loud(b, 400) > .03)      # both neighbouring pieces sound
    out = []; print(name)
    for part in range(11):
        k = ok & (c/SR >= part*150) & (c/SR < part*150+150); s0 = b[k]
        if k.sum() < 500: continue
        rng = np.random.default_rng(part); st = s0+rng.integers(0, 560-264, k.sum())
        curve = np.array([np.median((m12(st+12+g)-m12(st))**2) for g in G]); cut = np.median((m12(b[k])-m12(e[k]-11))**2)
        good = curve[16] > 1.333*curve[1] or curve[16] < .75*curve[1]
        d = int(G[np.abs(curve[:17]-cut).argmin()]); out.append((d, good)); print("  %4d s: step across the cuts %.5f | known gaps of 0, 8, 16, 32, 64, 128: %s | nearest gap %d%s" % (part*150, cut**.5, " ".join("%.5f" % v**.5 for v in curve[[0,1,2,4,8,16]]), d, "" if good else "  (cannot tell)"))
    u = [d for d, g in out if g]; print("  parts that can tell:", len(u), "| nearest gap at most 24:", sum(d <= 24 for d in u), "| at least 96:", sum(d >= 96 for d in u))
