"""controls.py : our own sounds. Rows of values, slowed by a sampler (straight lines or smooth), 0.06 to 0.8 s long, laid one after another, compressed as ⊕BELT (AAC 96k) and as ⊕BROTHER (below 2.35 kHz, Vorbis), read back and judged.
Kinds: bytes = Unreal packages and a program, one byte a value; file = season 15's noises that are files, and HULL (one byte a value); tape = voice, music, noise, tones slowed without steps; rec44, rec11, rec8 = the same ordinary sounds as 8-bit values of 44,100, 11,025, 8,000 a second in the same sampler."""
import sys, pickle, subprocess, glob, numpy as np
from records import *
rng = np.random.default_rng(7); O = f"{W}/own"; os.makedirs(O, exist_ok=True)
def ff(x, args, out): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", *args, out], input=np.c_[x, x].astype("<f4").tobytes(), check=True)
nz = pickle.load(open(f"{P}/analysis/season15/inputs/noise.pkl", "rb")); files_ = [("s15-"+k[:6], v["a"][:, 0].astype(float)) for k, v in nz.items() if v["label"] == "glitchy sounds" and 15 in v["seasons"]]
import random; random.seed(3); hs = sorted(glob.glob(os.environ["HEADS"]+"/**/*", recursive=True)); hs = [h for h in random.sample(hs, 200) if os.path.isfile(h) and os.path.getsize(h) > 60000][:20]
by = [("unreal", np.fromfile(h, "i1").astype(float)/127) for h in hs]+[("program", np.fromfile("/usr/lib/libsqlite3.so.0", "i1")[100000:1100000].astype(float)/127)]*5   # bytes as signed numbers; nothing of them is printed
ordi = []
for i, t in enumerate(("The quick brown fox jumps over the lazy dog, and then it sits down for tea with seven sisters.", "Six thick thistle sticks. Please repeat the numbers three, five, nine and eleven.")):
    subprocess.run(["espeak", "-s", "150", "-w", f"{O}/v{i}.wav", t]); ordi.append((f"voice{i}", decode(f"{O}/v{i}.wav", SR)[:, 0].astype(float)))
m = decode(glob.glob(f"{P}/one-offs/second-channel/REDLOC-*")[0], SR); ordi.append(("music1", m[SR*20:SR*40, 0].astype(float)))
t = np.arange(SR*10)/SR; ordi.append(("music2", sum(np.sign(np.sin(2*np.pi*f*t))*np.exp(-((t*2+p) % 1)*5) for f, p in ((220, 0), (277.2, .25), (329.6, .5), (1760, .1)))/4+rng.normal(size=len(t))*np.exp(-((t*4) % 1)*25)*.6))
w = rng.normal(size=SR*10); ordi.append(("noise", w*.3)); q = irfft(rfft(w)/np.sqrt(np.arange(len(w)//2+1)+1), len(w)); ordi.append(("soft noise", q/q.std()*.3))
ordi.append(("buzz", 2*((t*173.31) % 1)-1)); ordi.append(("switched noise", w*((t*611.7) % 1 < .5)*.3))
def band(x, a, b): F = rfft(x); F[int(len(F)*a/b):] = 0; return irfft(F, len(x))
def play(v, st, d, how):
    r = SR*2**(-st/12); n = int(d*SR); k = np.arange(n)*r/SR; o = int(rng.integers(4, max(5, len(v)-k[-1]-8)))
    for _ in range(200):                                                  # a loud place
        if v[o:o+int(k[-1])+2].std() > .5*v.std(): break
        o = int(rng.integers(4, max(5, len(v)-k[-1]-8)))
    s = v[o-4:o+int(k[-1])+6]; k = k+4
    if how == "lines": y = np.interp(k, np.arange(len(s)), s)
    else: U = 32; F = rfft(s); z = irfft(np.r_[F, np.zeros(len(s)*U//2+1-len(F))], len(s)*U)*U; y = np.interp(k*U, np.arange(len(z)), z)
    y = y-y.mean(); return y/(np.abs(y).max()+1e-9)*.5
job = []; ST = (4.25, 8.75, 14.25, 18.75, 20.75, 25.75, 29.5, 33., 40.); DU = (.06, .1, .2, .4, .8)
def eight(v): return np.round(v/np.abs(v).max()*127)/127
for st in ST:
    for d in DU:
        for how in ("lines", "smooth"):
            for i in range(6): nm, v = by[int(rng.integers(len(by)))]; job.append(("bytes", nm, st, d, how, play(v, st, d, how)))
            for i in range(4): nm, v = files_[int(rng.integers(len(files_)))]; job.append(("file", nm, st, d, how, play(eight(v), st, d, how)))
        for nm, v in ordi:
            job.append(("tape", nm, st, d, "smooth", play(v, st, d, "smooth"))); job.append(("rec44", nm, st, d, "lines", play(eight(v), st, d, "lines")))
        for nm, v in ordi:
            for kind, c in (("rec11", 11025), ("rec8", 8000)):
                s = band(v, c, SR); s = np.interp(np.arange(0, len(s)-1, SR/c), np.arange(len(s)), s); job.append((kind, nm, st, d, "lines", play(eight(s), st+12*np.log2(SR/c), d, "lines")))
gap = np.zeros(2205); x = []; at_ = []; p = 0
for j in job: at_.append(p); x += [j[5], gap]; p += len(j[5])+2205
x = np.concatenate(x); print(len(job), "sounds", round(len(x)/SR), "s"); ff(x, ["-c:a", "aac", "-b:a", "96k"], f"{O}/belt.m4a")
F = rfft(x); F[int(2350*len(x)/SR):] = 0; ff(irfft(F, len(x)), ["-c:a", "libvorbis", "-b:a", "64k"], f"{O}/brother.ogg")
y = decode(f"{O}/belt.m4a", SR)[:, 0].astype(float); lag = int(np.argmax(irfft(rfft(y[:2**19], 2**20)*np.conj(rfft(x[:2**19], 2**20)))[:4096])); pickle.dump(dict(lag=lag, job=[(*j[:5], a, len(j[5])) for j, a in zip(job, at_)]), open(f"{W}/controls_pos.pkl", "wb"))
if len(sys.argv) > 1: sys.exit()                                          # "positions": only lay out and compress
out = []
for tag, f, B, lo, hi in (("belt", "belt.m4a", 15000, 2000, 30000), ("brother", "brother.ogg", 2300, 1000, 9000)):
    y = decode(f"{O}/{f}", SR)[:, 0].astype(float); lag = int(np.argmax(irfft(rfft(y[:2**19], 2**20)*np.conj(rfft(x[:2**19], 2**20)))[:4096]))
    for j, a in zip(job, at_):
        n = len(j[5]); s = y[a+lag+176:a+lag+n-176]
        if s.std() < .003: continue
        r = SR*2**(-j[2]/12); g = judge(s, B, lo, hi); out.append((tag, *j[:5], r, *g, eighths(values(s, g[0], B)[1])))
        if len(out) % 500 == 0: print(len(out), flush=True)
pickle.dump(out, open(f"{W}/controls.pkl", "wb"))
