"""Do faint copies of LIMIT's sounds stand on both sides of the multiples of a low sample rate, as in WINGSET? Test A of CHECKS.txt. After measure.py, from the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/pairs.py WORK > analysis/limit-page/pairs.txt      (about 20 minutes on a busy machine)"""
import sys; sys.path.insert(0, "analysis/limit-page")
from measure import *
from scipy.ndimage import median_filter
W = sys.argv[1]; N, H = 4096, 1024; BIN = R / N; lo = int(np.ceil(60 / BIN)); RATES = np.arange(int(1700 / BIN), int(16000 / BIN) + 1); rng = np.random.default_rng(1)
def pattern(x): t = np.arange(0, len(x) - N, H); w = np.hanning(N); G = np.array([np.abs(np.fft.rfft(x[i:i + N] * w)) for i in t]); G = 20 * np.log10(G + 1e-5); return (G - median_filter(G, (1, 29))).astype(np.float32)
def scores(G, shift=0):
    """for each rate: the average correlation of the low pitches with those above and below 1 and 2 times the rate"""
    n = (lambda v: v / np.sqrt((v * v).sum(0) + 1e-9)) ; Z = G - G.mean(); o = np.zeros(len(RATES)); top = int(16000 / BIN)
    for k, r in enumerate(RATES):
        hi = int(min(1500 / BIN, .45 * r)); d = np.arange(lo, hi); A = Z[:, d + shift] if shift >= 0 else Z[:, np.abs(d + shift)]; A = A - A.mean(); a = np.sqrt((A * A).sum()); c = []
        for m in (1, 2):
            for s in (-1, 1):
                q = m * r + s * d
                if q.max() < top: B = Z[:, q]; B = B - B.mean(); c.append((A * B).sum() / a / np.sqrt((B * B).sum() + 1e-9))
        o[k] = np.mean(c) if c else 0
    return o
def judge(x, rates_out=None):
    G = pattern(x); s = scores(G); 
    if rates_out is not None: s = np.where(rates_out, -1, s)
    sh = [int(v) * w for v, w in zip(rng.integers(round(60 / BIN), round(200 / BIN) + 1, 40), rng.choice([-1, 1], 40))]; c = [scores(G, v)[~rates_out].max() if rates_out is not None else scores(G, v).max() for v in sh]
    return RATES[s.argmax()] * BIN, s.max(), max(c), np.median(c), s
def mono(i, c, a=1., n=30.): x = np.load(f"{W}/s{i}.npy")[:, c]; return x[int(a * R):int(min(a + n, len(x) / R - 1.05) * R)].astype(float)
def low(x, r):
    """the difference made by bringing x to r values a second and back by straight lines (x is first cut at 0.45 of r)"""
    y = sosfiltfilt(butter(10, .45 * r, fs=R, output="sos"), x); t = np.arange(len(x)) / R; k = np.arange(int(len(x) / R * r) + 2) / r; return np.interp(t, k, np.interp(k, t, y)) - y
def squeeze(x):
    for a in (("libmp3lame", "mp3"), ("libvorbis", "ogg")):
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", a[0], "-b:a", "128k" if a[0] == "libmp3lame" else "96k", "-f", a[1], "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "-", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], input=b, capture_output=True, check=True).stdout, np.float32).astype(float)
    return x
def comb(f): k = np.round(RATES * BIN / (f / 2)) * f / 2; return np.abs(RATES * BIN - k) < .01 * RATES * BIN
LIST = [(i, 0) for i in range(1, 13)] + [(i, 1) for i in range(13, 19)] + [(i, 0) for i in range(19, 25)] + [(16.5, 0)]
get = lambda i, c: mono(16, 0, 10.45) if i == 16.5 else mono(i, c)
if __name__ == "__main__":
    w = np.frombuffer(raw(glob.glob("one-offs/second-channel/WINGSET-*")[0], "-ss", "49.4", "-t", "3.4", "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le"), np.float32).astype(float); f, s, c, m, _ = judge(w); print(f"WINGSET, 0:49.4 to 0:52.8: best rate {f:.0f}, score {s:.3f}, chance at most {c:.3f} (middle {m:.3f})", flush=True)
    print("LIMIT: sound, best rate, score, highest by chance (and middle)"); hit = []; tot = 0
    for i, c in LIST:
        out = comb(387.6) if i in (13, 16, 17, 18) else None; f, s, h, m, v = judge(get(i, c), out); tot = tot + np.maximum(v, -.05); hit.append((i, f, s > h)); print(f"  {'16 left' if i == 16.5 else i}: {f:.0f}, {s:.3f}, {h:.3f} ({m:.3f}){'  ABOVE CHANCE' if s > h else ''}", flush=True)
    A = [f for i, f, a in hit if a]; g = max((sum(abs(f - q) < .01 * f for q in A), f) for f in A) if A else (0, 0); print(f"most sounds above chance at one rate (within 1%): {g[0]}, at {g[1]:.0f}; needed 3. All sounds added: best rate {RATES[tot.argmax()] * BIN:.0f} ({tot.max() / len(LIST):.3f})")
    print("CONTROL: the copies of a low rate added to eight sounds, then MP3 and Vorbis. Best rate; found = within 1% and above chance")
    for r in (2400, 5000, 8000):
        o = []
        for i, c in ((1, 0), (5, 0), (7, 0), (9, 0), (11, 0), (12, 0), (13, 1), (17, 1)):
            x = get(i, c); f, s, h, m, _ = judge(squeeze(x + low(x, r)), comb(387.6) if i in (13, 17) and not comb(387.6)[np.abs(RATES * BIN - r).argmin()] else None); o.append((i, f, s, h, abs(f - r) < .01 * r and s > h))
        print(f"  {r}: found in {sum(q[4] for q in o)} of 8:", "; ".join(f"{i}: {f:.0f} ({s:.2f}, chance {h:.2f}){' found' if a else ''}" for i, f, s, h, a in o), flush=True)
