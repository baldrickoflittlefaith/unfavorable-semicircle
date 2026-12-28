"""C1 and C3: known recordings laid along RAPID as waves, at 6,932 speeds.  PYTORCH -B analysis/rapid-words/waves.py WORK search | plant | controls | repeats    (plant needs scipy and ffmpeg only; run order: search, plant, controls, repeats)"""
import sys, json, os, numpy as np; W, MODE = sys.argv[1:3]; SR = 10000; N = 1 << 19; L = 48; LO, HI = 100, 4800; STEP = 4e-4
LEV = {12: 0, 0: 1, -6: 2, -12: 3, -18: 4, -24: 5}; EXTRA = {6: 10, 3: 11}       # level in dB: number of the seed; EXTRA was added afterwards ("plant extra", "controls extra")
SPEEDS = np.exp(np.arange(np.log(.25), np.log(4) + STEP, STEP)); CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; NAMES = list(CH) + [f"ZUFCHO {i}" for i in range(1, 6)]
seg = json.load(open("viewer/review/segments.json")); voice = np.load("analysis/voice-hunt/inputs/voice-reading-16k.npy").astype(np.float64).ravel()
def ff(p, ch, sr, extra=()): import subprocess; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-map", "0:a:0", *extra, "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, ch).astype(float)
def fade(c, n=80): c = c - c.mean(); w = .5 - .5 * np.cos(np.pi * np.arange(n) / n); c[:n] *= w; c[-n:] *= w[::-1]; return c / c.std()
def refs(voice=voice):
    c = [fade(voice[max(0, int((s["start"] - .03) * 16000)):int((s["start"] + max(s["length"], .3) + .05) * 16000)]) for s in seg]; assert "".join(s["letter"] for s in seg) == CH
    z = ff("one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm", 2, 16000)[:, 0]; X = np.fft.rfft(z); X[np.fft.rfftfreq(len(z), 1 / 16000) < 150] = 0; z = np.fft.irfft(X, len(z)); return c + [fade(z[int((.4 + .452 * i) * 16000):int((.4 + .452 * i + .452) * 16000)]) for i in range(5)]
def other(c, order): n = len(c) // 8; return np.concatenate([fade(c[k * n:k * n + n], 30) for k in order])
ORD = [(3, 6, 1, 4, 7, 2, 0, 5), (5, 2, 7, 0, 3, 6, 4, 1)]
if MODE == "plant":
    sys.path.insert(0, "analysis/rapid-words"); _a = sys.argv; import model as O; from scipy.signal import butter, sosfiltfilt; import strokes as K
    P = json.load(open(W + "/model.json")); J = json.load(open(W + "/strokes.json")); t = np.array(J["t"]); C = refs()[:36]; rows = []; S0 = O.SR; os.makedirs(W + "/plant", exist_ok=True); bp = butter(4, (LO, HI), "band", fs=S0, output="sos"); mid = (t[1:] + t[:-1]) / 2
    X_ = len(sys.argv) > 3; U = EXTRA if X_ else LEV
    for lev, li in U.items():
        got = 0
        for f in range(13):
            rng = np.random.default_rng(1000 * li + f); z = O.filt(O.noise(rng), P["eq"]); zb = sosfiltfilt(bp, z).std(); gain = np.ones(len(z)); add = np.zeros(len(z)); it = []
            for q in range(8):
                if got == 100: break
                c = int(rng.integers(36)); s = float(np.exp(rng.uniform(np.log(.25), np.log(4)))); d = int(rng.integers(2)); w = C[c]; n = int(len(w) / 16000 / s * S0); X = np.fft.rfft(w); k = min(len(X), int(.5 * n)); Y = np.zeros(n // 2 + 1, complex); Y[:k] = X[:k]; w = np.fft.irfft(Y, n)
                pad = np.pad(w[::-1] if d else w, 4000); w = sosfiltfilt(bp, pad)[4000:-4000]; w = w / w.std() * zb * 10 ** (lev / 20); m = mid[(mid >= q * 6) & (mid < q * 6 + 6 - n / S0)]; u = float(m[0]) if len(m) else q * 6 + .5; a = int(u * S0); add[a:a + n] += w; gain[a:a + n] = 1 / np.sqrt(1 + 10 ** (lev / 10)); it.append((lev, f, c, s, d, u, n / S0)); got += 1
            y = O.cut((z + add) * gain, O.strokes(t), 5000 + 100 * li + f, P["g"], P["a"]); y.astype("<f4").tofile(f"{W}/plant/{lev}_{f}.f32"); rows += it; print(lev, f, flush=True)
    json.dump(rows, open(W + ("/plant-extra.json" if X_ else "/plant.json"), "w")); sys.exit()
import torch; D = "cuda"; torch.backends.cuda.cufft_plan_cache[0].max_size = 4; fr = torch.fft.rfftfreq(N, 1 / SR).to(D); BD = ((fr > LO) & (fr < HI)).float()
def down(x, sr=44100):                     # to 10,000 a second
    n = len(x); m = int(round(n * SR / sr)); X = np.fft.rfft(x)[:m // 2 + 1]; return np.fft.irfft(X, m) * m / n
class Host:
    def __init__(s, x):
        x = torch.tensor(x - x.mean(), dtype=torch.float32, device=D); X = torch.fft.rfft(x, N); p = X.abs() ** 2; q = torch.nn.functional.avg_pool1d(p[None, None], 2049, 1, 1024, count_include_pad=False)[0, 0]; s.Wt = BD / (q + 1e-6 * q.max()).sqrt(); s.X = X * s.Wt; y = torch.fft.irfft(s.X, N); s.c = torch.cat([torch.zeros(1, device=D, dtype=torch.float64), (y.double() ** 2).cumsum(0)]); s.n = len(x)
    def run(s, F, LN):                      # F: raw spectra of templates; gives fwd and rev likeness, place = start: (2, templates, n)
        G = F * s.Wt; e = (G.abs() ** 2).sum(1) * 2 / N; out = torch.zeros((2, len(F), s.n), device=D)
        for d in (0, 1):
            c = torch.fft.irfft(s.X * (G if d else G.conj()), N).abs()
            for i, n in enumerate(LN):
                m = s.n - n; v = c[i, n - 1:n - 1 + m] if d else c[i, :m]; out[d, i, :m] = v / ((s.c[n:n + m] - s.c[:m]).float() * e[i]).sqrt().clamp_min(1e-9)
        return out
UPS = 4
class Bank:
    def __init__(s, C): s.L = [len(c) for c in C]; M = max(s.L) + 64; s.M = M; s.F = torch.fft.rfft(torch.tensor(np.array([np.pad(c, (32, M - 32 - len(c))) for c in C]), dtype=torch.float32, device=D)); s.f = torch.fft.rfftfreq(M, 1 / 16000).to(D)
    def at(s, sp):
        G = s.F * (s.f * sp < 4950); u = torch.fft.irfft(torch.nn.functional.pad(G, (0, s.M * UPS // 2 + 1 - G.shape[1])), s.M * UPS); LN = [int(l / 16000 / sp * SR) for l in s.L]; p = (torch.arange(max(LN), device=D, dtype=torch.float64) * sp / SR * 16000 + 32) * UPS; i = p.long().clamp(max=s.M * UPS - 2); w = (p - i).float(); T = u[:, i] * (1 - w) + u[:, i + 1] * w
        for k, n in enumerate(LN): T[k, n:] = 0
        return torch.fft.rfft(T, N), LN
def rapid(kind="webm"):
    if kind == "webm": return down(np.fromfile(W + "/rapid-webm.f32", "<f4").astype(float)[44100:49 * 44100])
    return down(np.fromfile(W + "/rapid-mp4.f32", "<f4").reshape(-1, 2)[:, 0 if kind == "left" else 1].astype(float)[44100:49 * 44100])
def sweep(B, hosts, speeds):
    nt = len(B.L); R = {h: (np.zeros((len(speeds), 2, nt), "f4"), np.zeros((len(speeds), 2, nt), "f4"), np.zeros((len(speeds), 2), "f4")) for h in hosts}
    for k, sp in enumerate(speeds):
        F, LN = B.at(sp)
        for h, H in hosts.items(): o = H.run(F, LN); v, a = o.max(2); R[h][0][k] = v.cpu(); R[h][1][k] = a.cpu() / SR; R[h][2][k] = o[:, :36].amax(1).reshape(2, L, SR).amax(2).mean(1).cpu()
        if k % 500 == 0: print(k, f"{sp:.3f}", file=sys.stderr, flush=True)
    return R
if MODE == "search":
    C = refs(); H = {k: Host(rapid(k)) for k in ("webm", "left", "right")}; out = {}
    for name, T in (("true", C), ("false1", [other(c, ORD[0]) for c in C]), ("false2", [other(c, ORD[1]) for c in C])):
        for h, r in sweep(Bank(T), H if name == "true" else {"webm": H["webm"]}, SPEEDS).items(): out.update({f"{name}_{h}_v": r[0], f"{name}_{h}_p": r[1], f"{name}_{h}_b": r[2]})
    np.savez(W + "/waves.npz", **out); b1 = 1.05 * max(out["false1_webm_v"].max(), out["false2_webm_v"].max()); b2 = 1.05 * max(out["false1_webm_b"].max(), out["false2_webm_b"].max()); json.dump([float(b1), float(b2)], open(W + "/bounds.json", "w"))
    print(f"{len(SPEEDS)} speeds, 2 directions, {len(C)} references. Highest false value: order 1 {out['false1_webm_v'].max():.4f}, order 2 {out['false2_webm_v'].max():.4f}; bound {b1:.4f}\nmean of 48 blocks: false {out['false1_webm_b'].max():.4f}, {out['false2_webm_b'].max():.4f}; bound {b2:.4f}")
    for h in ("webm", "left", "right"):
        v, p, b = (out[f"true_{h}_{k}"] for k in "vpb"); i = np.unravel_index(b.argmax(), b.shape); print(f"{h}: highest {v.max():.4f}, {int((v > b1).sum())} over the bound; blocks, highest {b.max():.4f} at speed {SPEEDS[i[0]]:.4f} {'backwards' if i[1] else 'forwards'}: {'PASSES' if b.max() > b2 else 'not over the bound'}")
        for j in np.argsort(v.ravel())[::-1][:8]: k, d, c = np.unravel_index(j, v.shape); print(f"   {v[k, d, c]:.4f} {NAMES[c]} at {p[k, d, c] + 1:.2f} s, speed {SPEEDS[k]:.4f} {'backwards' if d else 'forwards'}")
    print("by speed, highest true / false:", "; ".join(f"{a:g} to {e:g}: {out['true_webm_v'][q].max():.3f} / {max(out['false1_webm_v'][q].max(), out['false2_webm_v'][q].max()):.3f}" for a, e in ((.25, .5), (.5, 1), (1, 2), (2, 4)) for q in [(SPEEDS >= a) & (SPEEDS < e * 1.0001)]))
    q = np.abs(np.log(SPEEDS)) < .0021; print("at normal speed, within 0.2%:", f"{out['true_webm_v'][q].max():.3f}")
if MODE == "controls":
    B = Bank(refs()[:36]); b1 = json.load(open(W + "/bounds.json"))[0]; X_ = "-extra" if len(sys.argv) > 3 else ""; rows = json.load(open(f"{W}/plant{X_}.json")); res = []; H = None; key = None
    for lev, f, c, s, d, u, n in rows:
        if key != (lev, f): H = Host(down(np.fromfile(f"{W}/plant/{lev}_{f}.f32", "<f4").astype(float))); key = (lev, f)
        best = (0, 0, 0, 0, 0)
        for sp in SPEEDS[np.abs(np.log(SPEEDS / s)) <= .001]:
            F, LN = B.at(sp); a = max(0, int((u - .1) * SR)); o = H.run(F, LN)[:, :, a:int((u + .1) * SR)]; v, i = o.flatten(1).max(1); dd = int(v.argmax()); cc = int(i[dd]) // o.shape[2]
            if float(v[dd]) > best[0]: oo = o[dd].amax(1); oo[cc] = 0; best = (float(v[dd]), cc, dd, float(oo.max()), sp)
        res.append((lev, s, best[0] > b1 and best[1] == c and best[2] == d, best[0], best[1] == c and best[2] == d, best[3]))
    json.dump([[float(v) for v in r] for r in res], open(f"{W}/controls{X_}.json", "w")); r = np.array(res, float); print(f"bound {b1:.4f}. Level: found of 100 (the right character is the best at its place, bound or not; middle value; middle value of the second best) | by speed 1/4-1/2, 1/2-1, 1-2, 2-4")
    for lev in (EXTRA if X_ else LEV):
        q = r[r[:, 0] == lev]; print(f"{lev:+d} dB: {int(q[:, 2].sum())} of {len(q)} ({int(q[:, 4].sum())}; {np.median(q[:, 3]):.3f}; {np.median(q[:, 5]):.3f}) |", ", ".join(f"{int(z[:, 2].sum())}/{len(z)}" for a in (.25, .5, 1, 2) for z in [q[(q[:, 1] >= a) & (q[:, 1] < 2 * a)]]))
DBL = [(.25, .5), (.5, 1), (1, 2), (2, 4.01)]
if MODE == "others":                        # second kind of false references: whole pieces of other people's speech
    import others; Z = np.load(W + "/waves.npz"); H = {"webm": Host(rapid())}; v, b = [], []
    for k in range(3): r = sweep(Bank(refs(others.make(W, k))[:36]), H, SPEEDS)["webm"]; v.append(r[0]); b.append(r[2])
    np.savez(W + "/others.npz", v=np.array(v), b=np.array(b)); BB = []
    for a, e in DBL:
        q = (SPEEDS >= a) & (SPEEDS < e); fv = [x[q].max() for x in v]; fb = [x[q].max() for x in b]; BB.append((a, 1.05 * float(max(fv)), 1.05 * float(max(fb)))); t = Z["true_webm_v"][q][:, :, :36]; tb = Z["true_webm_b"][q]
        print(f"speed {a} to {min(e, 4)}: other voices {np.round(fv, 4).tolist()}, bound {BB[-1][1]:.4f}; the usual voice {t.max():.4f} ({'PASSES' if t.max() > BB[-1][1] else 'no'}), ZUFCHO {Z['true_webm_v'][q][:, :, 36:].max():.4f} | blocks: {np.round(fb, 4).tolist()}, bound {BB[-1][2]:.4f}; usual voice {tb.max():.4f} ({'PASSES' if tb.max() > BB[-1][2] else 'no'}), MP4 left {Z['true_left_b'][q].max():.4f}")
    json.dump(BB, open(W + "/bounds2.json", "w"))
if MODE == "table":                         # controls counted with the bounds of `others`; how sharp a find is in speed
    BB = json.load(open(W + "/bounds2.json")); r = np.array(json.load(open(W + "/controls.json")) + (json.load(open(W + "/controls-extra.json")) if os.path.exists(W + "/controls-extra.json") else []), float); bd = np.array([[b for a, b, _ in BB if s >= a - 1e-9][-1] for s in r[:, 1]]); f = (r[:, 3] > bd) & (r[:, 4] > 0); print("controls with the bounds for each doubling: found of 100 | by speed 1/4-1/2, 1/2-1, 1-2, 2-4")
    for lev in (12, 6, 3, 0, -6, -12, -18, -24): q = r[:, 0] == lev; print(f"{lev:+d} dB: {int(f[q].sum())} of {int(q.sum())} |", ", ".join(f"{int(f[z].sum())}/{int(z.sum())}" for a in (.25, .5, 1, 2) for z in [q & (r[:, 1] >= a) & (r[:, 1] < 2 * a)]))
    B = Bank(refs()[:36]); near = SPEEDS
    def width(H, c, d, u, s):
        q = SPEEDS[np.abs(np.log(SPEEDS / s)) < .05]; v = []
        for sp in q: F, LN = B.at(sp); o = H.run(F[c:c + 1], [LN[c]])[d, 0]; v.append(float(o[max(0, int((u - .02) * SR)):int((u + .02) * SR)].max()))
        v = np.array(v); return v.max(), float((v > .9 * v.max()).mean() * 10)
    Z = np.load(W + "/waves.npz"); v = Z["true_webm_v"][:, :, :36]; k, d, c = np.unravel_index(v.argmax(), v.shape); u = Z["true_webm_p"][k, d, c]; m, w = width(Host(rapid()), c, d, u, SPEEDS[k]); print(f"RAPID, highest: {CH[c]} at {u + 1:.2f} s, speed {SPEEDS[k]:.3f}: {m:.3f}; speeds with 90% of it span {w:.2f}% (of 10% looked at)")
    rows = json.load(open(W + "/plant.json")); g = []; key = None
    for i, (lev, f0, c, s, d, u, n) in enumerate(rows):
        if lev != 12 or not (2.5 < s < 4) or not f[i]: continue
        if key != (lev, f0): H = Host(down(np.fromfile(f"{W}/plant/{lev}_{f0}.f32", "<f4").astype(float))); key = (lev, f0)
        g.append(width(H, c, d, u, s)[1])
    print(f"planted at +12 dB, 2.5 to 4 times the speed, {len(g)} found: span middle {np.median(g):.2f}%, 10 to 90% {np.quantile(g, .1):.2f} to {np.quantile(g, .9):.2f}%")
    b1 = np.array([[b for a, b, _ in BB if s >= a - 1e-9][-1] for s in SPEEDS]); over = v > b1[:, None, None]; print(f"values over the new bounds: {int(over.sum())}; characters over them within 0.2% of one speed, most: {max((int(over[max(0, k - 5):k + 6, d].any(0).sum()) for d in (0, 1) for k in np.flatnonzero(over[:, d].any(1))), default=0)}")
    o = np.array(sorted(((float(v[k, d, c]) / b1[k], CH[c], float(Z["true_webm_p"][k, d, c] + 1), float(SPEEDS[k]), int(d)) for k, d, c in zip(*np.nonzero(v > .92 * b1[:, None, None]))), reverse=True), object); seen = []
    for r_ in o:
        if not any(r_[1] == q[1] and abs(r_[2] - q[2]) < .05 for q in seen): seen.append(r_)
        if len(seen) == 8: break
    print("nearest to the new bounds (share of the bound, character, s, speed, backwards):", [(round(a, 2), b, round(c, 2), round(d, 3), e) for a, b, c, d, e in seen])
    first = (v > json.load(open(W + "/bounds.json"))[0]); q = max(((int(first[max(0, k - 5):k + 6, d].any(0).sum()), k, d) for d in (0, 1) for k in np.flatnonzero(first[:, d].any(1))), default=(0, 0, 0)); print(f"first bound: characters over it within 0.2% of one speed, most: {q[0]} at {SPEEDS[q[1]]:.3f}; over it at all: {[CH[c] for c in np.flatnonzero(first.any((0, 1)))]}")
if MODE == "repeats":
    def look(x, d, name, t=None):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[f < 300] = 0; y = np.fft.irfft(X, len(x)); H = Host(y); n = int(d * SR); A = np.arange(0, len(x) - n, SR // 10); fw, bw = [], []
        for k in range(0, len(A), 32):
            T = torch.tensor(np.array([y[a:a + n] * np.hanning(n) ** .25 for a in A[k:k + 32]]), dtype=torch.float32, device=D); o = H.run(torch.fft.rfft(T, N), [n] * len(T))
            for i, a in enumerate(A[k:k + 32]): o[:, i, max(0, a - n):a + n] = 0
            v, p = o.max(2); fw += list(zip(v[0].tolist(), (A[k:k + 32] / SR).tolist(), (p[0] / SR).tolist())); bw += v[1].tolist()
        fw.sort(reverse=True); return fw, max(bw)
    tt = np.array(json.load(open(W + "/strokes.json"))["t"])
    BB = {}
    for d in (.4, .8):
        fw, b = look(rapid(), d, "RAPID"); b *= 1.05; BB[d] = b; json.dump(BB, open(W + "/repeat-bounds.json", "w")); print(f"RAPID, pieces of {d} s: bound {b:.3f}; highest {fw[0][0]:.3f}; over it {sum(v > b for v, *_ in fw)}: {[(round(v, 3), round(a + 1, 2), round(p + 1, 2)) for v, a, p in fw[:4]]}")
