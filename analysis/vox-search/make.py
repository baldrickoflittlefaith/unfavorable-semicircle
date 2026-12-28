"""make.py WORK [smooth straight soft] : test files made by this project (labelled "ours"). Files opened as VOX, as IMA, or as plain bytes, 180 s, joined smoothly, softly (as SLIM) or by straight lines, saved as Vorbis and AAC. Needs WORK/adpcm.so (analysis/harvest-bytes/adpcm.c)."""
import sys, subprocess, numpy as np, ctypes as C, scipy.fft as sf, os
W = sys.argv[1]; HOW = sys.argv[2:] or ("smooth", "straight", "soft")
L = C.CDLL(W+"/adpcm.so"); u1 = np.ctypeslib.ndpointer(np.uint8, flags="C"); f4 = np.ctypeslib.ndpointer(np.float32, flags="C"); L.decode.argtypes = [C.c_int, u1, C.c_long, f4, C.c_int, C.c_int]
g = np.random.default_rng(24); O = W+"/ours"; os.makedirs(O, exist_ok=True); SR = 44100; T = 180
def tune(n, seed):
    """a made-up recording: chords that change, a pulse, noise with changing loudness, 44,100 a second"""
    q = np.random.default_rng(seed); t = np.arange(n)/SR; x = np.zeros(n)
    for a in range(0, n, 11025):
        e = np.arange(min(11025, n-a)); f = 110*2**(q.integers(0, 30, 3)/12); x[a:a+len(e)] += sum(np.sin(2*np.pi*v*e/SR)+.4*np.sin(4*np.pi*v*e/SR) for v in f)*np.exp(-e/9000.)*q.uniform(.2, 1)
    s = np.convolve(q.normal(size=n), np.hanning(12)/3, "same")*np.repeat(q.uniform(0, 1, n//2000+1), 2000)[:n]; return (x+s)/3.5
def words(v): return np.clip(np.round(v*32767), -32768, 32767).astype("<i2").tobytes()
N = 400000; a, b = tune(N, 1), tune(N, 2); st = np.stack([a, .7*a+.6*b], 1).ravel()[:2*N]
y, x = np.mgrid[0:700, 0:700]; pic = sum(np.sin(x*p+y*q+r) for p, q, r in g.uniform(-.03, .03, (6, 3)))[..., None]*np.array([20, 24, 18])+128+g.normal(size=(700, 700, 1))*2; pic = np.clip(pic, 0, 255).astype("u1")
bmp = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "700x700", "-i", "-", "-c:v", "bmp", "-f", "image2pipe", "-"], input=pic.tobytes(), capture_output=True).stdout
big = np.clip(pic.astype(int)+g.normal(size=pic.shape)*14, 0, 255).astype("u1"); jpg = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "700x700", "-i", "-", "-c:v", "mjpeg", "-q:v", "1", "-f", "image2pipe", "-"], input=big.tobytes(), capture_output=True).stdout
prog = open("/usr/bin/python3" if os.path.getsize("/usr/bin/python3") > 1e6 else "/usr/bin/ffmpeg" if os.path.getsize("/usr/bin/ffmpeg") > 1e6 else "/usr/bin/bash", "rb").read(900000)
F = {"overloaded1": words(a*12), "overloaded2": words(st*12), "quiet": words(a*.08), "program": prog, "picture": bmp, "packed": jpg}
print({k: len(v) for k, v in F.items()})
def up(v, r, how):
    n = int(len(v)*SR/r)
    if how == "soft":      # smooth, with everything from 0.474 of the clock up lost, as in SLIM
        X = sf.rfft(v); q = np.arange(len(X))/len(v); v = sf.irfft(X*np.clip((.484-q)/.01, 0, 1), len(v)); how = "smooth"
    if how == "straight": return np.interp(np.arange(n)*r/SR, np.arange(len(v)), v)
    m = sf.next_fast_len(len(v)+200); n2 = int(round(m*SR/r)); X = sf.rfft(v, m); return sf.irfft(np.r_[X, np.zeros(max(0, n2//2+1-len(X)))][:n2//2+1], n2)[:n]*n2/m
def save(name, w):
    p = (np.clip(w, -1, 1)*32767).astype("<i2").tobytes()
    for ext, c in (("webm", ["-c:a", "libvorbis", "-b:a", "112k"]), ("mp4", ["-c:a", "aac", "-b:a", "96k"])): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", *c, f"{O}/{name}.{ext}"], input=p, check=True)
for k, B in F.items():
    B = np.frombuffer(B, "u1"); h = np.stack([B >> 4, B & 15], 1).ravel().astype("u1")
    for r in (285, 1000, 5000, 8000):
        m = min(len(h), r*T); c = np.ascontiguousarray(h[:m])
        for code, kind in (("vox", 0), ("ima", 1)):
            o = np.zeros(m, "f4"); L.decode(kind, c, m, o, 0, 0); o /= 2048.
            for how in HOW:
                if code == "ima" and how == "straight" and r in (1000, 8000): continue
                save(f"{code}_{k}_{r}_{how}", up(o, r, how))
        if r == 5000: save(f"plain_{k}_{r}_straight", up(B[:min(len(B), r*T)].astype("f4")/128-1, r, "straight"))
# the loud sound itself, for D
save("sound_overloaded1", np.clip(np.r_[a]*12, -1, 1)); np.save(W+"/ours_a.npy", a)
