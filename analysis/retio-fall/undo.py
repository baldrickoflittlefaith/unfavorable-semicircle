"""undo.py RECORD SCRATCH SPEECH.wav > undo.txt : step 2. The fall undone by resampling (R) and by pitch alone (P); the right course against wrong ones. Writes the corrected layers and our own controls to SCRATCH, and three clips here.
The pitch at 5 s is taken as the layer's own: at every later moment it is brought back to it. SPEECH: a person reading aloud (LibriVox), OURS, a measure of reach only."""
from base import *; import os; from scipy.interpolate import UnivariateSpline
W = sys.argv[2]; rng = np.random.default_rng(7); A = np.genfromtxt("analysis/retio-fall/course.tsv", names=True); OUT = "analysis/retio-fall/"
def smooth(k):
    t, p, e = A["middle_s"][k], A["fallen_semitones"][k], np.maximum(A["error"][k], .1); s = UnivariateSpline(t, p, w=1 / e, k=3, s=len(t) * 1.5); q0, q1 = s(5.), s(200.)
    def c(x): x = np.asarray(x, float); y = s(np.clip(x, 5, 200)); return y + np.where(x > 200, (x - 200) * s.derivative()(200.), 0) + np.where(x < 5, (x - 5) * s.derivative()(5.), 0) - q0
    return c
kn = A["known"] > 0; ev = (np.arange(len(A)) % 2 == 0); full, half = smooth(kn), smooth(kn & ev)
def lin(x, c, up=True):
    """resampled so that a sound fallen by c(t) semitones is level: new time = sum of 2^(-c/12); up=False does the opposite (makes a level sound fall)"""
    g = np.arange(0, len(x) / R + .01, .01); r = 2 ** (-np.clip(c(g), -40, 40) / 12); tau = np.r_[0, np.cumsum((r[1:] + r[:-1]) / 2) * .01]
    if up: n = int(tau[-1] * R); s = np.interp(np.arange(n) / R, tau, g) * R; return np.interp(s, np.arange(len(x)), x), tau        # x holds nothing above 760 Hz, so straight lines between samples are exact to 0.2%
    n = len(x); s = np.interp(np.arange(n) / R, g, tau) * R; return np.interp(s, np.arange(n), x, right=0), tau
def pitch_only(y, src, dst, n):
    """a resampled sound put back to another time without a change of pitch: the moment src (s) of y goes to dst (rubberband, time map)"""
    from scipy.io import wavfile as wf; wf.write(W + "/_i.wav", R, (y / (np.abs(y).max() + 1e-9) * .5).astype("f4")); k = np.arange(25, len(src) - 1, 25); a, b = np.round(src[k] * R).astype(int), np.round(dst[k] * R).astype(int); q = a < len(y)
    open(W + "/_m.txt", "w").write("".join("%d %d\n" % z for z in zip(a[q], b[q]))); subprocess.run(["rubberband", "-q", "-D", "%.6f" % (n / R), "-M", W + "/_m.txt", W + "/_i.wav", W + "/_o.wav"], check=True); o = wf.read(W + "/_o.wav")[1].astype(float); return np.r_[o, np.zeros(n)][:n]
def pic(y, hop, lo=60., per=48, oc=8, n=8192):
    k = np.arange(0, len(y) - n, hop); g = lo * 2 ** (np.arange(per * oc) / per); i = g * n / R; w = np.hanning(n); return np.stack([np.log(np.interp(i, np.arange(n // 2 + 1), np.abs(np.fft.rfft(y[j:j + n] * w)) ** 2) + 1e-7) for j in k]).T, (k + n / 2) / R, g
def level(y, tau, c0, a, b):
    """pitch of the pair of notes within an octave, in blocks of 4 s of the video (the odd ones); in semitones, unwrapped about its circular mean"""
    L, tt, g = pic(y, 2048); src = np.interp(tt, tau, np.arange(len(tau)) * .01); r = np.interp(src, np.arange(len(tau)) * .01, 1 / np.gradient(tau, .01)); out = []
    for s in range(a + 4 - a % 8, b, 8):
        k = (src >= s) & (src < s + 4)
        if k.sum() < 3: continue
        rr = np.median(r[k]); m = L[:, k].mean(1); m = m - gf(m, 20); m[(g < 115 * rr) | (g > 620 * rr)] = np.nan; h = np.nanmean(m.reshape(-1, 48), 0); d = gf(h, 1, mode="wrap"); d = d + np.roll(d, 8); out.append((s + 2, np.nanargmax(d) / 4))
    out = np.array(out); z = np.exp(2j * np.pi * out[:, 1] / 12); m = np.angle(z.mean()) / 2 / np.pi * 12; out[:, 1] = (out[:, 1] - m + 6) % 12 - 6; return out
def agree(y, tau, a, b):
    """likeness of the straightened picture with itself 1 to 20 s later (time of the video), the steady part removed"""
    L, tt, g = pic(y, 2048); src = np.interp(tt, tau, np.arange(len(tau)) * .01); T = np.arange(a, b, .1); Q = np.stack([np.interp(T, src, l) for l in L]); lev = L.max(); c = Q - gf(Q, 16, axis=0); M = np.zeros(Q.shape, bool); r = np.interp(T, np.arange(len(tau)) * .01, 1 / np.gradient(tau, .01))
    for j in range(len(T)): M[:, j] = (g > 110 * r[j]) & (g < 650 * r[j])
    c = np.where(M, c, 0); s = []
    for d in (10, 20, 40, 70, 100, 150, 200): x, z, w = c[:, :-d], c[:, d:], M[:, :-d] & M[:, d:]; s.append((x * z).sum() / np.sqrt((x * x * w).sum() * (z * z * w).sum() + 1e-9))
    return np.mean(s)
def rates(x, c, bl=8., a=2., b=202., lines=False):
    """2b: spectra of loudness changes in blocks of the video, four bands that move with the layer; likeness when scaled by r^b"""
    w0 = np.hanning(2048); t = np.arange(0, len(x) - 2048, 441); f = np.arange(40) * R / 2048; P = np.stack([np.abs(np.fft.rfft(x[i:i + 2048] * w0)[:40]) ** 2 for i in t]).T; t = (t + 1024) / R; r = 2 ** (c(t) / 12); ed = np.geomspace(110, 650, 5); fs = 100.; V = np.geomspace(.6, 16, 96); st = np.log(V[1] / V[0]); S, rk = [], []
    for s in np.arange(a, b - bl + .1, bl):
        k = (t >= s) & (t < s + bl); m = 0
        for e0, e1 in zip(ed, ed[1:]): e = np.log(P[(f >= e0) & (f < e1)][:, k].mean(0) + 1e-9); e = e - np.polyval(np.polyfit(np.arange(len(e)), e, 2), np.arange(len(e))); q = np.abs(np.fft.rfft(e * np.hanning(len(e)), 8192)) ** 2; m = m + gf(np.interp(V, np.fft.rfftfreq(8192, 1 / fs), q), 3) / q.sum()
        m = np.log(m); S.append(m - np.polyval(np.polyfit(np.log(V), m, 1), np.log(V))); rk.append(np.log(2 ** (c(s + bl / 2) / 12)))
    S, rk = np.array(S), np.array(rk); S -= S.mean() ; B = np.arange(-1, 2.01, .1)
    def score(rk, b):
        sh = np.round(rk * b / st).astype(int); sh -= sh.min(); Q = np.full((len(S), len(V) + sh.max()), np.nan)
        for i, h in enumerate(sh): Q[i, h:h + len(V)] = S[i]                                   # a detail at rate v in the video had rate v * r^b in the source
        n = np.isfinite(Q).sum(0); u = n > 2; Z = np.where(np.isfinite(Q[:, u]), Q[:, u], 0); tot = Z.sum(0); return ((tot ** 2 - (Z ** 2).sum(0)) / (n[u] - 1)).sum() / (Z ** 2).sum()
    v = np.array([score(rk, b) for b in B]); d = score(rk, 1) - score(rk, 0); z = np.array([(lambda q: score(q, 1) - score(q, 0))(rng.permutation(rk)) for _ in range(300)]); return B[v.argmax()], score(rk, 0), score(rk, 1), v.max(), d, z.mean(), z.std()
def tell(n, u): print("  %-46s best b %+.1f (%.3f); pitch alone %.3f, resampled %.3f; difference %+.3f, shuffled %+.3f +- %.3f, %+.1f spreads" % (n, u[0], u[3], u[1], u[2], u[4], u[5], u[6], (u[4] - u[5]) / u[6])); sys.stdout.flush()
shift = lambda c, d: (lambda s: c(np.asarray(s, float) + d) - c(5. + d))
wrong_courses = {"right": half, "no correction": lambda s: 0 * half(s), "reversed": lambda s: -half(s), "half as steep": lambda s: .5 * half(s), "shifted by 20 s": shift(half, -20.), "one and a half as steep": lambda s: 1.5 * half(s)}
if __name__ == "__main__":
    z = np.load(W + "/layer.npz"); Z, G, Gw = (z[k] for k in ("Z", "G", "Gw")); a, rec = load(sys.argv[1]); lay = inv(Z * G, len(a)); lay = np.r_[lay, np.zeros(len(a) - len(lay))]; low = lambda x: sosfiltfilt(butter(8, 760, fs=R, output="sos"), x); lay, rec = low(lay), low(rec)
    print("the course used: semitones fallen since 5 s: " + " ".join("%d:%.1f" % (s, full(s)) for s in range(5, 206, 20)) + " | knots by even blocks alone differ by at most %.2f" % np.abs(full(np.arange(5, 200)) - half(np.arange(5, 200))).max())
    wrong = wrong_courses
    print("2a, 2c. course from the even blocks; notes measured on the odd ones, 100 to 200 s")
    V = Z * G; e = np.sqrt((np.abs(V) ** 2).mean(1)); e = gf(e, 2) + 1e-9; fq = np.arange(len(e)) * R / N; white = inv(V / e[:, None] * ((fq > 105) & (fq < 690))[:, None], len(a)); del V
    for n, c in wrong.items():
        y, tau = lin(white, c); q = level(y, tau, c, 100, 200); m = np.median(q[:, 1]); print("  %-24s notes: spread %.2f st, middle distance %.2f st, within 0.5 st %d of %d | agreement with itself 2-94 s %.3f, 96-202 s %.3f" % (n, q[:, 1].std(), np.median(np.abs(q[:, 1] - m)), (np.abs(q[:, 1] - m) < .5).sum(), len(q), agree(y, tau, 2, 94), agree(y, tau, 96, 202))); sys.stdout.flush()
    print("2b. rates of the loudness changes: 1 = stretched with the pitch, 0 = pitch alone")
    sp = snd(sys.argv[3]); sp = np.tile(sp, int(np.ceil(len(a) / len(sp))))[:len(a)]; fr, tau = lin(sp, full, up=False); g = np.arange(len(tau)) * .01
    n1 = int(tau[-1] * R); fa, _ = lin(np.r_[pitch_only(sp, g, tau, n1), np.zeros(len(a))][:len(a)], full, up=False)      # its own time kept, falling in pitch only
    np.savez(W + "/ours.npz", fr=fr.astype("f4"), fa=fa.astype("f4")); bp = lambda x: sosfiltfilt(butter(4, [100, 700], "band", fs=R, output="sos"), x)
    for n, x in (("the layer", lay), ("the layer, only filtered", inv(Z, len(a))), ("the record alone (pitch alone expected)", rec), ("mask laid 10 s wrong", inv(Z * Gw, len(a))), ("OURS: falling reading, resampled", bp(fr)), ("OURS: the same reading, falling in pitch alone", bp(fa))):
        x = np.r_[x, np.zeros(len(a))][:len(a)]; tell(n + ", 2-202 s", rates(x, full)); tell("    96-202 s", rates(x, full, a=96.)); 
    y, tau = lin(lay, full); np.savez(W + "/corrected.npz", R=y.astype("f4"), P=pitch_only(y, tau, g, len(a)).astype("f4"), tau=tau); yy, _ = lin(rec, full); np.savez(W + "/record_corrected.npz", R=yy.astype("f4"), P=pitch_only(yy, tau, g, len(a)).astype("f4"))
    print("corrected layer: %.1f s by resampling, %.1f s by pitch alone" % (len(y) / R, len(a) / R))
