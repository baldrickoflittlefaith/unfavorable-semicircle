"""voices.py libcef.dll Qt5WebKit.dll : all eight places where BRINE holds DEPTH's recording, with the library's known bytes subtracted (voice.py tried BRINE 2 first). ORDER as in voice.py.
Set before the run: used on the page only if at least 1 dB cleaner than the joined copies of analysis/depth-brine-mp4 at 300 to 800, 800 to 1,700 and 200 to 1,700 Hz in the middle of the eight places, and
cleaner at 200 to 1,700 Hz in at least seven. Ways: each copy alone, their plain mean, and a mean weighted for each 100 Hz by how much hiss stays in the hiss-only stretch (no weight is learnt from DEPTH).
Filter: 121 values at 11,025 a second, learnt on the hiss alone up to 30 s to each side, never on the recording. Clips: clips/BRINE-*.mp3."""
from common import *
from scipy.signal import resample_poly
from scipy.linalg import solve
sys.path.insert(0, ROOT + "/analysis/depth-brine-mp4"); import lib
FILES = {k: np.fromfile(f, np.uint8) for k, f in zip("cq", sys.argv[1:3])}
LINE = {"B3": ("c", 51078222, 76.3, 180), "B0a": ("c", 31993865, 20.9, 71.1), "B0b": ("q", 24156250, 71.2, 180), "B0c": ("q", 24156250, 71.2, 180), "B2": ("c", 13737020, 0, 180), "B7": ("c", 17535455, 0, 180), "B8": ("c", 30309254, 0, 180), "B9": ("c", 48521770, 113, 180)}
Q = 4; r = 11025; BANDS = ((40, 300), (300, 800), (800, 1700), (200, 1700), (1700, 4000)); old = {}
for block in open(ROOT + "/analysis/depth-brine-mp4/joined.txt").read().split("== ")[1:]:
    b = tuple(int(v) for v in block.split(" Hz")[0].split(" to "))
    for l in block.splitlines()[1:]:
        if "joined 0" in l or "joined -" in l: old[l.split()[0], b] = float(l.split()[-1])
def play(k, base, off, n):
    b = FILES[k][base + off:base + off + 900000].astype(float) - 127.5; F = np.fft.rfft(b); f = np.arange(len(F)) / 180; k2 = 180 * r; G = np.zeros(k2 // 2 + 1, complex); G[:len(F)] = F; y = np.fft.irfft(G, k2) * k2 / len(b) / 128
    return np.r_[y, np.zeros(max(0, n - k2))][:n]
def lags(x, h=60): return np.stack([np.roll(x, d) for d in range(-h, h + 1)], 1)
low = lambda x: resample_poly(x, 1, Q, axis=-1); PC = lib.pieces(); cache = {}; rows = {}; (HERE := os.path.dirname(os.path.abspath(__file__))); os.makedirs(HERE + "/clips", exist_ok=True)
def score(up, a0, t0, k, on, off):
    """up: sound at 44,100 from second a0. The piece k is laid at t0; only the part that lies inside the place counts."""
    pc = PC[k - 1]; u, v = max(on + .02, t0), min(off - .02, t0 + len(pc) / 44100); q = pc[int((u - t0) * 44100):int((v - t0) * 44100)]; s = int((u - a0) * 44100)
    at, l = lib.slide(up[max(0, s - 2200):s + len(q) + 2200], q); z = lib.move(up[max(0, s - 2200):s + len(q) + 2200], -(at % 1)); at = int(at); z = z[at:at + len(q)]
    return [10 * np.log10(1 - min(.999999, lib.like(lib.bp(z, a, b)[300:-300], lib.bp(q, a, b)[300:-300])) ** 2) for a, b in BANDS]
for p, (nr, on, off) in lib.PL.items():
    if nr not in cache: w, m = lib.webm(nr), lib.mp4(nr); n = min(w.shape[1], m.shape[1]); cache[nr] = low(w[:, :n]).astype(float), low(m[:, :n]).astype(float)
    w, m = cache[nr]; n = w.shape[1]; k, base, s0, s1 = LINE[p]; t = np.arange(n) / r; lb = np.roll(play(k, base, 0, n), -398); a, b = max(s0 + 1, on - 30), min(s1 - 1.5, off + 30); near = (t > a) & (t < b)
    for pn, (nn, o1, o2) in lib.PL.items():
        if nn == nr: near &= ~((t > o1 - .5) & (t < o2 + .5))
    c0, c1 = np.searchsorted(t, [a - .5, b + .5]); w, m, lb, near, t = w[:, c0:c1], m[:, c0:c1], lb[c0:c1], near[c0:c1], t[c0:c1]; A = lags(lb.astype(np.float32)); T = A[near]; C = sum(x.T @ x for x in (T[i:i + 50000].astype(float) for i in range(0, len(T), 50000))); C += 1e-6 * np.trace(C) / len(C) * np.eye(len(C)); i0, i1 = np.searchsorted(t, [on - 1, off + 1]); e = {}; noise = {}
    for name, y in (("WebM", w[1]), ("MP4", m[1])):
        c = solve(C, (T.T @ y[near].astype(np.float32)).astype(float), assume_a="pos"); d = y - A @ c; e[name] = d[i0:i1]; h = d[np.searchsorted(t, a):np.searchsorted(t, a) + 10 * r]; noise[name] = h; g = 10 * np.log10((y[near] ** 2).sum() / (d[near] ** 2).sum()); e[name + " dB"] = g
    d = max(range(-4, 5), key=lambda d: lib.like(np.roll(e["MP4"], d), e["WebM"])); M = np.roll(e["MP4"], d); L = len(M); f = np.fft.rfftfreq(L, 1 / r); pw = {}
    from scipy.signal import welch
    for name in ("WebM", "MP4"): fr, q = welch(noise[name], r, nperseg=1024); pw[name] = np.interp(f, fr, np.convolve(q, np.ones(9) / 9, "same"))
    W = pw["MP4"] / (pw["MP4"] + pw["WebM"]); mix = np.fft.irfft(W * np.fft.rfft(e["WebM"]) + (1 - W) * np.fft.rfft(M), L); V = {"WebM": e["WebM"], "MP4": e["MP4"], "mean": (e["WebM"] + M) / 2, "weighted": mix}
    kk = [x for x, s in lib.SL[p] if s == 0][0]; txt = [l for l in open(ROOT + "/analysis/depth-brine-mp4/joined.txt") if l.split()[:1] == [p] and "grid piece" in l][0]; t0 = float(txt.split(" at ")[1].split(" s")[0])
    print(f"{p}: hiss taken away {e['WebM dB']:.1f} dB in the WebM, {e['MP4 dB']:.1f} in the MP4")
    for name, y in V.items(): up = resample_poly(y, Q, 1); rows[p, name] = score(up, t[i0], t0, kk, on, off); print(f"   {name:9s}", " ".join(f"{v:6.1f}" for v in rows[p, name]))
    print("   joined   ", " ".join(f"{old[p, b]:6.1f}" if (p, b) in old else "   -  " for b in BANDS)); np.save(f"/tmp/ufsc_voice_{p}.npy", np.stack([resample_poly(y, Q, 1) for y in V.values()]))
    f = f"{ROOT}/analysis/depth-brine-mp4/clips/BRINE-{nr}-at-{int(on // 60)}m{int(on % 60):02d}s.mp3"; u = np.r_[np.zeros(4410), sound(f, 44100, channels=1)[:, 0].astype(float), np.zeros(4410)]; rows[p, "old clip"] = score(u, on - .25 - .1, t0, kk, on, off)
    print("   old clip ", " ".join(f"{v:6.1f}" for v in rows[p, "old clip"]), "  (the joined sound as saved, measured by the same function; added after the first run, for a fair comparison)")
print("in the middle of eight places, dB, at", BANDS)
O = np.array([rows[p, "old clip"] for p in lib.PL]); print("  old clip ", np.round(np.median(O, 0), 1))
for name in ("WebM", "MP4", "mean", "weighted"): Z = np.array([rows[p, name] for p in lib.PL]); print(f"  {name:9s}", np.round(np.median(Z, 0), 1), "| gain", np.round(np.median(O - Z, 0), 1), "| cleaner at 200 to 1,700 Hz in", int((Z[:, 3] < O[:, 3]).sum()), "of 8")
