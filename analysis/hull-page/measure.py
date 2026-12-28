"""measure.py : the main numbers of the page on HULL, measured again from the saved video with code of its own.
Run from the project folder:  nice python3 -B analysis/hull-page/measure.py > analysis/hull-page/measure.txt      (numpy, ffmpeg)
Nothing unknown is read out: only public words, and the numbers of the search index already printed in analysis/hull-blueprint/index.txt, are laid on the sound."""
import functools, glob, re, subprocess, numpy as np
np.set_printoptions(legacy='1.25'); print = functools.partial(print, flush=True)
F = glob.glob("one-offs/second-channel/*HULL-td2T8X1V8P4.webm")[0]; FS = 44100; R = 1829.725
run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", F, *a, "-"], capture_output=True, check=True).stdout
def picture(): return np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "rgb24"), "u1").reshape(-1, 50, 50, 3).astype(int)
def sound(): return np.frombuffer(run("-f", "f32le", "-ar", str(FS), "-ac", "2"), "<f4").reshape(-1, 2).astype(float)
def kernel(t, c=.955): return c * np.sinc(c * t) * np.where(abs(t) < 24, np.cos(np.pi * t / 48) ** 2, 0)
K = {}
def played(b, gain=1., per=8, r=1.):
    """bytes as a wave: each byte a height at its own tick, joined by a sharp filter; louder round the middle by gain and cut off. per points to a value; r: rate, 1 = right"""
    b = np.frombuffer(b, "u1").astype(float); k = (len(b), per, r)
    if k not in K: t = np.arange(0, len(b) - 1 + 1e-9, r / per); K[k] = kernel(t[:, None] - np.arange(len(b))).astype("f4")
    return (((K[k] @ b).clip(0, 255) - 128) * gain + 128).clip(0, 255)
def lay(x, m):
    """likeness (correlation) of the wave m with every place of x, both at 8 points to a value"""
    n = len(m); k = m - m.mean(); k /= np.sqrt((k ** 2).sum()); L = 1 << int(np.ceil(np.log2(len(x) + n))); c = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(k, L).conj(), L)[:len(x) - n + 1]
    s = np.cumsum(np.r_[0, x]); q = np.cumsum(np.r_[0, x ** 2]); v = (q[n:] - q[:-n]) - (s[n:] - s[:-n]) ** 2 / n; return c / np.sqrt(v.clip(n * 9.))
def at_rate(y, a, b, per=8):
    """the left channel from second a to b as heights 0 to 255, per points to a value"""
    t = np.arange(a, b, 1 / R / per) * FS; return np.interp(t, np.arange(len(y)), y) * 128 + 128
def peaks(c, mark, gap): 
    out = []
    for i in np.argsort(-c):
        if c[i] < mark: break
        if all(abs(i - j) > gap for j in out): out.append(i)
    return sorted(out)
def tone(y, a, b):
    q = np.diff(y[int(a * FS):int(b * FS)]) ** 2; q = np.minimum(q, np.percentile(q, 99)); q -= q.mean(); n = 8 * len(q); S = np.abs(np.fft.rfft(q * np.hanning(len(q)), n)); f = np.fft.rfftfreq(n, 1 / FS); return f, S
def clock(y, a, b, f=R):
    """place (in values) of the moments of change against a clock of rate f, and how well they agree"""
    i = np.arange(int(a * FS), int(b * FS)); q = np.diff(y)[i] ** 2; q = np.minimum(q, np.percentile(q, 99)); q = q - q.mean(); z = (q * np.hanning(len(q)) * np.exp(-2j * np.pi * f * (i + .5) / FS)).sum(); return np.angle(z) / 2 / np.pi, abs(z)
PIN = b"\7\0\0\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0"; NODE = b"This node is disabled and will not be called. Drag off pins to build functionality."; NODE2 = NODE.replace(b"called. ", b"called.\n")
if __name__ == "__main__":
    P = picture(); G = P.mean(3); print("PICTURE frames", len(P), "| red, green and blue differ by at most", (P.max(3) - P.min(3)).max(), "| brightest", P.max(), "| last frame brightest", P[-1].max(), "| first", P[0].max())
    d = np.abs(np.diff(G, axis=0)).mean((1, 2))
    for m in (1, 2, 4): i = np.flatnonzero(d > m) + 1; print("  steps with a mean change over", m, "levels:", len(i), "| by frame number divided by 4, remainder 0 to 3:", np.bincount(i % 4, minlength=4).tolist())
    print("  steps with no change at all:", (d == 0).sum(), "of", len(d), "| their remainder:", np.bincount((np.flatnonzero(d == 0) + 1) % 4, minlength=4).tolist(), "| part of all change at remainder 1: %.3f" % (d[(np.arange(1, len(P)) % 4) == 1].sum() / d.sum()))
    B = G > 76; h = np.array([50 - np.flatnonzero(b.any(1)).min() if b.any() else 0 for b in B]); s = B.sum((1, 2)) / 2500; print("  height of the light part, every 20 frames:", h[::20].tolist()); print("  share of light, every 20 frames:", s[::20].round(2).tolist())
    q = np.bincount(G.round().astype(int).ravel(), minlength=256) / G.size; w = np.cumsum(q); m = np.cumsum(q * np.arange(256)); v = (m[-1] * w - m) ** 2 / np.maximum(w * (1 - w), 1e-9); print("  brightness that parts light from dark best (Otsu):", v[:-1].argmax(), "| highest brightness of a frame, every 40:", G.max((1, 2))[::40].astype(int).tolist())
    j = [i for i in range(1, len(h)) if h[i] != h[i - 1]]; print("  height changes at frame:", [(i, int(h[i])) for i in j]); a = d[(np.arange(1, len(P)) % 4) == 1]; print("  the 152 steps at remainder 1: changed", (a > 0).sum(), ", over 1 level", (a > 1).sum())
    X = sound(); x = X[:, 0]; n = len(x); t = np.arange(n) / FS; print("SOUND %.3f s | average %.3f %.3f | swing %.3f | likeness of the channels %.4f" % (n / FS, *X.mean(0), x.std(), np.corrcoef(X.T)[0, 1]))
    D = X[:, 0] - X[:, 1]; print("  left minus right, swing for each second:", [round(D[k * FS:(k + 1) * FS].std(), 4) for k in range(21)]); print("  swing of the left for each second:", [round(x[k * FS:(k + 1) * FS].std(), 2) for k in range(21)])
    for a, b in ((.09, .76), (.8, 12.1), (12.14, 15.9), (15.9, 20.3)): w = x[int(a * FS):int(b * FS)] * 128 + 128; print("  %5.2f to %5.2f s: under 13 of 255 %.0f%% of the time, over 242 %.0f%%" % (a, b, 100 * (w < 13).mean(), 100 * (w > 242).mean()))
    print("RATE, from the moments of change")
    for a, b in ((.8, 12.1), (12.14, 15.9), (15.9, 20.3)):
        f, S = tone(x, a, b); near = lambda c: (f > c - 3) & (f < c + 3); around = lambda c: np.median(S[(abs(f - c) < 150)]); print("  %5.2f to %5.2f s:" % (a, b), "  ".join("near %.0f: %.3f, %.1f times" % (c, f[near(c)][S[near(c)].argmax()], S[near(c)].max() / around(c)) for c in (R, 2 * R)))
    ph = [(k, *clock(x, k, k + 1)) for k in range(1, 20)]; print("  place of the clock for each second (values, at 1,829.725):", [(k, round(p, 2)) for k, p, _ in ph])
    k = np.arange(1, 12); p = np.unwrap([q * 2 * np.pi for _, q, _ in ph[:11]]) / 2 / np.pi; print("  drift 1 to 12 s: %.4f values a second, so the rate is %.3f" % (np.polyfit(k, p, 1)[0], R + np.polyfit(k, p, 1)[0]))
    k = np.arange(16, 20); p = np.unwrap([q * 2 * np.pi for _, q, _ in ph[15:19]]) / 2 / np.pi; print("  drift 16 to 20 s: %.4f, rate %.3f" % (np.polyfit(k, p, 1)[0], R + np.polyfit(k, p, 1)[0]))
    print("LONE PEAKS: a height over 60 with 3 values of quiet (under a quarter of it) on both sides; its place between two ticks")
    z = at_rate(x, 0, 20.3, 16); i = np.flatnonzero((z[1:-1] >= z[:-2]) & (z[1:-1] > z[2:]) & (z[1:-1] > 60)) + 1; i = np.array([k for k in i if 56 < k < len(z) - 56 and max(z[k - 48:k - 18].max(), z[k + 18:k + 48].max()) < z[k] / 4]); u = i / 16 % 1; sec = i / 16 / R
    mid = lambda w: (np.angle(np.exp(2j * np.pi * u[w]).mean()) / 2 / np.pi) % 1; A, B2 = mid((sec > .8) & (sec < 12.1)), mid(sec > 15.9); off = lambda c: abs((u - c + .5) % 1 - .5)
    print("  first clock at %.2f, second at %.2f, apart %.2f of a value; so the tone at the rate falls to %.2f and the one at twice the rate to %.2f if both are equally strong" % (A, B2, (B2 - A) % 1, abs(np.cos(np.pi * (B2 - A))), abs(np.cos(2 * np.pi * (B2 - A)))))
    for a, b in ((.8, 12.1), (12.14, 15.9), (15.9, 20.3)): w = (sec > a) & (sec < b); print("  %5.2f to %5.2f s: %d peaks | within 0.12 of the first clock %.0f%%, of the second %.0f%% (chance 24%% each)" % (a, b, w.sum(), 100 * (off(A)[w] < .12).mean(), 100 * (off(B2)[w] < .12).mean()))
    rng = np.random.default_rng(1); print("TEXTS (likeness, 1 = identical)")
    def text(name, s, a, b, g=1., cut=None, k=300, mark=.95):
        z = at_rate(x, a, b); c = lay(z, played(s, g)); i = peaks(c, mark, 8 * len(s) // 2); parts = cut(s); o = []
        for _ in range(k): q = [parts[j] for j in rng.permutation(len(parts))]; o.append(lay(z, played((b" " if cut is words else b"").join(q), g)).max())
        r = {u: round(lay(z, played(s, g, r=u)).max(), 3) for u in (.98, .99, 1.01, 1.02)}; print("  %s: best %.3f | places over %.2f: %d at %s s | %d other orders: %.3f at most | wrong rates %s | played backwards %.3f" % (name, c.max(), mark, len(i), [round(a + j / 8 / R, 2) for j in i], k, max(o), r, lay(z, played(s[::-1], g)).max()))
    words = lambda s: s.split(b" "); letters = lambda s: [bytes([c]) for c in s]
    text("the joint, 33 bytes", PIN, .8, 12.1, cut=letters); text("'This node is disabled', 83 letters", NODE, 15.9, 20.3, 2.85, cut=words); text("the same with a line end in place of the space after 'called.'", NODE2, 15.9, 20.3, 2.85, cut=words); text("'Whether to sweep to the destination location'", b"Whether to sweep to the destination location", .8, 12.1, cut=words)
    I = next(l for l in open("analysis/hull-blueprint/index.txt") if l.startswith("{")).strip(); I = I.replace("...", ""); assert re.fullmatch(r'[\[\]{}":,\dtruefals]+', I); s = I.encode("utf-16-le"); z = at_rate(x, .05, .85); c = lay(z, played(s)); i = c.argmax(); e = np.abs(played(s) - z[i:i + 8 * (len(s) - 1) + 1][:len(played(s))]); o = max(lay(z, played("".join(np.array(list(I))[rng.permutation(len(I))]).encode("utf-16-le"))).max() for _ in range(300))
    print("  the search index, %d letters of two bytes: %.4f, from %.3f to %.3f s, middle distance %.1f of 255 | 300 other orders of its letters: %.3f at most | half a value late %.3f" % (len(I), c.max(), .05 + i / 8 / R, .05 + i / 8 / R + len(s) / R, np.median(e), o, c[i + 8]))
