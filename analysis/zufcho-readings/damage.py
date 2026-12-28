"""Damages every case as ZUFCHO is damaged (the steps of simulate in ../zufcho-phrase/clear.py, for a given sound) and makes the versions that are scored.   python -B damage.py FOLDER > damage.txt
writes FOLDER/ID.CLEAN|ORIG|REST.16k.npy. ZUFCHO itself is not touched here except for its spectrum, its noise and its share of samples at the limit."""
from common import *; import scipy.signal as ss, scipy.fft as sf
from clear import zufcho, declip, hiss, even, st, ist, ff, quality
W = Path(sys.argv[1]); x = zufcho(); BEST = dict(lim=.93, win=4096, end=50, cap=2.5); q0 = (0., .36)
A, B = int(.44 * SR), int(2.62 * SR); smooth = lambda p: np.exp(np.convolve(np.log(np.pad(p, 4, mode="edge") + 1e-16), np.ones(9) / 9, "valid"))
f, a = ss.welch(x[A:B], SR, nperseg=2048); _, pn = ss.welch(x[:int(.38 * SR)], SR, nperseg=2048); fn = W / "sim.ogg"
def damage(q, seed):
    n = len(q); _, b = ss.welch(q, SR, nperseg=2048); G = np.sqrt(smooth(a) / smooth(b)); v = sf.irfft(sf.rfft(q) * np.interp(sf.rfftfreq(n, 1 / SR), f, G), n)
    out = np.zeros(len(x)); s = int(.42 * SR); out[s:s + n] = v; z = st(np.random.default_rng(seed).normal(size=len(x))); nz = ist(z * np.sqrt(pn)[:, None] * np.sqrt(SR / 2), len(x)); nz = np.pad(nz, (0, len(x) - len(nz))); lo, hi = .5, 20.
    for _ in range(30):
        g = (lo * hi) ** .5; h = (np.abs(out * g + nz) > .97)[A:B].mean(); lo, hi = (g, hi) if h < .305 else (lo, g)
    y = np.clip(out * g + nz, -1, 1); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", str(fn)], input=y.astype("<f4").tobytes())
    d = ff(["-i", str(fn), "-ar", str(SR)])[0].astype("f8"); return out * g, np.pad(d, (0, max(0, len(x) - len(d))))[:len(x)], g
cut = lambda z: ss.resample_poly(z[int(.36 * SR):int(2.72 * SR)], 160, 441).astype("f4")
def versions(y): r = hiss(declip(y, **BEST), q0); return dict(ORIG=even(y), REST=even(r)), r
if __name__ == "__main__":
    print("ZUFCHO: share of samples of the phrase beyond 0.97:", round((np.abs(x[A:B]) > .97).mean(), 3)); print("case", "gain", "share beyond 0.97", "dB as uploaded", "dB restored", sep="\t")
    for i, c in enumerate(json.load(open(W / "cases.json"))):
        q = np.load(W / (c["id"] + ".npy")).astype("f8"); t, y, g = damage(q, 100 + i); V, r = versions(y); z = np.zeros(len(x)); s = int(.42 * SR); z[s:s + len(q)] = q; V["CLEAN"] = z
        for k, v in V.items(): np.save(W / f"{c['id']}.{k}.16k.npy", cut(v))
        print(c["id"], round(g, 2), round((np.abs(y[A:B]) > .97).mean(), 3), *["%.1f" % quality(u, t)[0] for u in (y, r)], sep="\t", flush=True)
