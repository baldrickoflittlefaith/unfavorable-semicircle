"""QUOT's sound: is there a clock, and what are the values?   PYTHON -B quot_read.py QUOT.mkv "FEND 12.webm" PER.mp4 EMPTYFOLDER
Needs numpy, scipy, ffmpeg with libopus. The marks and their history are in CHECKS.txt. Controls marked OURS are made here."""
import sys, os, subprocess, importlib.util
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
QUOT, FEND, PER, W = sys.argv[1:5]; FS = 48000; T = 480
rng = np.random.default_rng(1)


def load(f, sr=FS):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)


def undo_filter(y, c=4*3/FS):
    """The Opus encoder takes the lowest pitches out with two equal stages (dc_reject, 3 Hz). This is the exact inverse."""
    m1 = c*np.r_[0, np.cumsum(y)[:-1]]; t = y+m1
    return t+c*np.r_[0, np.cumsum(t)[:-1]]


def undo_filter_new(y, c=6.3*3/FS):
    """The same for this computer's newer libopus, which has one stage. Only for the controls."""
    return y+c*np.r_[0, np.cumsum(y)[:-1]]


def hold_tops(x, low=.98):
    """The clipped tops are flat. Move the slow drift so that they stay at 1."""
    w = sw(x, 120)[::10]; r = np.ptp(w, axis=1); m = w.mean(1); i = np.arange(len(m))*10+60
    top = np.array([m[max(0, k-150):k+150].max() for k in range(len(m))]); ok = (r < .008) & (m > top-.03) & (m > low)
    b = np.interp(np.arange(len(x)), i[ok], m[ok]); b = np.convolve(np.pad(b, 2400, mode="edge"), np.ones(4801)/4801, "valid")
    return x-(b-1), b


def lumpy(v, h):
    d = v[:, None]-v[None]; k = np.exp(-d*d/2/h**2); np.fill_diagonal(k, 0)
    return np.log(k.sum(1)/(len(v)-1)+1e-6).mean()


def clock_search(x, rates, delays=24):
    """1b. The highest lumpiness over delays, at each rate. At most 400 values, spread evenly, so that all rates are alike."""
    n = len(x); h = .01*(np.quantile(x, .995)-np.quantile(x, .005)); out = []
    for r in rates:
        s = FS/r; k = np.arange(int(n/s)-1); step = max(1, int(np.ceil(len(k)/400)), int(np.ceil(.06/ (1/r)/6))); k = k[::step]
        out.append(max(lumpy(x[(k*s+d*s/delays).astype(int)], h) for d in range(delays)))
    return np.array(out)


def noise_like(x):
    f = np.abs(np.fft.rfft(x-x.mean())); f = np.sqrt(np.convolve(np.pad(f*f, 10, mode="edge"), np.ones(21)/21, "valid"))
    y = np.fft.irfft(f*np.exp(2j*np.pi*rng.random(len(f))), len(x)); return y/y.std()*x.std()


def repeats(x, strict=True, tone=.9):
    """1c. Distances between stretches of 0.3 s that come again."""
    L = 14400; d = x[::16]; w = sw(d, 900); w = w-w.mean(1, keepdims=True); w = w/np.maximum(np.linalg.norm(w, axis=1, keepdims=True), 1e-9); out = []; need = .99 if strict else .95
    for s in range(0, len(w)-100, 100):
        c = w@w[s]
        if strict and w[s]@w[s+90] >= tone: continue                       # a steady tone
        for j in np.flatnonzero((c[1:-1] >= need) & (c[1:-1] > c[:-2]) & (c[1:-1] >= c[2:]))+1:
            if j < s+30 or j*16-20 < 0 or j*16+20+L > len(x): continue
            a = x[s*16:s*16+L]; r = [np.corrcoef(a, x[j*16+k:j*16+k+L])[0, 1] for k in range(-20, 21)]; k = int(np.argmax(r))
            if 0 < k < 40: out.append((j*16+k-20+(r[k-1]-r[k+1])/(2*(r[k-1]-2*r[k]+r[k+1]))-s*16)/FS)
    if not out: return np.array([])
    u = np.sort(out); return np.array([np.median(a) for a in np.split(u, np.flatnonzero(np.diff(u) > .002)+1)])


A = np.array([10, 13, 32, 68, 69, 97, 98, 99, 105, 110, 111, 115, 116])
JOIN = {"\n": 13, "\r": 99, " ": 98, "t": 10, "D": 97, "o": 105, "E": 110, "b": 115, "s after n or c": 69, "s after b": 32, "a": 116, "i": 68, "n": 111, "c": 115}
KS = list(JOIN)


def keys(txt): return [("s after n or c" if i and txt[i-1] in "nc" else "s after b") if c == "s" else c for i, c in enumerate(txt)]


def characters(z):
    v = z[::T]*128; n = len(v); t = np.arange(n); off = np.full(n, .35); K = np.exp(-(t[:, None]-t[None])**2/2/8**2)
    for _ in range(60):
        j = np.abs((v-off)[:, None]-A).argmin(1); r = v-A[j]; w = (np.abs(r-off) < 1.2)*1.; off = (K*w)@np.clip(r, -1, 2)/(K*w).sum(1)
    return v, "".join(map(chr, A[j])), r, np.abs(r-off) < .8


def fractions(txt, r, g):
    n = len(r); k = keys(txt); D = np.array([[a == b for b in KS] for a in k], float); C = np.cos(np.pi*np.outer(np.arange(n)+.5, np.arange(1, 60))/n); M = np.c_[D, C]
    b = np.linalg.lstsq(M[g], r[g], rcond=None)[0]; s = (r-M@b)[g].std(); er = np.sqrt(np.diag(np.linalg.pinv(M[g].T@M[g])))*s; w = D[g].sum(0); f = b[:len(KS)]; p = np.array(list(JOIN.values()))/256
    def agree(q): a = f-np.average(f, weights=w); q = q-np.average(q, weights=w); return (w*a*q).sum()/np.sqrt((w*a*a).sum()*(w*q*q).sum())
    nul = [agree(rng.permutation(p)) for _ in range(10000)]; sp = np.sqrt(np.average((f-np.average(f, weights=w))**2, weights=w))
    return f, er[:len(KS)], agree(p), np.quantile(nul, .999), sp


def played(values, name):
    """OURS. Values -128 to 128 at 100 a second -> 48,000, clipped -> Opus -> back."""
    v = np.asarray(values)/128; n = len(v); pad = np.pad(v, 200, mode="edge"); X = np.fft.rfft(pad); Y = np.zeros(len(pad)*T//2+1, complex); Y[:len(X)] = X; x = np.clip(np.fft.irfft(Y, len(pad)*T)*T, -1, 1)[200*T:(200+n)*T]
    p = f"{W}/{name}.opus"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(FS), "-ac", "1", "-i", "-", "-c:a", "libopus", "-b:a", "64k", p], input=x.astype("<f4").tobytes(), check=True)
    return load(p)


if __name__ == "__main__":
    y = load(QUOT); n = len(y); fend = load(FEND)[600*FS:600*FS+n]; noise = noise_like(y)
    print("== 1a. The poem page's step 3: what is left over at each delay (441 samples a character)")
    spec = importlib.util.spec_from_file_location("poem", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../poem-page/read_poem.py")); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    for nm, a in (("FEND 12, 600 s on", fend), ("QUOT", y), ("QUOT, filter undone", hold_tops(undo_filter(y))[0]), ("noise, OURS", noise)):
        a = np.interp(np.arange(int(len(a)*.91875))/.91875, np.arange(len(a)), a)*128+128; lo = [P.remove_smear(P.read_heights(a, d))[1] for d in range(0, 441, 21)]; print(f"  {nm}: least {min(lo):.2f} at {21*int(np.argmin(lo))}, middle {np.median(lo):.2f}, ratio {min(lo)/np.median(lo):.2f}")
    x, base = hold_tops(undo_filter(y))
    print("== The filter undone (constant published, not fitted). Level of the clipped tops, second by second:", base[::FS].round(3))
    print("== 1b. Lumpiness by rate, 20 to 2,000 a second")
    R = np.unique(np.r_[20*1.001**np.arange(int(np.log(100)/np.log(1.001))+1), 50, 100, 200, 300]); nul = []
    for q in range(20): nul.append(clock_search(noise_like(x), R[::20], 8).max())
    for nm, a in (("QUOT, filter undone", x), ("QUOT as saved", y), ("FEND 12", fend), ("noise, OURS", noise)):
        s = clock_search(a, R, 24); o = np.argsort(-s)[:5]; print(f"  {nm}: best", [(round(R[i], 2), round(s[i], 3)) for i in o], "| middle", round(np.median(s), 3), "| at 100:", round(s[np.searchsorted(R, 100)], 3))
    print("  highest of 20 noises, any rate (every 20th rate, 8 delays):", round(max(nul), 3))
    print("== 1c. Repeats")
    for nm, a, tone in (("QUOT, as marked", y, .9), ("QUOT, steady tones left out from 0.8", y, .8), ("noise, OURS", noise, .9)):
        m = repeats(a, True, tone); print(f"  {nm}: {len(m)} different distances", m.round(4)[:12])
        if len(m) > 5:
            e = lambda r: np.sqrt(np.mean((m*r-np.round(m*r))**2)); RR = 20*1.0002**np.arange(int(np.log(100)/np.log(1.0002))); E = np.array([e(r) for r in RR]); o = np.argsort(E)[:6]; print("   rate, typical miss:", [(round(RR[i], 2), round(E[i], 3)) for i in o], "| at 100:", round(e(100), 4), "worst", round(np.abs(m*100-np.round(m*100)).max(), 3))
    print("== 2. Values, one every 480 samples from sample 0, times 128")
    for d in (-240, -120, -48, -5, 0, 5, 48, 120): 
        v = x[max(d, 0) if d >= 0 else T+d::T]*128; print(f"  delay {d}: lumpiness {lumpy(v, 1.):.3f}", end="")
    v, txt, r, g = characters(x); print("\n ", len(v), "values,", round(v.min(), 1), "to", round(v.max(), 1), "| more than 0.8 from a listed character:", int((~g).sum())); print("  share 10, 13 or 32 to 126:", round(np.mean([(q in (10, 13)) or 32 <= q <= 126 for q in np.floor(v)]), 3))
    print("  most common:", sorted(((txt.count(c), c) for c in set(txt)), reverse=True)); m = [np.mean(v[:-k].round() == v[k:].round()) for k in range(2, 401)]; print("  rows: same value again after", sorted(((round(q, 2), k+2) for k, q in enumerate(m)), reverse=True)[:6])
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "characters.txt"), "w").write("".join(c.replace("\n", "<LF>\n").replace("\r", "<CR>\n") if ok else "[" + str(round(float(q), 1)) + "]" for c, ok, q in zip(txt, g, v)))
    np.save(W+"/x.npy", x)
    print("== Fractions, and the controls (OURS)")
    code = np.array([ord(c) for c in txt], float); kk = keys(txt); f0, *_ = fr = fractions(txt, r, g); join = np.array([JOIN[k]/256 for k in kk]); meas = np.array([f0[KS.index(k)]-.12 for k in kk]); lf = np.array([k in ("\n", "a", "i", "n", "s after n or c", " ", "c") for k in kk])
    def show(nm, q): print(f"  {nm}: agreement with 16-bit joined {q[2]:.2f} (mark {q[3]:.2f}), spread {q[4]:.3f} |", " ".join(f"{k!r} {a:.2f}" for k, a in zip(KS, q[0])), "| error", round(q[1].mean(), 3))
    show("QUOT", fr)
    for nm, add in (("a 8-bit", 0*join), ("b 16-bit joined", join), ("c 24-bit", np.where(lf, join, meas))):
        z, _ = hold_tops(undo_filter_new(played(code+add, nm[0])), .96); v2, t2, r2, g2 = characters(z); k = min(len(t2), len(txt)); print("  characters given back:", round(np.mean([a == b for a, b in zip(t2[:k], txt[:k])]), 3)); show(nm, fractions(t2, r2, g2))
    print("== 4. PER"); q = load(PER, 8000); q = q-q.mean(); N = len(q); f = np.fft.rfft(q, 2*N); 
    def like(a): a = a-a.mean(); M = len(a); F = np.fft.rfft(a, 2*M); c = np.fft.irfft(abs(F)**2)[:M]; e = np.r_[0, np.cumsum(a*a)]; k = np.arange(M); return c/np.sqrt(np.maximum((e[M]-e[k])*e[M-k], 1e-12))
    c = like(q); b = 4000+int(np.argmax(c[4000:40000])); print("  wave: best shift", b/8000, round(c[b], 3), "| twice, three times:", c[2*b-40:2*b+41].max().round(3), c[3*b-40:3*b+41].max().round(3), "| next best elsewhere", max(np.r_[c[4000:b-400], c[b+400:40000]]).round(3))
    print("  at that shift, by half-second:", [round(float(np.corrcoef(q[i:i+4000], q[i+b:i+b+4000])[0, 1]), 2) for i in range(0, N-b-4000, 4000)])
    e = np.sqrt((q[:N//80*80].reshape(-1, 80)**2).mean(1)); c = like(np.log(e+1e-4)); o = np.argsort(-c[50:500])[:5]+50; print("  loudness (10 ms): best shifts", [(k/100, round(c[k], 2)) for k in o], "| at the wave's shift", round(c[round(b/80)], 2))
