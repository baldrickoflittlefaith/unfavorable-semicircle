"""run.py fire|brine|lock WORK: measures the video, then our own controls. Files: see sources.txt. Results to stdout, curves to WORK/CASE.npz."""
import sys, os, json, pickle, subprocess, numpy as np
from transfer import *
case, W = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); rng = np.random.default_rng(1)
load = lambda f, *o: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", *o, "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
def coded(x, R, codec, rate, ext, Rout=None):                                                         # through the video's own format and back
    g = .7 / np.abs(x).max(); f = f"{W}/control.{ext}"; ch = x.shape[1] if x.ndim == 2 else 1; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", str(ch), "-i", "-", "-c:a", codec, "-b:a", rate, *(["-ar", "48000"] if codec == "libopus" else ["-ar", "44100"]), f], input=(x * g).astype("<f4").tobytes(), check=True)
    y = load(f, "-ar", str(Rout or R), "-ac", str(ch)).reshape(-1, ch) / g; os.remove(f); y = np.r_[y, np.zeros((max(0, len(x) - len(y)), ch))][:len(x)]; q = x.reshape(len(x), -1)[:, 0]; N = 2 * len(x); c = np.fft.irfft(np.fft.rfft(y[:, 0], N) * np.conj(np.fft.rfft(q, N)), N); s = int(c.argmax()); s = s - N if s > N // 2 else s; return np.roll(y, -s, 0), s
if case == "fire":
    d = pickle.load(open(ROOT + "/analysis/season15/inputs/noise.pkl", "rb")); x = [v for m, v in d.items() if m.startswith("0ab8597b")][0]["a"].astype("f8")[:44100]; b = np.fromfile(ROOT + "/analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset", "u1").astype("f8") - 128; R, P = 44100, 8.82; p0 = 1606.
    S = [[(b[48 + s::2] - b[48:].mean(), p0, P)] for s in (0, 1)]; X = [x[:, 0], x[:, 1]]; parts = {"left": [0], "right": [1]}; win = [[(0, 44100)]] * 2; e = 0; df = 1 / 88200; n = int(1.35 / 2 / P / df); codec = ("aac", "128k", "m4a"); du = .02; names = ["the fire effect"]
if case == "brine":
    R, P = 44100, 8.82; a = load(ROOT + "/brine/BRINE 0-cSHu0M0jJRI.webm", "-ac", "2").reshape(-1, 2); x = a[:, 0] - .594 * a[:, 1]; K = np.load(W + "/brine_known.npz"); S = []; X = []; win = []
    for k in ("FileManager.js", "cm|closebrackets.js", "cm|codemirror.css", "cm|matchbrackets.js"): i, p, *v = K[k]; v = np.array(v); q = (i + p / 8) * P; o = int(q) - 400; T = int(len(v) * P) + 800; X.append(x[o:o + T]); S.append([(v - v.mean(), q - o, P)]); win.append([(400, T - 800)])
    parts = {"FileManager + closebrackets": [0, 1], "codemirror.css + matchbrackets": [2, 3]}; e = .1; df = 1 / 70000; n = int(1.35 / 2 / P / df); codec = ("libvorbis", "48k", "webm"); du = .02; names = ["BRINE 0"]
if case == "lock":
    R = 8000; T4 = 32000; x = np.fromfile(W + "/lockL_8000.f32", "<f4").astype("f8"); hs = np.fromfile(sys.argv[3], "u1").astype("f8"); dm = np.fromfile(sys.argv[4], "u1").astype("f8"); P1, P2 = 32 / 6, 32.697826 / 6; top = 11236451
    h = hs[top - 2466600 - 5:top][::-1]; d = dm[::-1][:2412000]; X = [x]; S = [[(h - h.mean(), 0., P1), (d - d.mean(), 21119.68, P2)]]; parts = {"100 to 870 s": [(a, T4) for a in range(100 * R, 866 * R, T4 // 2)], "870 to 1,640 s": [(a, T4) for a in range(870 * R, 1636 * R, T4 // 2)]}; e = .5; df = 1 / 32000; n = int(1.35 / 2 / P1 / df); codec = ("libopus", "170k", "webm"); du = .01; names = ["Hearthstone.exe", "DOOM3.exe"]
f = df * np.arange(n) if case in ("fire", "brine", "lock") else None
def measure(X, S, parts, back=False):
    """curves for each half and the whole: name -> [ (c, dB, weight, delay) for each layer ]"""
    G = {}; rev = lambda s: [(z[::-1], p, P) for z, p, P in s] if back else s
    for name, it in parts.items():
        if case == "lock": G[name] = gather(X[0], rev(S[0]), it, 0, df, n, e)
        else: q = [gather(X[i], rev(S[i]), win[i], 0, df, n, e) for i in it]; G[name] = tuple(sum(v) for v in zip(*q))
    G["whole"] = tuple(sum(v) for v in zip(*G.values())); out = {}
    for name, (A, B, C) in G.items(): h, w = solve(A, B); out[name] = [bins(h[:, j], w[:, j], f, S[0][j][2], du)[:2] + (w[:, j],) + bins(h[:, j], w[:, j], f, S[0][j][2], du)[2:] for j in range(len(S[0]))]
    return out
def judge(M, F, tag, show=True):
    out = {}
    for part in M:
        for j, (c, m, w, t) in enumerate(M[part]):
            fl = float(dB(np.sqrt(np.mean(F[part][j][1][(c > .3)] ** 2)))); cand = {r: smear(r, w, f, S[0][j][2], du) for r in RULES}; r = fit(c, dB(m), fl, cand); o = sorted(r, key=lambda q: r[q][0]); base = np.median(dB(m)[(c >= .1) & (c <= .4)]); out[part, j] = {q: r[q][0] for q in o}
            if show: print(f"{tag} | {names[j]} | {part}: floor {fl - base:.1f} dB; -3 dB at u = {falls(c, dB(m), -3.0103):.4f}, -6 at {falls(c, dB(m), -6):.4f}, -20 at {falls(c, dB(m), -20):.4f}; delay {t:.2f} samples | d (dB):", "; ".join(f"{q.split(' (')[0]} {r[q][0]:.2f}" for q in o), flush=True)
    return out
def ours(rule, z, p0, rate, N):                                                                      # p0 whole
    opt = {"libsoxr best (Audacity export; SoX -v)": "resampler=soxr:precision=28", "libsoxr high (SoX -h, its default)": "resampler=soxr:precision=20", "swresample default (FFmpeg)": "resampler=swr"}.get(rule)
    if not opt: return synth(rule, z, p0, R / rate, N)
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(rate), "-ac", "1", "-i", "-", "-af", f"aresample={R}:" + opt, "-f", "f64le", "-"], input=np.asarray(z, "<f8").tobytes(), capture_output=True, check=True).stdout, "<f8"); x = np.zeros(N); a = max(0, p0); q = y[a - p0:a - p0 + N - a]; x[a:a + len(q)] = q; return x
def controls(M):
    """chunks of the video: what is left when the file is taken out, played backwards, + the file made by each rule"""
    if case == "lock": ch = [(x[a * R:(a + 200) * R], [(z[int((a * R - p) / P) - 300:int(((a + 200) * R - p) / P) + 300], p + (int((a * R - p) / P) - 300) * P - a * R, P) for z, p, P in S[0]], [(t, T4) for t in range(0, 196 * R + 1, T4 // 2)]) for a in (260, 1240)]
    else: ch = [(X[i], S[i], win[i]) for i in range(len(X))]
    rates = [round(R / P) for _, _, P in ch[0][1]]; left = []; gains = []
    for v, L, w in ch:
        Y = []
        for j, (z, p, P) in enumerate(L): c, m, wt, t = M["whole"][j]; u = np.arange(0, 1.4, .0005); CURVES["measured"] = np.interp(u, c, np.where(c < 1, m, 0)) / np.median(m[(c > .15) & (c < .5)]); Y.append(synth_curve(z, p + t, P, len(v)))
        g = np.linalg.lstsq(np.stack(Y, 1), v, rcond=None)[0]; r = v - np.stack(Y, 1) @ g; left.append(r[::-1]); gains.append(np.abs(g))
    print("share of the sound left when the file is taken out:", *(f"{l.std() / v.std():.2f}" for l, (v, _, _) in zip(left, ch))); table = {}
    for rule in RULES:
        Q = []; LL = []
        for (v, L, w), l, g in zip(ch, left, gains):
            q = l.copy(); lay = []
            for (z, p, P), r, a in zip(L, rates, g): q += a * ours(rule, z, int(round(p)), r, len(v)); lay.append((z, float(round(p)), R / r))
            Q.append(q); LL.append(lay)
        if case == "fire": y, s = coded(np.stack(Q, 1), R, *codec); Y = [y[:, 0], y[:, 1]]; wn = win
        else: b = np.cumsum([0] + [len(q) for q in Q]); y, s = coded(np.concatenate(Q), R, *codec); Y = [y[b[i]:b[i + 1], 0] for i in range(len(Q))]; wn = [c[2] for c in ch]
        def meas(back):
            G = None
            for v, L, w in zip(Y, LL, wn): r = gather(v, [(z[::-1] if back else z, p, P) for z, p, P in L], w, 0, df, n, e); G = r if G is None else tuple(a + b for a, b in zip(G, r))
            h, w_ = solve(G[0], G[1]); return {"whole": [bins(h[:, j], w_[:, j], f, LL[0][j][2], du)[:2] + (w_[:, j],) + bins(h[:, j], w_[:, j], f, LL[0][j][2], du)[2:] for j in range(len(L))]}
        m = meas(False); table[rule] = judge(m, meas(True), "OURS by " + rule); table[rule]["curve"] = [(c, v) for c, v, _, _ in m["whole"]]
    for j in range(len(names)):
        T = {a: table[a]["whole", j] for a in RULES}; ok = {a: min(T[a], key=T[a].get) for a in RULES}; print(f"{names[j]}: control named right:", sum(ok[a] == a for a in RULES), "of", len(RULES), "| wrong:", [(a.split(" (")[0], ok[a].split(" (")[0]) for a in RULES if ok[a] != a])
        sep = lambda a, b: T[a][b] >= 2 * T[a][a] and T[a][b] >= T[a][a] + .3; R_ = list(RULES); print("   pairs NOT told apart:", "; ".join(f"{a.split(' (')[0]} / {b.split(' (')[0]}" for i, a in enumerate(R_) for b in R_[i + 1:] if not (sep(a, b) and sep(b, a))))
    return table
if __name__ == "__main__":
    M = measure(X, S, parts); F = measure(X, S, parts, True); D = judge(M, F, "VIDEO"); keep = {"video|%s|%d|%s" % (p, j, k): v for p in M for j in range(len(names)) for k, v in zip(("c", "m", "w"), M[p][j])}; keep.update({"floor|%s|%d" % (p, j): F[p][j][1] for p in F for j in range(len(names))}); np.savez_compressed(f"{W}/{case}.npz", **keep); 
    if case == "lock": q = {"%d to %d s" % (a, a + 200): [((a * R) + t, T4) for t in range(0, 196 * R + 1, T4 // 2)] for a in (260, 1240)}; judge(measure(X, S, q), measure(X, S, q, True), "VIDEO, the stretches of the controls")
    T = controls(M); pickle.dump((D, T), open(f"{W}/{case}_d.pkl", "wb"))
