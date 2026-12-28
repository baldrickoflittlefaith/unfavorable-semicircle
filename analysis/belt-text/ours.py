"""ours.py WORK SCRATCH : controls. Real files played by ourselves: signed bytes, 13,105 a second, straight lines, high-pass, AAC 96k, 0.6 s each; read as the sounds are. Nothing of their content is printed."""
import sys, glob, pickle, subprocess, numpy as np
from choose import split
from scipy.signal import butter, lfilter
from scipy.ndimage import gaussian_filter
W, T = sys.argv[1:3]; P = __file__.rsplit("/analysis/", 1)[0]; rng = np.random.default_rng(5); N = 7800; SR = 44100; R = 13105.; J = []
def cut(b, kind, k):
    for _ in range(k): o = int(rng.integers(0, max(1, len(b)-N))); J.append((kind, np.frombuffer(b[o:o+N], "i1").astype(float)))
ex = sorted(glob.glob(f"{T}/lockright/p1*/*.exe")+glob.glob(f"{T}/lockright/demo/*.exe")+glob.glob(f"{T}/lockright/*/DOOM3*.exe")+glob.glob(f"{T}/lockico/hs/*.exe")+glob.glob("/usr/lib/nvidia/wine/*.dll")); win = []
for f in ex:                                                                # stretches with zeros at every second place: text of Windows programs
    b = np.fromfile(f, "u1")[:60_000_000]; m = len(b)//2
    for p in (0, 1): z = (b[p:p+2*(m-1):2] == 0) & (b[1-p:1-p+2*(m-1):2] >= 32) & (b[1-p:1-p+2*(m-1):2] < 127); s = z[:len(z)//(N//2)*(N//2)].reshape(-1, N//2).mean(1); win += [(f, int(k)*N+p, float(s[k])) for k in np.flatnonzero(s > .6)]
print("programs", len(ex), "stretches with letters at 60% of the places or more", len(win))
for i in rng.permutation(len(win))[:20]: f, o, s = win[i]; J.append(("text of programs", np.fromfile(f, "i1", count=N, offset=o).astype(float)))
doc = b"".join(open(f, "rb").read() for f in sorted(glob.glob("/usr/share/licenses/**/*", recursive=True)) if __import__("os").path.isfile(f)).decode("latin1").encode("utf-16le"); cut(doc, "text of licences", 20)
for f in sorted(glob.glob(f"{P}/viewer/review/clip*.wav"))[:20]: s = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-"], capture_output=True).stdout; g = np.frombuffer(s, "<i2"); cut((g*rng.choice([.003, .01, .1, 1])).astype("<i2").tobytes(), "sound of 16 bits", 1)
from PIL import Image
def opens(f):
    try: Image.open(f).load(); return True
    except Exception: return False
for f in [f for f in sorted(glob.glob(f"{T}/srcimg/t-wat/*.tif")) if opens(f)]*2: a = gaussian_filter(np.asarray(Image.open(f).convert("L"), float), 6); cut((a*rng.choice([1, 8, 200])).astype("<u2").tobytes(), "heights of 16 bits", 1)
for f in sorted(glob.glob(f"{T}/repeat/t/*.obj"))*5: t = [int(q.split("/")[0])-1 for l in open(f) if l[0] == "f" for q in l.split()[1:4]]; o = int(rng.integers(0, 60)); cut(np.array(t[o:]*(1+N//max(1, len(t[o:])*2)), "<u4").astype("<u2").tobytes(), "index list", 1)
for f in rng.permutation(sorted(glob.glob(f"{T}/ue4/**/*.uasset", recursive=True)+glob.glob(f"{T}/brother-texture/starter/**/*.uasset", recursive=True)))[:40]: cut(open(f, "rb").read(), "Unreal package", 1)
for k in range(10): J.append(("small counts", np.c_[rng.integers(0, 127, N//2), np.zeros(N//2)].ravel().astype(float)))
J = [j for j in J if len(j[1]) == N and j[1].std() > 0]; X = []; n = int((N-4)/R*SR)
for k, v in J:
    y = np.interp(np.arange(n)/SR*R, np.arange(N), v); b, a = butter(1, rng.uniform(15, 60)/SR*2, "high"); y = lfilter(b, a, y)/128*.5; X += [y, np.zeros(4410)]
x = np.concatenate(X); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "96k", f"{W}/ours.m4a"], input=x.astype("<f4").tobytes(), check=True)
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{W}/ours.m4a", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); m = 2**20; F = np.fft.rfft(x[:m//2], m); lag = int(np.argmax(np.fft.irfft(np.fft.rfft(y[:m//2], m)*np.conj(F))[:5000])); print("delay", lag, "pieces", len(J)); out = []
for i, (k, v) in enumerate(J):
    s = y[lag+i*(n+4410):][:n]; t = np.arange(8, N-12)/R*SR; r = np.interp(t, np.arange(len(s)), s); p, c, o, _ = split(r); out.append(dict(kind=k, v=r, true=v[8:8+len(r)], p=p, c=c, o=o, ratio=float(c.std()/o.std())))
pickle.dump(out, open(f"{W}/ours.pkl", "wb"))
for k in dict.fromkeys(j[0] for j in J): q = [o["ratio"] for o in out if o["kind"] == k]; print(k, len(q), "alternating by step 0:", sum(r <= .35 for r in q))
