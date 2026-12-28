"""learn.py DIR PROGRAM ...: undoes the making of the sound. The code of 64-bit programs has nearly the same mean spectrum everywhere, so (mean spectrum of the code videos) / (mean spectrum of the code of PROGRAMS, any 64-bit ones) = what the making did to each pitch. No shift in time is assumed (levels.py: under 0.11 rad).
Two earlier forms learned the filter on the table itself and were thrown away: they copied the same address from the row next to it.
Scale: shared part of the low bytes of the table = 73.9, zero = places 3, 7, 11. Saves NAME_f.npy (levels 0-255)."""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(sys.argv[1]).parent/"tools")); import pe
D = pathlib.Path(sys.argv[1]); w = 5000; win = np.hanning(w)
def spec(v): v = v[:len(v)//w*w].reshape(-1, w); v = v-v.mean(1)[:, None]; return np.mean(np.sort(abs(np.fft.rfft(v*win, axis=1))**2, 0)[:int(len(v)*.9)], 0)/v.var()
obs = [spec(np.load(D/f"BRINE_{n}.npy").astype(float)[:900000]) for n in (1, 5, 6, 10, 11, 12, 13, 15)]; ref = []
for f in sys.argv[2:]:
    b = open(f, "rb").read(); s = [x for x in pe.secs(b)[2] if x[0] == ".text"][0]; ref.append(spec(np.frombuffer(b, "u1", s[3], s[4]).astype(float)))
nm = lambda P: P/np.median(P[1000:2200]); g = np.exp(-.5*(np.arange(-24, 25)/8)**2); g /= g.sum(); sm = lambda P: np.convolve(np.pad(np.log(P), 24, mode="edge"), g, "valid")
R = np.mean([sm(nm(p)) for p in ref], 0); O = np.mean([sm(nm(p)) for p in obs], 0); raw = np.log(np.mean([nm(p) for p in obs], 0)); O[2360:] = raw[2360:]; H = np.exp((O-R)/2)
print("programs against one another, dB (largest difference 20-2300 Hz):", round(float(max(np.ptp([sm(nm(p))[20:2300] for p in ref], axis=0)))*4.34, 1)); print("the making, dB:", {h: round(float(20*np.log10(H[h])), 1) for h in (3, 10, 25, 50, 100, 200, 300, 400, 417, 450, 500, 550, 600, 650, 700, 833, 1250, 1667, 2083, 2300, 2350, 2400, 2430, 2450, 2480)})
def eq(v):
    f = np.arange(len(v)//2+1)/len(v)*5000; h = np.interp(f, np.arange(len(H)), H); h[f < 25] = H[25]; return np.fft.irfft(np.fft.rfft(v)*h/(h*h+1e-3), len(v))
rows = lambda u, a, b: u[1+12*a:1+12*b].reshape(-1, 12)
def scale(u, a, b): q = rows(u, a, b); x, y = q[:-1, 4], q[1:, 0]; return 73.9/np.sqrt(np.mean((x-x.mean())*(y-y.mean()))), q[:, [3, 7, 11]].mean()
u3 = eq(np.load(D/"BRINE_3.npy").astype(float)); k, z = scale(u3, 33000, 74000)
for f in sorted(D.glob("*.npy")):
    if f.stem[-2:] in ("_e", "_f") or f.stem == "filter": continue
    u = eq(np.load(f).astype(float)); kk, zz = scale(u, 0, 8700) if f.stem in ("BRINE_0", "WAV_0") else (k, z); np.save(D/(f.stem+"_f.npy"), ((u-zz)*kk).astype("f4"))
for nmx, wins in (("BRINE_3", range(32000, 74000, 6000)), ("BRINE_0", (0, 2900, 5800)), ("WAV_0", (0, 2900, 5800))):
    for a in wins: q = rows(np.load(D/(nmx+"_f.npy")).astype(float), a, a+2900); f = lambda x: 1.48*np.median(abs(x-np.median(x))); print(nmx, a, "means", q.mean(0).round(0).astype(int).tolist(), "spread", q.std(0).round(0).astype(int).tolist(), "end-begin %.1f %.1f %.1f" % tuple(f(q[:-1, 4+j]-q[1:, j]) for j in range(3)), "likeness %.3f" % np.corrcoef(q[:-1, 4], q[1:, 0])[0, 1])
