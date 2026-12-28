"""Parts 0, a and b of CHECKS.txt. PYTHON -B ab.py > ab.txt"""
import sys; sys.path.insert(0, "analysis/voice-speeds")
from voice import *
from search import mark
from scipy.signal import fftconvolve
F = ROOT / "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; F2 = ROOT / "one-offs/twitter/depth-joined/DEPTH concat-EZjXKBDxSE0.mp4"
M = Matcher("cuda"); X = {}
for n, f in (("long", F), ("short", F2)):
    x = decode(f, REAL, 2); x = x[:len(x) // 2 * 2].reshape(-1, 2); X[n] = x
L, R = X["long"].T; A = 4697; pl = {"7": 4740.84, "8": 4747.53}; ix = {c: i for i, c in enumerate(M.names)}
side = {s: torch.tensor(q.copy(), device="cuda") for s, q in (("L", L), ("R", R))}
print("== 0, a1, a2: the window of the finished run (start 4696.65 s) and 4706.05 s; every character that counts, steps 479-484")
for s in "LR":
    for k in range(479, 485):
        for st in (4696.65, 4706.05):
            c = M.judge(side[s], round(st * REAL), SPEEDS[k], False, .15, raw=True); w, v = M.windows(side[s], [round(st * REAL)], SPEEDS[k]); b = M.peaks(M.even(w), True)[0].max(2).values.topk(2, 1).values[0, 1]
            h, got = mark(c, float(b)); print(s, k, round(SPEEDS[k], 4), st, "mark %.3f back %.3f" % (h, b), " ".join(f"{n}@{st + t / v:.2f}({a:.2f})" for a, t, n in sorted(got, key=lambda g: g[1])))
print("-- 7 and 8 at their places, raw: likeness, share left turned round, share left 2% off")
for s in "LR":
    for k in range(480, 484):
        for ch, p in pl.items():
            st = round((p - 20) * REAL); w, v = M.windows(side[s], [st], SPEEDS[k]); r = [q for q in M.judge(side[s], st, SPEEDS[k], False, .1, raw=True) if q[2] == ch and abs(q[1] / v - 20) < .1]
            print(s, k, ch, [(round(a, 3), round(b, 2), round(d, 2)) for a, t, n, b, d in r])
def band(x, u=90, v=1100):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / REAL); f[(q < u) | (q > v)] = 0; return np.fft.irfft(f, len(x))
for ch, p in pl.items():
    a, b = (band(q[int((p - 1) * REAL):int((p + 2) * REAL)]) for q in (L, R)); print(f"L-R against L+R round {ch}: {10 * np.log10(((a - b) ** 2).sum() / ((a + b) ** 2).sum()):.1f} dB")
print("== a3: pieces and cuts")
P = [decode(ROOT / f"analysis/depth/sounds/{i:03d}.flac", REAL, 1) for i in range(1, 101)]
def ncc(y, t):
    c = fftconvolve(y, t[::-1], "valid"); e = np.cumsum(np.r_[0, y.astype(float) ** 2]); e = e[len(t):] - e[:-len(t)]; q = float(t @ t); return np.where(e > .1 * q, c / np.sqrt(e * q + 1e-9), 0)
order = [int(l.split()[1]) if l.split()[1].isdigit() else 0 for l in (ROOT / "analysis/mnat-round3/depth_order.tsv").read_text().splitlines()[1:]]
mono = {n: x.mean(1) for n, x in X.items()}; a0 = 4732; Y = mono["long"][a0 * REAL:(a0 + 24) * REAL]; near = []; o = int(.2 * REAL)
for i, q in enumerate(P):
    r = ncc(Y, q[o:o + int(1.8 * REAL)])
    while r.max() > .9: j = int(r.argmax()); near.append(((j - o) / REAL + a0, i + 1, round(float(r[j]), 3))); r[max(0, j - 4000):j + 4000] = 0
near.sort(); print("piece starts (s, piece, likeness, its number in the recording):", [(round(a, 3), p, c, order.index(p)) for a, p, c in near])
def copies(p):
    out = []
    for n, y in mono.items():
        r = ncc(y, P[p - 1][o:o + int(1.8 * REAL)])
        while r.max() > .9: j = int(r.argmax()); out.append((n, j - o)); r[max(0, j - 4000):j + 4000] = 0
    return out
cut = {}; C = {}
for ch, p in pl.items():
    i = max(k for k, q in enumerate(near) if q[0] < p + .3 and q[0] <= p + .02); t0, piece, _ = near[i]; C[ch] = (t0, piece, copies(piece)); ref = mono["long"][int(t0 * REAL) - REAL:int(t0 * REAL) + 4 * REAL]; g = []
    for n, j in C[ch][2]:
        if n == "long" and abs(j / REAL - t0) > .1 and j > REAL and j + 4 * REAL < len(mono[n]): g.append(mono[n][j - REAL:j + 4 * REAL])
    h = 160; ag = [np.median([abs(q[a:a + h] @ ref[a:a + h]) / np.sqrt((q[a:a + h] @ q[a:a + h]) * (ref[a:a + h] @ ref[a:a + h]) + 1e-9) for q in g]) for a in range(0, 5 * REAL - h, h)]
    ok = [k for k, z in enumerate(ag) if z > .9]; run = [k for k in ok if k * h >= .5 * REAL]
    e = next((k for k in range(int(1.5 * REAL / h), len(ag)) if ag[k] < .8 and ag[k + 1] < .8), len(ag)); b = next((k for k in range(int(1.5 * REAL / h), 0, -1) if ag[k] < .8 and ag[k - 1] < .8), 0) + 1
    cut[ch] = t0 - 1 + e * h / REAL; print(f"{ch}: piece {piece} begins {t0:.3f}; {len(g)} other copies in the long file agree with it from {t0 - 1 + b * h / REAL:.2f} to {cut[ch]:.2f} s (20 ms steps); next piece {near[i + 1][1]} at {near[i + 1][0]:.3f}; follow each other in the recording: {order.index(near[i + 1][1]) == order.index(piece) + 1}")
for k in (481, 482):
    for ch, p in pl.items():
        st = round((p - 20) * REAL)
        for s in "LR":
            w, v = M.windows(side[s], [st], SPEEDS[k]); Yv, gg, inv, _ = M.even(w); c = M.curves((Yv, gg, inv, None), False, torch.tensor([ix[ch]], device="cuda"))[0, 0]; m = round(20 * v * RATE); a = m - 360 + int(c[m - 360:m + 360].argmax())
            sh = torch.exp(-2j * math.pi * (torch.arange(N // 2 + 1, device="cuda") * a % N).double() / N).to(torch.complex64); z = torch.fft.irfft(Yv[0] / gg[0].clamp(min=1e-30).sqrt() * (gg[0] > 0), N); t = torch.fft.irfft(M.T[ix[ch]] * sh * gg[0].sqrt(), N); d = (z * t).double(); q = int((cut[ch] - st / REAL) * v * RATE); n = M.len[ix[ch]]
            tot = float(d.sum()); e = (t.double() ** 2); print(f"{s} {k} {ch}: begins {st / REAL + a / RATE / v:.3f}, ends {st / REAL + (a + n) / RATE / v:.3f}, cut {cut[ch]:.2f}; share of the sum before the cut {float(d[:q].sum()) / tot:.2f}, after {float(d[q:].sum()) / tot:.2f}; energy of the character after the cut {float(e[q:].sum() / e.sum()):.2f}")
print("== a4: the same place in every other copy of the piece, step 482; first the match itself")
for ch, p in pl.items():
    t0, piece, cs = C[ch]; r = {"long": [], "short": []}
    for n, j in cs:
        x = torch.tensor(X[n][:, 0].copy(), device="cuda"); at = j / REAL + p - t0; st = round((at - 20) * REAL)
        if st < 0: continue
        w, v = M.windows(x, [st], SPEEDS[482]); c = M.curves(M.even(w), False, torch.tensor([ix[ch]], device="cuda"))[0, 0]; m = round(20 * v * RATE); q = float(c[m - 180:m + 180].max())
        if n == "long" and abs(j / REAL - t0) < .1: print(ch, "itself", round(q, 3))
        else: r[n].append(q)
    for n, q in r.items(): print(ch, n, len(q), "copies; lowest, middle, highest", np.round([min(q), np.median(q), max(q)], 3) if q else "-", "| 0.35 or more:", sum(z >= .35 for z in q))
print("== b: likeness of 7 and 8 by speed, steps of 0.2%")
for s in "LR":
    c0 = .6549; f = np.arange(-30, 31) * .002; S = np.zeros((2, len(f)))
    for i, (ch, p) in enumerate(pl.items()):
        half = M.len[ix[ch]] / RATE / c0 / 2
        for k, g in enumerate(f):
            sp = c0 * math.exp(g); st = round((p - 20) * REAL); w, v = M.windows(side[s], [st], sp); c = M.curves(M.even(w), False, torch.tensor([ix[ch]], device="cuda"))[0, 0]; m = round((st * 0 + 20 + half - half * c0 / v) * v * RATE); r = round(.1 * v * RATE); S[i, k] = float(c[m - r:m + r].max())
    T = S.sum(0); far = (abs(f) >= .0099) & (abs(f) <= .0501)
    print(s, f"best sum {T.max():.3f} at {f[T.argmax()] * 100:+.1f}%; best at 1 to 5% away {T[far].max():.3f}; ratio {T.max() / T[far].max():.2f}; 7 alone best {S[0].max():.3f} at {f[S[0].argmax()] * 100:+.1f}%, 8 alone {S[1].max():.3f} at {f[S[1].argmax()] * 100:+.1f}%")
    print("  sums:", " ".join(f"{z:.2f}" for z in T))
