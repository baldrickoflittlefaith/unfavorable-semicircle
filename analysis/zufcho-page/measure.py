"""What in ZUFCHO is shared with other videos? Tests A to D and F to H of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/zufcho-page/measure.py WORK > analysis/zufcho-page/measure.txt
WORK: an empty folder for four temporary files. PYTHON needs numpy and scipy; ffmpeg is called."""
import sys, glob, csv, json, subprocess, os, numpy as np
from scipy.signal import butter, sosfiltfilt
W = sys.argv[1]; R = 44100; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; F1 = "archive-org/first-channel-clips/"
g = lambda p: sorted(glob.glob(p))[0]
def dec(f, t=0, d=None, ch=2):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t)] + (["-t", str(d)] if d else []) + ["-i", f, "-map", "0:a:0", "-ar", str(R), "-ac", str(ch), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(q, np.float32).reshape(-1, ch).astype(float)
SOS = butter(4, [60, 3500], "band", fs=R, output="sos"); bp = lambda x: sosfiltfilt(SOS, x)
def ncc(x, p):
    "likeness of piece p at every place of x"
    if len(x) < len(p): x = np.r_[x, np.zeros(len(p) - len(x))]
    N = 1 << int(np.ceil(np.log2(len(x) + len(p)))); q = np.fft.irfft(np.fft.rfft(x, N) * np.conj(np.fft.rfft(p, N)), N)[:len(x) - len(p) + 1]
    c = np.r_[0, np.cumsum(x * x)]; e = (c[len(p):] - c[:-len(p)])[:len(q)]; return q / np.sqrt((e + (x @ x) * 1e-6 + 1e-12) * (p @ p))
def best(x, p): q = ncc(x, p); i = int(np.abs(q).argmax()); return float(abs(q[i])), i
def runs(on, gap):
    o = []; 
    for i in np.flatnonzero(on):
        if o and i - o[-1][1] <= gap: o[-1][1] = i
        else: o.append([i, i])
    return o
def windows(z, y, lag):
    "stretch of z that agrees with y placed at lag: longest run of 40 ms windows over 0.5"
    w = int(.04 * R); s = 221; v = []
    for k in range(0, len(z) - w, s):
        j = lag + k; v.append(z[k:k + w] @ y[j:j + w] / np.sqrt((z[k:k + w] @ z[k:k + w]) * (y[j:j + w] @ y[j:j + w]) + 1e-9) if j >= 0 and j + w <= len(y) else 0)
    r = runs(np.array(v) > .5, 12); a, b = max(r, key=lambda q: q[1] - q[0]); return a * s, b * s + w
Zf = g(O + "ZUFCHO*"); X = dec(Zf); L, Rr = X[:, 0], X[:, 1]; BL, BR = bp(L), bp(Rr); print("ZUFCHO", len(X), "samples", round(len(X) / R, 3), "s")
print("\nA. EDGES")
for n, x in (("left", L), ("right", Rr)):
    e = np.array([np.sqrt((x[i:i + 220] ** 2).mean()) for i in range(0, len(x) - 219, 220)]); print(n, "quietest 10% of steps", round(20 * np.log10(np.percentile(e, 10) / e.max() + 1e-9), 1), "dB")
    for th in (.01, .05, .2): print(f"   over {th:.0%} of the loudest step:", " ".join(f"{a * 220 / R:.3f}-{(b + 1) * 220 / R:.3f}" for a, b in runs(e > th * e.max(), 20)))
    print("   loudness per 0.1 s, dB below the loudest:", " ".join(f"{20 * np.log10(np.sqrt((x[i:i + 4410] ** 2).mean()) / e.max() + 1e-9):.0f}" for i in range(0, len(x) - 2205, 4410))); print("   share of samples beyond 0.99:", " ".join(f"{(abs(x[int(a * R):int(b * R)]) > .99).mean():.1%} ({a}-{b} s)" for a, b in ((0, 2.8), (2.81, 3.79))))
h2 = sosfiltfilt(butter(4, [200, 3500], "band", fs=R, output="sos"), L); e = np.array([np.sqrt((h2[i:i + 220] ** 2).mean()) for i in range(0, len(L) - 219, 220)])
print("   A2, left, 200 to 3,500 Hz:", "; ".join(f"over {th:.0%} " + " ".join(f"{a * 220 / R:.3f}-{(b + 1) * 220 / R:.3f}" for a, b in runs(e > th * e.max(), 50)) for th in (.05, .1, .2)), "; rumble under 150 Hz holds", f"{(lambda P, f: P[f < 150].sum() / P.sum())(np.abs(np.fft.rfft(L)) ** 2, np.fft.rfftfreq(len(L), 1 / R)):.0%} of the power")
HS = BR[int(2.81 * R):int(3.79 * R)]
print("\nB. LEFT AGAINST RIGHT (likeness at any shift up to 0.5 s; then one side backwards)"); pad = np.zeros(R // 2)
for a, b in ((0, 2.8), (2.81, 3.79)):
    l, r = BL[int(a * R):int(b * R)], BR[int(a * R):int(b * R)]; q = lambda u: best(np.r_[pad, u, pad], r); print(f"   {a}-{b} s: {q(l)[0]:.3f}, at shift {(q(l)[1] - R // 2) / R:+.3f} s; backwards {q(l[::-1])[0]:.3f}; no shift {l @ r / np.sqrt((l @ l) * (r @ r)):.4f}")
print(f"   the handshake anywhere in the left channel: {best(BL, HS)[0]:.3f}; backwards {best(BL, HS[::-1])[0]:.3f}")
print("\nC. THE E"); FULL = bp(dec(g("viewer/review/source/*100453-*"), ch=1)[:, 0]); seg = json.load(open("viewer/review/segments.json")); V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8")))
import collections; y = BR[:int(2.8 * R)]
def cut(c, a=-.05, b=.05): s = next(s for s in seg if s["letter"] == c); return FULL[int((s["start"] + a) * R):int((s["start"] + s["length"] + b) * R)]
sc = {s["letter"]: best(y, cut(s["letter"])) for s in seg if len(s["letter"]) == 1}; e = sc.pop("E"); k = max(sc, key=lambda c: sc[c][0])
print(f"   36 characters of the reading: E {e[0]:.4f} at {e[1] / R + .05:.3f} s; best of the {len(sc)} others {k} {sc[k][0]:.3f}; E backwards {best(y, cut('E')[::-1])[0]:.3f}")
ctl = {n: bp(dec(g(O + n + "*"), 5, 60)[:, 0]) for n in ("WINGSET", "RETIO", "*HULL")}; print("   E in unrelated stretches, 60 s each:", " ".join(f"{n.strip('*')} {best(u, cut('E'))[0]:.3f}" for n, u in ctl.items()))
se = next(s for s in seg if s["letter"] == "E")["start"]; lag0 = int(round((e[1] / R + .05) * R))   # the E's start in ZUFCHO
whole = FULL[int(7.38 * R):int(9.35 * R)]; q, i = best(y, whole); a, b = windows(whole, y, i); print(f"   the whole clip of E, 7.38 to 9.35 s of the reading: {q:.4f}; it would lie at {i / R:.3f} to {i / R + 1.97:.3f} s; stretch that agrees {(i + a) / R:.3f} to {(i + b) / R:.3f} s")
j = int(round(e[1] - (se - .05) * R)); u, v = y[int(.02 * R):int(1.05 * R)], FULL[int(.02 * R) - j:int(1.05 * R) - j]; true = u @ v / np.sqrt((u @ u) * (v @ v)); rng = np.random.default_rng(1); W_ = []
while len(W_) < 2000:
    k = int(rng.integers(0, len(FULL) - len(u))); z = FULL[k:k + len(u)]
    if abs(k - int(.02 * R) + j) > R // 4 and z.std() < 2 * v.std(): W_.append(abs(u @ z) / np.sqrt((u @ u) * (z @ z) + 1e-20))
near = max(np.corrcoef(u, FULL[int(.02 * R) - j + s:int(1.05 * R) - j + s])[0, 1] for s in range(-20, 21)); print(f"   C2, background before the E, 0.02 to 1.05 s, against the reading at the same place: {true:.3f} (best within 20 samples {near:.3f}); 2,000 wrong quiet places: 99.9% below {np.percentile(W_, 99.9):.3f}, highest {max(W_):.3f}; loudness of the background {20 * np.log10(u.std() / y[lag0:lag0 + 13000].std()):.0f} dB below the E")
nz = np.flatnonzero(abs(Rr[:int(2.8 * R)]) > 1e-6); print(f"   right channel before the handshake: values other than 0 from {nz[0] / R:.3f} to {nz[-1] / R:.3f} s; clip of 7.37 to 9.35 s would run from {(7.37 * R + j) / R:.3f} to {(9.35 * R + j) / R:.3f} s")
def example(ser, c):
    n = collections.Counter(v["audio_md5"] for v in V if v["series"] == ser and v["char"] == c); m = n.most_common(1)[0][0]; return F1 + ("original/" if ser == "unnamed" else "brill/") + os.path.basename(next(v for v in V if v["audio_md5"] == m)["path"])
CL = {"original series": example("unnamed", "E"), "BRILL": example("brill", "E"), "EL 1274 (Twitter)": T + "EL series/♐EL 1274.mp4", "MAX TEND": g(O + "*MAX_TEND*")}; RAW = {}
for n, f in CL.items():
    x = dec(f, 0, 12)[:, 0]; bx = bp(x); q, i = best(bx, cut("E")); RAW[n] = x, i; j = e[1]; r0, r1 = min(i, j, int(.9 * R)), min(len(bx) - i, len(y) - j, int(1.5 * R)); u, v = bx[i - r0:i + r1], y[j - r0:j + r1]; a, b = windows(v, u, 0)
    ev = y[j:j + len(cut("E"))]; m, _ = best(bx[max(0, i - 200):i + len(ev) + 200], ev); print(f"   {n:20s} E at {i / R + .05:.3f} s of {len(x) / R:.2f} s; likeness to ZUFCHO's E {m:.4f}; agrees with ZUFCHO from {(j - r0 + a) / R:.3f} to {(j - r0 + b) / R:.3f} s   {os.path.basename(f)}")
print("\nD. IS THE E FROM A COMPRESSED COPY?  share c: 1 = made from a, 0 = made from b; in brackets for 60 to 1,600 Hz")
def fit(ref, x, i):
    "x around place i, moved by a fraction of a sample and set to ref's loudness"
    n = len(ref); f = np.arange(n // 2 + 1) / n; G = np.fft.rfft(ref); b0 = (-9, 0, 0)
    for d in range(-40, 41):
        s = x[i + d:i + d + n]
        if len(s) < n: continue
        v = (s @ ref) / np.sqrt((s @ s) * (ref @ ref)); b0 = max(b0, (v, d, 0))
    S = np.fft.rfft(x[i + b0[1]:i + b0[1] + n]); t = max(np.linspace(-1, 1, 401), key=lambda t: np.real((S * np.exp(2j * np.pi * f * t)) @ np.conj(G))); s = np.fft.irfft(S * np.exp(2j * np.pi * f * t), n); return s * (s @ ref) / (s @ s), b0[0]
n = int(.42 * R); j0 = lag0 - int(.01 * R); zE = Rr[j0:j0 + n]
def share(x, a, b): d = a - b; return float((x - b) @ d / (d @ d))
names = list(CL); 
def around(k): x, i = RAW[k]; return x, i + int(.04 * R)
P = {k: fit(zE, *around(k)) for k in names}; print("   ZUFCHO's E, 0.42 s from", round(j0 / R, 3), "s; largest value", round(abs(zE).max(), 3)); print("   likeness, all pitches:", ", ".join(f"{k} {v[1]:.5f}" for k, v in P.items()))
def again(x, i, rate):
    import scipy.io.wavfile as wf
    s = x[max(0, i - R // 2):i + n + R // 2]; wf.write(W + "/a.wav", R, np.stack([s, s], 1).astype(np.float32)); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", W + "/a.wav", "-c:a", "libvorbis", "-b:a", rate, W + "/a.ogg"], check=True); return dec(W + "/a.ogg")[:, 0], min(i, R // 2)
def band(x, lo=60, hi=1600): Q = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); Q[(f < lo) | (f > hi)] = 0; return np.fft.irfft(Q, len(x))
names = names[:3]
for ia in range(len(names)):
    for ib in range(ia + 1, len(names)):
        ka, kb = names[ia], names[ib]; a, b = P[ka][0], P[kb][0]; out = []
        for lab, x in (("ZUFCHO", zE), *((f"from a at {r}", again(*around(ka), r + "k")) for r in ("64", "96", "128", "160")), *((f"from b at {r}", again(*around(kb), r + "k")) for r in ("64", "96", "128", "160"))):
            x = fit(zE, *x)[0] if isinstance(x, tuple) else x; out.append(f"{lab} {share(x, a, b):+.2f} ({share(band(x), band(a), band(b)):+.2f})")
        print(f"   a = {ka}, b = {kb}; a and b differ by {20 * np.log10(np.sqrt(((a - b) ** 2).mean() / (a ** 2).mean())):.0f} dB:  " + ";  ".join(out))
print("\nF. REPEATS INSIDE ZUFCHO (pieces of 0.25 s, at least 0.25 s apart)"); m = int(.25 * R)
hi = sosfiltfilt(butter(4, [300, 3500], "band", fs=R, output="sos"), L)
for n_, x, end in (("left", BL, 3.79), ("left, 300 to 3,500 Hz", hi, 3.79), ("right, before 2.81 s", BR, 2.81), ("right, all", BR, 3.79)):
    x = x[:int(end * R)]; top = []; back = []; lev = np.sqrt((x ** 2).mean())
    for k in range(0, len(x) - m, 2205):
        p = x[k:k + m]
        if np.sqrt((p ** 2).mean()) < .1 * lev: continue
        q = np.abs(ncc(x, p)); q[max(0, k - 2 * m):k + 2 * m] = 0; top.append((float(q.max()), k / R, int(q.argmax()) / R)); back.append(float(np.abs(ncc(x, p[::-1])).max()))
    print(f"   {n_}: {len(top)} pieces; best three", ", ".join(f"{a:.2f} ({b:.2f} s at {c:.2f} s)" for a, b, c in sorted(top)[::-1][:3]), f"; best backwards {max(back):.2f}")
print("\nG. THE HANDSHAKE AGAIN")
for n, f, c, t, d, p0 in (("CAB 267", T + "CAB series/♐CAB 267 -*", 0, 2, 3, 0), ("MUL 32", T + "MUL series/♐MUL 32 -*", 0, 2, 3, 0), ("LONE, start", O + "LONE*", 0, 0, 3, 0), ("LONE, end", O + "LONE*", 0, 73, 3, 0), ("HARVEST, start", O + "*HARVEST*", 0, 0, 3, .42), ("DUAL 0, start", Y + "*DUAL 0*", 0, 0, 3, .52)):
    fs = glob.glob(f) or glob.glob(f.replace("♐", "*")); x = bp(dec(sorted(fs)[0], t, d)[:, c]); p = HS[int(p0 * R):int(.96 * R)]; q, i = best(x, p); print(f"   {n:16s} {q:.3f} from {t + i / R:.3f} s (handshake from {p0} s); backwards {best(x, p[::-1])[0]:.3f}")
print("   unrelated, 60 s each:", " ".join(f"{n.strip('*')} {best(u, HS)[0]:.3f}" for n, u in ctl.items()))
print("\nH. PLACE OF THE HANDSHAKE IN CAB AND MUL")
for s in ("cab", "mul"):
    N = [r["number"] for r in csv.DictReader(open(f"transcripts/twitter/{s}-values.csv")) if r["sound"] == "Q"]; A_ = []; 
    for k in N:
        fs = glob.glob(T + f"{s.upper()} series/*{s.upper()} {k} -*") + glob.glob(T + f"{s.upper()} series/*{s.upper()} {k}.mp4")
        if not fs: continue
        x = dec(fs[0])[:, 0]; q, i = best(bp(x), HS[:int(.96 * R)]); v = x[max(0, i - R):max(1, i - 441)]; A_.append((i / R, len(x) / R, q, np.sqrt((v ** 2).mean()) if len(v) else np.nan, abs(x[:max(1, i - 441)]).max()))
    A_ = np.array(A_); print(f"   {s.upper()}: {len(N)} listed, {len(A_)} files read; starts {A_[:, 0].min():.3f} to {A_[:, 0].max():.3f} s, median {np.median(A_[:, 0]):.3f}; likeness {A_[:, 2].min():.3f} to {A_[:, 2].max():.3f}; sound length {A_[:, 1].min():.2f} to {A_[:, 1].max():.2f} s; largest value before it {A_[:, 4].max():.4f} (median {np.median(A_[:, 4]):.4f})")
