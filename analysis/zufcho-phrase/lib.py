"""The detector of CHECKS.txt: templates, stage 1 (shape) and stage 2 (wave). Used by control.py, scan.py, parts.py and within.py. Needs torch with a graphics card, scipy, ffmpeg, espeak-ng."""
import subprocess, time, numpy as np, torch, scipy.signal as ss, scipy.fft as sf
from pathlib import Path
P = Path(__file__).resolve().parents[2]; SR = 44100; DEV = "cuda"; LO, HI, TOP = 150., 8000., 20000.; PER = 8; STEP = 1 / 18
torch.backends.cuda.cufft_plan_cache.max_size = 8
def ff(args, ch=1, inp=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *args, "-f", "f32le", "-"], capture_output=True, **({"input": inp} if inp is not None else {"stdin": subprocess.DEVNULL})).stdout, "<f4").reshape(-1, ch).T
def band(x, lo, hi, sr=SR):
    X = sf.rfft(x); f = sf.rfftfreq(len(x), 1 / sr); X[(f < lo) | (f > hi)] = 0; return sf.irfft(X, len(x)).astype("f4")
def fade(x, n=220): x = x.copy(); w = .5 - .5 * np.cos(np.pi * np.arange(n) / n); x[:n] *= w; x[-n:] *= w[::-1]; return x
def zufcho(): return ff(["-i", str(P / "one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm"), "-ar", str(SR)], 2)[0]
T0 = .40
def phrase(): x = zufcho(); return fade(band(x, LO, HI)[int(T0 * SR):int(2.66 * SR)])
def espeak(text, voice, L):                     # a spoken sentence brought to the phrase's length: (clean, treated like the phrase)
    w = subprocess.run(["espeak-ng", "-v", voice, "-s", "150", "--stdout", text], capture_output=True).stdout; q = ff(["-i", "-", "-ar", str(SR)], 1, w)[0]
    i = np.flatnonzero(np.abs(q) > .02 * np.abs(q).max()); q = q[i[0]:i[-1]]; q = sf.irfft(sf.rfft(q), len(q)); q = ss.resample(q, L).astype("f4"); return fade(band(q, LO, HI)), treat(q)
def treat(q):                                   # hole of 30 dB at 700 to 1,600 Hz, rumble, overload at about one sample in five, band of the phrase
    X = sf.rfft(q); f = sf.rfftfreq(len(q), 1 / SR); X[(f > 700) & (f < 1600)] *= .03; y = sf.irfft(X, len(q)); y /= y.std()
    r = np.random.default_rng(5).normal(size=len(q)); r = band(r, 20, 110); y = y * .35 + r / r.std(); c = np.quantile(np.abs(y), .8); return fade(band(np.clip(y, -c, c), LO, HI))
def shuffled(x): n = len(x) // 8; q = np.concatenate([fade(x[k * n:k * n + n], 100) for k in (3, 6, 1, 4, 7, 2, 0, 5)]); return np.pad(q, (0, len(x) - len(q)))
def sources():
    x = phrase(); c, d = espeak("The seventh garden wall was painted blue before noon", "en-us", len(x)); return {"phrase": x, "espeak": d, "order": shuffled(x)}, c
CUT = {"whole": (0, 2.26), "first": (.02, 1.17), "second": (1.46, 2.24)}
def speed(x, s): return ss.resample(x, max(8, int(round(len(x) / s)))).astype("f4")
def flat(l): return l - torch.nn.functional.avg_pool1d(l.T[:, None], 9, 1, 4, count_include_pad=False)[:, 0].T      # average over 1.1 octaves taken away, so that clicks do not count
class Front:                                    # spectrogram for one doubling of speed b
    def __init__(s, b):
        s.b = b; s.n = int(2048 / b); s.h = int(1024 / b); s.f0 = LO * b * 2 ** -.55; s.nb = int(np.ceil(np.log2(HI * b * 2 ** .55 / s.f0) * PER)); s.fc = s.f0 * 2 ** (np.arange(s.nb) / PER)
        f = np.arange(s.n // 2 + 1) * SR / s.n; W = np.zeros((s.nb, len(f)), "f4"); d = SR / s.n
        for i, c in enumerate(s.fc): w = max(c * (2 ** (1 / PER) - 1), d); W[i] = np.maximum(0, 1 - np.abs(f - c) / w)
        W /= np.maximum(W.sum(1, keepdims=True), 1e-9); s.W = torch.tensor(W, device=DEV); s.win = torch.hann_window(s.n, device=DEV); s.avg = 43
    def power(s, x): x = torch.nn.functional.pad(x, (s.n // 2, s.n // 2)); return s.W @ (torch.stft(x, s.n, s.h, window=s.win, center=False, return_complex=True).abs() ** 2)
    def host(s, x):                             # logarithm, local average (2 s / b on average each way together) taken away
        p = s.power(x); l = torch.log(p + 1e-5 * p.mean(1).max() + 1e-14); k = s.avg; c = torch.nn.functional.pad(l.cumsum(1), (1, 0)); n = l.shape[1]; i = torch.arange(n, device=DEV); a = (i - k // 2).clamp(min=0); e = (i + k // 2 + 1).clamp(max=n); return flat(l - (c[:, e] - c[:, a]) / (e - a))
    def temp(s, x, sp):                         # template at speed sp: features, bins used
        p = s.power(torch.tensor(speed(x, sp), device=DEV)); l = torch.log(p + 1e-5 * p.mean(1).max() + 1e-14); return s.norm(l, sp)
    def norm(s, l, sp):
        i0 = int(np.ceil(np.log2(LO * sp / s.f0) * PER - 1e-6)); i1 = min(s.nb, int(np.log2(min(HI * sp, TOP) / s.f0) * PER) + 1); i0 = max(i0, 0); m = torch.zeros_like(l); m[i0:i1] = flat(l[i0:i1] - l[i0:i1].mean(1, keepdim=True)); return m / m.norm(), i0, i1
OCT = [2. ** k for k in range(-3, 4)]
def grid(b):                                    # (kind, pitch factor, tempo factor)
    g = [("speed", b * 2 ** (j * STEP), b * 2 ** (j * STEP)) for j in range(-9, 9) if 1 / 8 - 1e-9 <= b * 2 ** (j * STEP) <= 8 + 1e-9]
    if b == 1:
        q = [j for j in range(-11, 12) if j]; g += [("tempo", 1., 2 ** (j * STEP)) for j in q] + [("pitch", 2 ** (j * STEP), 1.) for j in q]
    return g
NF = 4096
class Bank:                                     # all templates of one doubling, as spectra along time
    def __init__(s, b, temps):                  # temps: list of (name, wave)
        s.F = Front(b); s.b = b; s.g = grid(b); s.names = [n for n, _ in temps]; s.T = []; s.len = []; s.i = []
        for n, x in temps:
            base = None
            for k, p, t in s.g:
                if k == "speed": T, i0, i1 = s.F.temp(x, p)
                else:                           # tempo or pitch alone: made from the features at normal speed
                    if base is None: q = s.F.power(torch.tensor(x, device=DEV)); base = torch.log(q + 1e-5 * q.mean(1).max() + 1e-14)
                    if k == "tempo": l = torch.nn.functional.interpolate(base[None], size=max(4, int(round(base.shape[1] / t))), mode="linear", align_corners=False)[0]
                    else:
                        z = torch.arange(s.F.nb, device=DEV) - np.log2(p) * PER; a = z.floor().long().clamp(0, s.F.nb - 1); w = (z - z.floor())[:, None]; l = base[a] * (1 - w) + base[(a + 1).clamp(max=s.F.nb - 1)] * w
                    T, i0, i1 = s.F.norm(l, p)
                for d in (0, 1):
                    s.T.append((T.flip(1) if d else T).half()); s.len.append(T.shape[1]); s.i.append((i0, i1))
        s.maxlen = max(s.len); assert all(s.len[j] == s.len[j % (len(s.g) * 2)] for j in range(len(s.len))); s.ng = len(s.g) * 2; s.val = NF - s.maxlen; s.C = []
        for j0 in range(0, len(s.T), s.ng // 2 if s.ng > 62 else s.ng):          # spectra along time, kept on the card
            js = range(j0, min(j0 + (s.ng // 2 if s.ng > 62 else s.ng), len(s.T))); T = torch.zeros((len(js), s.F.nb, s.maxlen), device=DEV)
            for q, j in enumerate(js): T[q, :, :s.len[j]] = s.T[j].float()
            s.C.append((js, torch.fft.rfft(T, NF).conj().permute(2, 0, 1).resolve_conj()))
        s.T = None
    def run(s, x, every):                       # x: wave on the card. gives for each template name and block of `every` seconds the best (value, place in s, grid index): arrays
        S = s.F.host(x); n = S.shape[1]; hop = s.F.h / SR; step = s.val; A = [a for a in range(0, max(1, n - 8), step) if S[:, a:a + NF].abs().max() > 1e-3]; res = {k: [] for k in range(len(s.names))}
        E = torch.nn.functional.pad((S.double() ** 2).cumsum(0), (0, 0, 1, 0)); bl = max(1, int(round(every / hop))); m = step // bl + 1; MB = 24; ii = torch.arange(step, device=DEV)
        for g in range(0, len(A), MB):
            aa = A[g:g + MB]; X = torch.stack([torch.nn.functional.pad(S[:, a:a + NF], (0, max(0, NF - (n - a)))) for a in aa]); X = torch.fft.rfft(X, NF).permute(2, 1, 0); Ec = {}   # f, bins, segments
            ends = torch.tensor([n - a for a in aa], device=DEV)[:, None]; EN = []       # strength of the soundtrack under each template: the same for all names
            for j in range(s.ng):
                (i0, i1), L = s.i[j], s.len[j]
                if (i0, i1) not in Ec: Ec[i0, i1] = torch.nn.functional.pad(torch.stack([torch.nn.functional.pad((E[i1, a:a + NF] - E[i0, a:a + NF]).cumsum(0), (0, max(0, NF - (n - a)))) for a in aa]), (1, 0))
                e = Ec[i0, i1]; q = e[:, L:L + step] - e[:, :step]; EN.append(torch.where((ii[None] + L <= ends) & (q > .02 * L * (i1 - i0)), q, torch.inf).float().rsqrt())
            EN = torch.stack(EN)
            for k in range(len(s.names)):
                best = None
                for js, T in s.C:
                    if js[0] // s.ng != k: continue
                    j0 = js[0]; R = torch.fft.irfft((T @ X).permute(1, 2, 0), NF)[:, :, :step]
                    R = R * EN[j0 - k * s.ng:j0 - k * s.ng + len(js)]; v, w = R.max(0); w = w + (j0 - k * s.ng); del R
                    if best is None: best = [v, w]
                    else: c = v > best[0]; best = [torch.where(c, v, best[0]), torch.where(c, w, best[1])]
                v = torch.nn.functional.pad(best[0], (0, m * bl - step)).view(len(aa), m, bl); vv, i = v.max(2); pl = torch.arange(m, device=DEV)[None] * bl + i; q = torch.stack([vv, (torch.tensor(aa, device=DEV)[:, None] + pl) * hop, best[1].gather(1, pl.clamp(max=step - 1)).float()], 2).view(-1, 3); res[k].append(q[q[:, 0] > 0].cpu())
        return {s.names[k]: (torch.cat(v).numpy() if v else np.zeros((0, 3), "f4")) for k, v in res.items()}
def whiten(X, w):                               # X spectrum (.., f): divided by its own average strength over w bins
    p = (X.abs() ** 2).unsqueeze(-2) if X.dim() == 2 else (X.abs() ** 2)[None, None]; k = 2 * (w // 2) + 1; a = torch.nn.functional.avg_pool1d(p.reshape(-1, 1, X.shape[-1]), k, 1, k // 2, count_include_pad=False).reshape(X.shape); return X / (a + 1e-4 * a.amax(-1, keepdim=True) + 1e-20).sqrt()
FINE = np.arange(-267, 268) * 1.5e-4; WR = 22050; WN = 65536
class Wave:
    def __init__(s, x):                         # x at 44,100; bank of the template at fine speeds, at 22,050 (needs 8,000 Hz)
        s.L = len(x) / SR; s.X = []; s.f = torch.fft.rfftfreq(WN, 1 / WR, device=DEV); s.m = ((s.f > LO) & (s.f < HI)); s.k = torch.nonzero(s.m)[:, 0]
        for i in range(0, len(FINE), 45):
            T = [speed(x, (1 + q) * SR / WR) for q in FINE[i:i + 45]]; X = torch.fft.rfft(torch.tensor(np.array([np.pad(y, (0, WN - len(y))) for y in T]), device=DEV)); X = whiten(X, 150) * s.m; s.X.append((X / X.abs().pow(2).sum(1, keepdim=True).sqrt())[:, s.k])
        s.X = torch.cat(s.X); torch.cuda.empty_cache()
    def run(s, get, place, sp, rev):            # get(start, length in s) -> wave of the soundtrack; place = start of the find
        pad = .25; a = place - pad / sp; d = (s.L + 2 * pad) / sp; y = get(a, d)
        if rev: y = y[::-1]
        y = ss.resample(y, int(round(len(y) * sp * WR / SR))); y = y[:WN]; hi = min(HI, TOP / sp); Y = torch.fft.rfft(torch.tensor(np.pad(y, (0, WN - len(y))).astype("f4"), device=DEV)); Y = whiten(Y, 150) * (s.m & (s.f < hi)); w = torch.fft.irfft(Y, WN); u = w[:len(y)]; l = 3 * torch.maximum(1.4826 * u.abs().median(), .1 * u.std()); w = torch.nn.functional.pad(u.clamp(-l, l), (0, WN - len(y))); Y = torch.fft.rfft(w)       # single clicks held down
        e = torch.nn.functional.pad((w.double() ** 2).cumsum(0), (1, 0)); st = w[:len(y) // 1100 * 1100].view(-1, 1100).std(1); act = (st > .1 * st.max()).float().mean() if len(st) else 0; L = int(s.L * WR); n = max(1, len(y) - L); en = (e[L:L + n] - e[:n]).clamp(min=1e-12).sqrt().float(); best = []; XX = s.X
        for i in range(0, len(FINE), 60):
            Z = torch.zeros((len(XX[i:i + 60]), len(Y)), dtype=torch.complex64, device=DEV); Z[:, s.k] = Y[s.k] * XX[i:i + 60].conj(); r = torch.fft.irfft(Z, WN)[:, :n].abs() * (WN / 2) ** .5 / en; v, k = r.flatten().max(0); best.append(torch.stack([v.double(), k.double()]))
        o = torch.cat([torch.stack(best).flatten(), act.double().view(1) if torch.is_tensor(act) else torch.zeros(1, device=DEV, dtype=torch.float64)]).cpu().numpy(); act = o[-1]; o = o[:-1].reshape(-1, 2); g = int(o[:, 0].argmax()); best = (float(o[g, 0]), g * 60 + int(o[g, 1]) // n, int(o[g, 1]) % n)     # read from the card once
        v, i, k = best; v = 0. if i in (0, len(FINE) - 1) or act < .5 else v; return v, sp * (1 + FINE[i]), k / WR / sp       # value, exact speed, start within the stretch
FLOOR = .17; MOST = 40; BLOCK = 380
class Detector:
    least = .10
    def __init__(s, temps, waves=None): s.names = list(temps); s.L = len(next(iter(temps.values()))) / SR; s.B = [Bank(b, list(temps.items())) for b in OCT]; s.W = {k: Wave(v) for k, v in temps.items()}
    def look(s, x, wave=True):                  # the card is shared: wait if others have filled it
        for k in range(200):
            try: return s.look1(x, wave)
            except torch.OutOfMemoryError: pass
            torch.cuda.empty_cache(); time.sleep(5)
    def look1(s, x, wave=True):                  # x: numpy, one side, up to BLOCK seconds. rows: name, shape value, place, kind, pitch factor, tempo factor, backwards, wave value, exact speed; the best shape in every 2 s is kept from .10
        X = torch.tensor(x, device=DEV); rows = []
        for B in s.B:
            for k, r in B.run(X, 2.).items():
                for v, t, j in r[r[:, 0] > s.least]: kind, p, q = B.g[int(j) // 2]; rows.append([k, float(v), float(t), kind, p, q, int(j) % 2, 0., 0.])
        cut = 0
        if wave:
            get = lambda a, d: np.pad(x[max(0, int(a * SR)):max(0, int((a + d) * SR))], (max(0, -int(a * SR)), 0))
            for k in s.names:
                c = sorted([r for r in rows if r[0] == k and r[1] >= FLOOR], key=lambda r: -r[1]); cut += len(c) > MOST
                for r in c[:MOST]:
                    for sp in {r[4], r[5]}:
                        try: v, e, _ = s.W[k].run(get, r[2], sp, r[6])
                        except Exception as ex: print("wave failed", ex); continue
                        if v > r[7]: r[7], r[8] = v, e
        return rows, cut
