"""Controls asked for by a first reader of the wiki page on season 15. The measures are those of rules.py and jpeg_labels.py; only the noises they are applied to are new.
1. Rows of 28 and 68 bytes, sought in the 13 noises not known to be Unreal files, with one value a byte and with two bytes a value.
2. Pictures 1 to 3: the labels in shuffled order; the first bit of each byte in the 6,144 bytes after the labels against the one 48 and 47 bytes later; the three heights inside areas of brightness 1 against those of the bytes 146, 73, 36.
   The fire effect is left out of the 13: it is an Unreal file, and is played at another speed. Read at its own speed it is the known case.
3. All ten pieces of 657683 against 456844 are in ../season15/files/same_file.txt.
Run from the project folder: nice python3 -I analysis/season-15-page/controls.py > analysis/season-15-page/controls.txt"""
import sys, glob, pickle, subprocess, numpy as np
A = "analysis/season15/"; N = {m[:8]: o for m, o in pickle.load(open(A + "inputs/noise.pkl", "rb")).items()}
sys.path.insert(0, A + "ue4"); sys.argv = ["x", A + "inputs/noise.pkl"]; import clips as C
blur = np.load(A + "ue4/firbase.npy")
print("1. Rows of 28 or 68 bytes as the best distance (8 to 120), likeness 0.4 or more, stretches of 1,500 bytes in the first 90,000")
p = glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
X = {k: o["a"].astype(float) for k, o in N.items() if 15 in o["seasons"] and k not in C.CL and k != "0ab8597b"}
X["318834"] = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)[:, None]
for k, a in X.items():
    two = a.shape[1] == 2 and abs(a[:, 0] - a[:, 1]).max() > 1e-4; x = a[1600:].reshape(-1) if two else a[1600:, 0]; x = x[:np.flatnonzero(abs(x) > .02)[-1]]; t = []
    for per in (1, 2):
        W = 1500 // per; n = 0; hit = {28: [], 68: []}
        for s in range(0, min(len(x) - W, 90000 // per), W // 2):
            v = x[s:s + W]; n += 1
            if v.std() < 1e-3: continue
            c = [np.corrcoef(v[:-l], v[l:])[0, 1] for l in range(8, 120 // per + 1)]; l = (int(np.argmax(c)) + 8) * per
            if l in hit and max(c) >= .4: hit[l].append(round(float(max(c)), 2))
        t.append(f"{per} byte a value: {n} stretches, rows of 28: {len(hit[28])}, of 68: {len(hit[68])} {hit[68][:4]}")
    print("  ", k, "|", " | ".join(t))

a = N["0ab8597b"]["a"].astype(float)[:42000]; f = np.fft.rfft(a, axis=0); f[np.fft.rfftfreq(len(a), 1 / 44100) >= 2500] = 0; a = np.fft.irfft(f, len(a), axis=0)
t = np.arange(1606, 38130, 8.82); y = np.stack([np.interp(t, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1).reshape(-1); g = np.fromfile(A + "ue4/genuine/Blueprint_Effect_Fire.uasset", "u1")[48:].astype(float)
for n, x in (("known case, fire effect: the noise at its own speed", y), ("known case, the genuine file", g)):
    o = []
    for s in range(0, len(x) - 700, 350):
        v = x[s:s + 700]; c = [np.corrcoef(v[:-l], v[l:])[0, 1] for l in range(8, 121)]; l = int(np.argmax(c)) + 8
        if l in (28, 68) and max(c) >= .4: o.append((s + 48, l, round(float(max(c)), 2)))
    print("  ", n, "| stretches of 700 bytes (its tables are short), byte, row, likeness:", o)
print("2. Pictures 1 to 3")
def seg(tc, cid, ss, se, al): return [255, 0xC4, 0, 20, tc, 1] + [0] * 15 + [0] + [255, 0xDA, 0, 8, 1, cid, tc & 15, ss, se, al]
T = []
for q in ((0x10, 1, 1, 5, 2), (0x11, 3, 1, 63, 1), (0x11, 2, 1, 63, 1), (0x10, 1, 6, 63, 2), (0x10, 1, 1, 63, 0x21)): T += seg(*q) + [127, 127]
T = np.array(T + [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10])
for k, name, e, at in (("caf5ccfe", 192733, "u8", 5978), ("d7eb3980", 958540, "alaw", 6005), ("06c77a84", 86016, "alaw", 6147)):
    x = N[k]["a"].astype(float)[1600:, 0]; V = np.lib.stride_tricks.sliding_window_view(x[:12600], len(T)); V = V - V.mean(1, keepdims=True); sd = np.sqrt((V ** 2).sum(1)) + 1e-9
    def fit(b): h = np.convolve(C.TAB[e][b] - C.TAB[e][0], blur, "same"); h = h - h.mean(); return (V @ h) / (sd * np.sqrt(h @ h))
    r = fit(T); far = np.r_[r[:at - 200], r[at + 200:]].max(); rng = np.random.default_rng(1); sh = max(fit(rng.permutation(T)).max() for _ in range(20))
    y = x[at + 184:at + 184 + 6144]; b = np.sign(y); g = y.reshape(128, 16, 3)
    print(f"   {name}: labels {r.max():.2f}, more than 200 bytes away {far:.2f}, shuffled, best of 20 orders {sh:.2f} | first bit equal to the one 47, 48, 49 bytes later:", *[f"{(b[n:] == b[:-n]).mean():.0%}" for n in (47, 48, 49)])
    h = np.convolve(np.tile(C.TAB[e][[146, 73, 36]], 40), blur, "same")[30:33] if e != "u8" else C.TAB[e][[146, 73, 36]]; z = np.convolve(np.zeros(120) + C.TAB[e][0], blur, "same")[60]
    on = g[..., 0] > 0; m = np.zeros_like(on); m[1:-1, 1:-1] = np.logical_and.reduce([on[1 + i:127 + i, 1 + j:15 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
    print(f"      three heights inside areas of brightness 1, {m.sum()} groups:", *[f"{v:.2f}" for v in g[m].mean(0)], "| expected for 146, 73, 36:", *[f"{v:.2f}" for v in h], "| average of all heights", f"{y.mean():.2f}")
