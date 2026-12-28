"""s15adpcm.py WORK PROJECT > s15adpcm.txt: is ♐456844 VOX or IMA ADPCM? Controls first, then the clip."""
import sys, subprocess, numpy as np, ctypes as C, soundfile as sf, detect as D
W, P = sys.argv[1:3]; D.lib(W+"/adpcm.so"); u = np.ctypeslib.ndpointer(np.uint8, flags="C"); f = np.ctypeslib.ndpointer(np.float32, flags="C"); D.L.decode.argtypes = [C.c_int, u, C.c_long, f, C.c_int, C.c_int]
def dec(b, k): c = np.stack([b >> 4, b & 15], 1).ravel().astype(np.uint8); o = np.zeros(len(c), np.float32); D.L.decode(k, c, len(c), o, 0, 0); return o/2048
def aac(x, n):
    for _ in range(n):
        sf.write(W+"/q.wav", np.clip(x, -1, 1), 44100, subtype="PCM_16"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", W+"/q.wav", "-c:a", "aac", "-b:a", "94k", W+"/q.m4a"], check=True); x = rd(W+"/q.m4a")
    return x
def rd(g): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", g, "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout, "<i2").astype(float)/32768
def m(x):
    k = np.flatnonzero(abs(x) > .02); x = x[k[0]+500:k[-1]-500]; a, b = np.percentile(x, [.2, 99.8]); d = abs(np.diff(x))/(b-a); big = d > .4; z = (x-(a+b)/2)/(b-a)*4095; st = np.linspace(0, len(z)-4000, 12).astype(int); e = []
    for kind in (0, 1):
        g = min((.85, .92, 1, 1.08), key=lambda g: D.fit(z[st[0]:st[0]+4000]*g, kind)[1]/g); e.append([D.fit(z[s:s+4000]*g, kind)[1]/g for s in st[1:]])
    e = np.array(e); h = (x-a)/(b-a)*100; s = (h[:-3] < 6) & (h[1:-2] > 60) & (h[2:-1] < 6); v = h[3:][s]; v = v[v > 6]; g = np.linspace(7, 15, 801); c = [abs(np.exp(2j*np.pi*(v/q-.5)).sum())*np.cos(np.angle(np.exp(2j*np.pi*(v/q-.5)).sum()))/max(len(v), 1) for q in g]
    return (d > .78).sum()/big.sum(), float(np.median(np.log2(e[1]/e[0]))), float(g[int(np.argmax(c))]), len(v), ((d > .6) & (d < .75)).sum()/big.sum(), e.mean(1)/40.96, len(x)
R = np.random.default_rng(3); F = dict(jpeg1="/usr/share/gutenprint/samples/profile.jpg", jpeg2="/usr/share/argyllcms/doc/ArgyllFlow.jpg", program="/usr/lib/nvidia/wine/nvngx.dll", sound="/usr/share/DisplayCAL/theme/engine_hum_loop.wav")
B = {k: np.fromfile(v, "u1")[448:196000] for k, v in F.items()}; B["random"] = R.integers(0, 256, 196000).astype("u1")
print("sound\tcoded\tM1 steps over 78%\tM2 IMA error over VOX error\tM3 spacing\theights used\tM4 steps 60-75%\terror VOX, IMA (% of height)\tpoints")
def show(n, c, r): print(n, c, "%.4f" % r[0], "%+.3f" % r[1], "%.2f" % r[2], r[3], "%.3f" % r[4], "%.2f, %.2f" % tuple(r[5]), r[6], sep="\t", flush=True)
for n in (1, 2):
    for k in (0, 1):
        for q, b in B.items(): show("ours_%s-%s" % (q, "VOX IMA".split()[k]), n, m(aac(dec(b, k), n)))
import glob; show("456844", "-", m(rd(glob.glob(P+"/archive-org/first-channel-clips/original/*456844*")[0])))
