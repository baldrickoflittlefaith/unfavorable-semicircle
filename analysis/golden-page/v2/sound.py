"""What GOLDEN's sound is, by a shorter way than the older programs: known bytes are turned into a wave and compared with the sound. No byte of the sound is read or printed.
   python -B analysis/golden-page/v2/sound.py      (numpy, ffmpeg; run from the project folder)
Only two things are looked for: the public sentence named on the wiki page, and the mark and length with which a record begins (42 42 0 0, then 64 3 0 0)."""
import glob, subprocess
import numpy as np
SR = 44100; R = 171.474; STEP = SR / 27.29225; CUT = .955; rng = np.random.default_rng(5); FILE = glob.glob("one-offs/second-channel/*GOLDEN*.webm")[0]
def sound(t0, dur):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-i", FILE, "-t", str(dur), "-vn", "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
    x = np.frombuffer(r, np.float32).astype(float); f = np.fft.rfft(x); f[np.fft.rfftfreq(len(x), 1 / SR) > 1500] = 0; return np.fft.irfft(f, len(x))
def lay(x):
    """Pieces of 1,616 samples; the first 145 and last 80 of each are left out; every piece is moved to where it agrees best with the sound laid so far, 334 to 678 samples after the last."""
    L = int(STEP) - 225
    def go(ph, count):
        tot = np.zeros(count * 700 + 3 * L); cnt = tot.copy(); g = 0; err = []; pl = []
        for k in range(count):
            w = x[int(round(ph + k * STEP)) + 145:][:L]
            if len(w) < L: break
            if k:
                c = []
                for q in range(g + 334, g + 679, 2 if count > 30 else 6): n = min(int(cnt[q:q + L].argmin()) if (cnt[q:q + L] == 0).any() else L, L); c.append((np.abs(tot[q:q + n] / cnt[q:q + n] - w[:n]).mean() if n > 300 else 9, q))
                e, g = min(c); err.append(e)
            tot[g:g + L] += w; cnt[g:g + L] += 1; pl.append(g)
        return np.median(err), tot[:g + L] / np.maximum(cnt[:g + L], 1), np.array(pl)
    ph = min((go(p, 25)[0], p) for p in range(0, int(STEP), 24))[1]; e, y, pl = go(ph, 10 ** 6); return y, e * 128, float(np.diff(pl).mean()), ph
def wave(b, over=8):
    """The smooth curve through the bytes b, with no tone above 0.955 of half their rate; heights below 0 are cut off. over places a byte."""
    t = np.arange(len(b) * over) / over; b = np.asarray(b, float); u = t[:, None] - np.arange(len(b)); return np.maximum((CUT * np.sinc(CUT * u) * np.where(abs(u) < 40, np.cos(np.pi * u / 80) ** 2, 0)) @ b, 0)
def match(y, w):
    """likeness of w with y at every place"""
    n = len(w); w = w - w.mean(); s = np.concatenate([[0], np.cumsum(y)]); s2 = np.concatenate([[0], np.cumsum(y * y)]); m = len(y) - n + 1; N = 1 << int(np.ceil(np.log2(len(y) + n)))
    c = np.fft.irfft(np.fft.rfft(y, N) * np.conj(np.fft.rfft(w, N)), N)[:m]; var = s2[n:] - s2[:-n] - (s[n:] - s[:-n]) ** 2 / n; return c / np.sqrt(np.maximum(var, 1e-9) * (w @ w))
def places(y, over=8): t = np.arange(0, len(y) / SR * R * over) / over / R * SR; return np.interp(t, np.arange(len(y)), y)
print("== the sentence, 4:53:06"); y, e, m, ph = lay(sound(17581.38, 12)); print("pieces begin %.1f samples apart when laid back; difference in the overlaps %.2f of 255; 12 s become %.2f s" % (m, e, len(y) / SR)); v = places(y)
S = "This network connection does not exist."; two = lambda s: np.array([[ord(c), 0] for c in s]).ravel(); c = match(v, wave(two(S))); i = int(c.argmax()); print("likeness of the sentence's wave: %.3f, at %.2f s after the cut in the laid-back sound (= %.2f s of the video)" % (c[i], i / 8 / R, 17581.38 + (ph + 145 + i / 8 / R * SR * 1615.85 / m) / SR))
o = [match(v, wave(two("".join(rng.permutation(list(S)))))).max() for _ in range(1000)]; print("the same letters in 1,000 random orders: best %.3f, middle %.3f" % (max(o), np.median(o)))
X = [t.ljust(39)[:39] for t in ("The specified network name is no longer available.", "The network path was not found by the system.", "Access is denied because of a network error.", "The network connection could not be found.")]; print("four other sentences of ordinary English, cut to 39 letters:", [round(float(match(v, wave(two(t))).max()), 3) for t in X])
q = [(round(float(match(places(y * 1.0)[:], np.interp(np.arange(0, 78 * 8 * f) / f, np.arange(78 * 8), wave(two(S)))).max()), 3), f) for f in (.97, .985, .995, 1, 1.005, 1.015, 1.03)]; print("with another number of values a second (factor: likeness):", {f: a for a, f in q})
T0 = 838; print("\n== beginnings of records, from 0:13:58 (the regular beat of the pieces is broken shortly before)"); y, e, m, ph = lay(sound(T0, 200)); v = places(y); print("200 s become %.2f s; difference in the overlaps %.2f of 255" % (len(y) / SR, e))
H = [42, 42, 0, 0, 64, 3, 0, 0]; c = match(v, wave(H)); G = np.arange(0, len(c) - 1); peak = np.r_[False, (c[1:-1] >= c[:-2]) & (c[1:-1] > c[2:]), False]; a = np.flatnonzero(peak & (c > .95)); d = np.diff(a) / 8
print("places at which the wave of 42 42 0 0 64 3 0 0 has a likeness over 0.95:", len(a), "| distances between neighbours, in values:", [round(float(q), 1) for q in d]); q = np.rint(d); print("  whole and a multiple of 8:", int((q % 8 == 0).sum()), "of", len(q))
lag = [(round(float(np.corrcoef(v[:-s * 8], v[s * 8:])[0, 1]), 3), s) for s in range(200, 1500)]; lag.sort(reverse=True); print("the laid-back sound is most like itself after so many values:", lag[:4], "| middle %.3f" % np.median([a for a, _ in lag]))
