"""Test 9 of CHECKS.txt: is FORM's sound clocked at 11,025, or made of records of 4 and 8 bytes? nice PY -B analysis/mnat-round13/form_clock.py FOLDER > analysis/mnat-round13/form_clock.txt   (from the project folder; FOLDER: form0 to form2.npy, path_form2.npz, joy.npy, saints.npy of analysis/unstretched)"""
import subprocess, sys, glob, numpy as np; from scipy.signal import resample_poly
W = sys.argv[1]; SR = 44100; S, OV = 5160, 352; n0 = S - OV; rng = np.random.default_rng(9)
z = np.load(f"{W}/path_form2.npz"); p0 = int(z["p"]); POS = z["pos"] - z["pos"].min()
def put(x, p, pos):
    o = np.zeros(pos.max() + S); w = np.zeros_like(o); h = np.minimum(1, np.minimum(np.arange(1, n0 + 1), np.arange(n0, 0, -1)) / 200)
    for k in range(len(pos)): b = x[k * S + p + OV:(k + 1) * S + p]; o[pos[k]:pos[k] + len(b)] += b * h[:len(b)]; w[pos[k]:pos[k] + len(b)] += h[:len(b)]
    return o / np.maximum(w, 1e-3)
def lay(r, p, pos, L):
    y = np.zeros(L + 2 * S); f = np.arange(OV) / OV
    for k in range(len(pos)):
        a = k * S + p; e = r[max(pos[k] - OV, 0):pos[k] + n0]; e = np.pad(e, (OV + n0 - len(e), 0)) if pos[k] < OV else e; g = np.ones(len(e)); g[:OV] = f; y[a:a + len(e)] += e * g; t = r[pos[k] + n0:pos[k] + n0 + OV]; b = a + S; y[b:b + len(t)] += t * (1 - f)[:len(t)]
    return y[:L]
def chain(r):
    r = r - r.mean(); r = np.clip(r / np.quantile(np.abs(r), .67), -1, 1) * .98; pos = POS[POS < len(r) - 2 * S]; y = lay(r, p0, pos, len(pos) * S + p0 + S); b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-c:a", "aac", "-b:a", "72k", "-f", "adts", "pipe:1"], input=y.astype("<f4").tobytes(), capture_output=True).stdout
    q = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "aac", "-i", "pipe:0", "-f", "f32le", "pipe:1"], input=b, capture_output=True).stdout, "<f4").astype(float); m = min(len(y), len(q)); d = max((0, 1024, 2048, 2112), key=lambda d: abs(np.dot(y[200000:400000], q[200000 + d:400000 + d]))); q = np.r_[q[d:], np.zeros(d + 2 * S)]; return put(q, p0, pos)
def share(x, n=4096, M=64):
    k = np.arange(int(300 * n / SR), int(4900 * n / SR)); q = n // 4; out = []; w = np.hanning(n); seg = [np.fft.fft(x[a:a + n] * w) for a in range(0, len(x) - n, n) if x[a:a + n].std() > 1e-3]
    for g in range(0, len(seg) - M + 1, M):
        X = np.array(seg[g:g + M]); V = np.stack([X[:, k], X[:, (k - q) % n], X[:, k + q]], 2); C = np.einsum("mki,mkj->kij", V, V.conj()); d = np.sqrt(np.einsum("kii->ki", C).real); C = C / (d[:, :, None] * d[:, None, :] + 1e-12); out.append(np.linalg.eigvalsh(C)[:, -1].mean() / 3)
    return np.median(out), np.quantile(out, .9)
def lines(x, n=1 << 17):
    r2 = np.random.default_rng(2); oth = r2.uniform(3000, 15000, 150); al = np.r_[11025., 5512.5, oth]; t = np.zeros(len(al)); m = 0
    for a in range(0, len(x) - n, n):
        s = x[a:a + n]
        if s.std() < 1e-3: continue
        X = np.fft.fft(s * np.hanning(n)); e = np.vdot(X, X).real; t += [abs(np.vdot(X, np.roll(X, -int(round(f * n / SR))))) / e for f in al]; m += 1
    b = t[2:]; return (t[0] - b.mean()) / b.std(), (t[1] - b.mean()) / b.std()
def tell(lab, x): a = share(x); l = lines(x); print(f"{lab:46s} share of one component {a[0]:.3f} (upper tenth {a[1]:.3f}); line at 11,025: {l[0]:6.1f}, at 5,512.5: {l[1]:6.1f}", flush=True)
for i in range(3):
    f = np.load(f"{W}/form{i}.npy", mmap_mode="r")[0]
    for s in (30, 330, 660): tell(f"FORM {i} from {s} s", np.array(f[s * SR:(s + 120) * SR], float))
N = 120 * SR; B = {}
elf = np.fromfile("/usr/bin/7z" if False else sys.executable, np.uint8); lib = np.concatenate([np.fromfile(q, np.uint8) for q in sorted(glob.glob("/usr/lib/libavcodec.so.*"))[:1]])[2_000_000:]; pic = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3); wav = np.load(f"{W}/joy.npy", mmap_mode="r"); mus = resample_poly(np.array(wav, float).ravel()[:N], 1, 4)
B["program code"] = lib[:N].astype(float) - 128; L = len(B["program code"]); print("bytes of code", L)
low = {"program code": B["program code"][:N // 4], "music": np.r_[mus, mus, mus, mus][:N // 4]}
for nm, v in low.items():
    for how, y in (("held", np.repeat(v, 4)), ("straight lines", np.interp(np.arange(len(v) * 4) / 4, np.arange(len(v)), v)), ("smooth", resample_poly(v, 4, 1))): tell(f"PLANT clock 11,025, {nm}, {how}", chain(y))
rgba = np.c_[pic, np.full(len(pic), 255, np.uint8)].ravel(); gal = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3); rg2 = np.tile(np.c_[gal, np.full(len(gal), 255, np.uint8)].ravel(), 40)
f32 = (np.cumsum(rng.normal(size=N // 4)) * .01).astype("<f4").tobytes(); f64 = np.cumsum(rng.normal(size=N // 8)).astype("<f8").tobytes(); i16 = (np.repeat(mus / np.abs(mus).max(), 2)[:N // 2] * 30000).astype("<i2").tobytes()
for nm, y in (("program code, one byte a sample", B["program code"]), ("picture with 4 bytes a point (RAPID)", rgba[:N]), ("picture with 4 bytes a point (LOCK)", rg2[:N]), ("numbers of 4 bytes", np.frombuffer(f32, np.uint8)), ("numbers of 8 bytes", np.frombuffer(f64, np.uint8)), ("16-bit stereo music as bytes", np.frombuffer(i16, np.uint8))): tell(f"PLANT records, {nm}", chain(np.array(y, float)))
