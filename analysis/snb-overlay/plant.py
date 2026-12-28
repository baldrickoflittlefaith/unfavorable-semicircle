"""plant.py : P2. References put into real ⊕BROTHER sound (left side of the ten) at four levels, low-passed at 2,350 Hz, compressed with Vorbis again. scipy."""
import os, pickle, subprocess, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
W = os.environ["WORK"]; SR = 44100; K = pickle.load(open(f"{W}/refs.pkl", "rb")); rng = np.random.default_rng(2); T = [0, 1, 12, 13, 15, 18, 19, 32, 45, 48]
sos = butter(10, 2350, "low", fs=SR, output="sos"); band = butter(4, (60, 2300), "band", fs=5512.5, output="sos"); not_ = butter(2, (1000, 1070), "bandstop", fs=5512.5, output="sos")
pick = rng.choice([i for i, k in enumerate(K) if k["src"] != "known32"], 160, replace=False); plan = []
for n, i in enumerate(pick):
    x = K[i]["x"]; D = len(x)/SR; hi = min(4, D/.085); s = float(np.exp(rng.uniform(np.log(1/8), np.log(hi)))); d = min(.17, D/s); a = float(rng.uniform(0, D-d*s)) if D > d*s else 0.; plan.append(dict(ref=int(i), track=n % 10, t=5+(n//10)*10.5+float(rng.uniform(0, 8)), s=s, d=d, a=a))
base = [np.load(f"{W}/tr/BR{n}L.npy").astype(float) for n in T]; clean = [sosfiltfilt(not_, sosfiltfilt(band, b)) for b in base]; up = 4
def note(p):
    x = K[p["ref"]]["x"].astype(float); N = len(x); F = np.fft.rfft(x, 2*N); f = np.fft.rfftfreq(2*N, 1/SR); F[f*p["s"] > 2350] = 0; z = np.fft.irfft(F, 2*N*8)*8; m = int(p["d"]*5512.5); q = (p["a"]+np.arange(m)/5512.5*p["s"])*SR*8; y = np.interp(q, np.arange(len(z)), z); y -= y.mean(); r = np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1])/(.003*5512.5)); return y*r
for lv in (6, 0, -6, -12):
    B = [b.copy() for b in base]
    for p in plan:
        y = note(p); j = int(p["t"]*5512.5); c = clean[p["track"]][j:j+len(y)]; B[p["track"]][j:j+len(y)] += y/(y.std()+1e-12)*c.std()*10**(lv/20)
    for n, b in zip(T, B):
        z = resample_poly(b, 8, 1).astype(np.float32); f = f"{W}/p.ogg"; subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-q:a", "5", f], input=(z*min(1, .9/abs(z).max())).tobytes(), check=True)
        o = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-"], capture_output=True).stdout, np.float32); np.save(f"{W}/tr/PL{lv}_{n}.npy", resample_poly(o, 1, 8).astype(np.float32))
pickle.dump(plan, open(f"{W}/plan.pkl", "wb")); print(len(plan), "planted at 4 levels; speeds", np.percentile([p["s"] for p in plan], [0, 25, 50, 75, 100]).round(2))
