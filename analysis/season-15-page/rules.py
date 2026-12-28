"""Small checks for the wiki page on season 15. Nothing is decoded; each part measures again, or against a rival, something the page says.
1. In what 8-bit rule was each of the five JPEGs played? The labels that the JPEG standard prescribes, turned into sound by four rules, are laid at every place of each noise.
2. Rows of 68 bytes (and 28) in the five Unreal noises: the likeness of a stretch of 1,500 bytes with itself some bytes later, best distance from 8 to 120 bytes.
3. By what rule does 318834 turn a byte into a height? The height it has where a byte of 208 to 223 is known to lie, against a file of random bytes played by the same four rules through the same blur.
Run from the project folder: nice python3 -I analysis/season-15-page/rules.py > analysis/season-15-page/rules.txt"""
import sys, json, glob, pickle, subprocess, numpy as np
A = "analysis/season15/"; N = pickle.load(open(A + "inputs/noise.pkl", "rb")); get = lambda k: next(v for m, v in N.items() if m.startswith(k))["a"].astype(float)
sys.path.insert(0, A + "ue4"); sys.argv = ["x", A + "inputs/noise.pkl"]; import clips as C
blur = np.load(A + "ue4/firbase.npy")                                   # the blur of YouTube's coding, measured on one of these noises
i = ~np.arange(256) & 255; t = (((i & 15) << 3) + 0x84) << ((i & 0x70) >> 4)
RULES = {"unsigned": C.TAB["u8"], "signed": C.TAB["s8"], "A-law": C.TAB["alaw"], "mu-law": np.where(i & 0x80, 0x84 - t, t - 0x84) / 32768}
def slices(x, n): return np.lib.stride_tricks.sliding_window_view(x, n)

print("1. JPEG labels. The three short noises: the block of five labels, likeness (1 identical, 0 unrelated)")
def seg(tc, cid, ss, se, al): return [255, 0xC4, 0, 20, tc, 1] + [0] * 15 + [0] + [255, 0xDA, 0, 8, 1, cid, tc & 15, ss, se, al]
T = []
for q in ((0x10, 1, 1, 5, 2), (0x11, 3, 1, 63, 1), (0x11, 2, 1, 63, 1), (0x10, 1, 6, 63, 2), (0x10, 1, 1, 63, 0x21)): T += seg(*q) + [127, 127]
T += [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]
for k, name in (("caf5ccfe", 192733), ("d7eb3980", 958540), ("06c77a84", 86016)):
    x = get(k)[1600:, 0][:12600]
    for e, v in RULES.items():
        h = np.convolve(v[T] - v[T][0], blur, "same"); h -= h.mean(); X = slices(x, len(h)); X = X - X.mean(1, keepdims=True)
        r = (X @ h) / np.sqrt((X ** 2).sum(1) * (h @ h) + 1e-9); print(f"   {name} {e:9s} best {r.max():.3f} at {r.argmax()}, middle value without sign {np.median(abs(r)):.3f}, places {len(r)}")
print("   The two long noises: one label of 14 bytes, average miss (0 perfect). 'Here' is the label before the 6,144 bytes; the end 01 is that of the first, coarse layer, 10 that of the one-bit layer")
for k, name, c in (("425f50ca", 657683, 113069), ("a77b5c54", 183263, 70799)):
    x = get(k)[1600:, 0]
    for e, v in RULES.items():
        for last in (0x10, 0x01):
            S = [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, last]; h = np.convolve(np.pad(v[S], 20, mode="edge"), blur, "same")[20:-20][1:-1]
            m = np.sqrt(((slices(x, len(h)) - h) ** 2).mean(1)); o = []
            for p in np.argsort(m):
                if all(abs(p - z) > 20 for z in o): o.append(int(p))
                if len(o) == 3: break
            print(f"   {name} {e:9s} end {last:02x}: here {m[c - 20:c].min():.3f} | middle {np.median(m):.2f} | lowest anywhere", [(z + 13, round(float(m[z]), 3)) for z in o])

print("2. Unreal noises: stretches whose best distance is 28 or 68 bytes, with a likeness of 0.4 or more, in the first 90,000 bytes")
for k, name in (("8f9439bb", 809259), ("fa8ce465", 150399), ("d23dbbbe", 990284), ("ff765913", 719594), ("d66ea459", 176309)):
    per = 2 if C.CL[k][0] == "s16" else 1; x = get(k)[1600:].reshape(-1); x = x[:np.flatnonzero(abs(x) > .02)[-1]]; W = 1500 // per; out = {28: [], 68: []}
    for s in range(0, min(len(x) - W, 90000 // per), W // 2):
        v = x[s:s + W]; c = [np.corrcoef(v[:-l], v[l:])[0, 1] for l in range(8, 120 // per + 1)]; l = (int(np.argmax(c)) + 8) * per
        if l in out and max(c) >= .4: out[l].append((s * per, round(float(max(c)), 2)))
    print(f"   {name} played as {C.CL[k]}: file about {len(x) * per + 448} bytes |", " | ".join(f"rows of {l}: {len(o)} stretches" + (f", from byte {o[0][0]} to {o[-1][0] + 1500}, likeness {min(q[1] for q in o)} to {max(q[1] for q in o)}" if o else "") for l, o in out.items()))

print("3. The height at bytes 208 to 223, before the blur, and in a random file after it")
rnd = np.random.default_rng(1).integers(0, 256, 148000); at = (rnd >= 208) & (rnd < 224)
for e, v in RULES.items(): h = np.convolve(v[rnd], blur, "same"); print(f"   {e:9s} {v[208:224].min():.3f} to {v[208:224].max():.3f} | random file: spread of all heights {h.std():.2f}, there {h[at].mean():.2f} = {h[at].mean() / h.std():.2f} spreads, spread there {h[at].std() / h.std():.2f}")
G = np.array(json.load(open(A + "files/gsm_frames.json"))["f47ccf3f"]["accepted_frames"]); p = glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)[1152:]; w = y[448:148000]; q = y[G[G * 33 >= 448] * 33]
print(f"   318834    measured: spread of all heights {w.std():.2f}, there {q.mean():.2f} = {q.mean() / w.std():.2f} spreads, spread there {q.std() / w.std():.2f}")

print("4. How long is the stretch with rows of 48 bytes? The sign of each height is the top bit of its byte. It is compared with the sign 48 bytes later. The two ends are those that best divide the sound in 'alike' and 'not alike', without use of any label")
print("   A one-bit layer of 128 x 128 blocks with three values has 6,144 bytes, so the comparison holds for 6,144 - 48 = 6,096 of them")
def stretch(x, row=48):
    s = np.sign(x - np.median(x)); a = (s[row:] == s[:-row]).astype(float); base = np.median(np.convolve(a, np.ones(3000) / 3000, "valid")); S = np.r_[0, np.cumsum(a - base)]; best = (-1, 0, 0)
    n = np.arange(len(S))                                               # the pair of ends with the highest (sum of agreement over the usual) divided by the root of the length
    for b in range(2000, len(S), 4):
        lo = max(0, b - 20000); d = (S[b] - S[lo:b - 1000]) / np.sqrt(b - n[lo:b - 1000]); j = int(d.argmax())
        if d[j] > best[0]: best = (float(d[j]), lo + j, b)
    z, p, q = best; return z / np.sqrt(base * (1 - base)), p, q, base, a[p:q].mean()
for name, x, c in ((657683, get("425f50ca")[1600:, 0], 113069), (183263, get("a77b5c54")[1600:, 0], 70799), (318834, y[448:], None)):
    x = x[:np.flatnonzero(np.abs(x) > .02)[-1]]
    for row in (48, 47, 50): z, p, q, base, m = stretch(x, row); print(f"   {name} rows of {row}: from {p} to {q}, {q - p} bytes" + (f" (label ends at {c}, so expected {c} to {c + 6096})" if c and row == 48 else "") + f" | alike there {m:.0%}, elsewhere {base:.0%} | score {z:.0f}")
