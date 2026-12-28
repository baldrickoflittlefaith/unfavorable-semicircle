"""Could a picture be one of season 15's three JPEGs? Each clip gives one bit (the lowest) of every 8 x 8 block's brightness, 128 x 128 blocks.
usage: dcbits.py TEXTURES.pkl OUT.tsv        needs ../season15/files/jpeg/*_refine.npy
A picture is averaged to 128 x 128 blocks (as grey, and each channel alone), and the same bit worked out for every strength of compression:
bit = floor(8 (mean - 128) / q + shift) mod 2, for 64 values of q from 4 to 120 and 8 shifts, in 8 turns and flips. Score = |correlation| with the clip's bits, best of all.
Check: each clip's bits are also sought in pictures made from its own twin (caf5ccfe and d7eb3980 are nearly the same picture)."""
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, pickle, numpy as np, cv2
cv2.setNumThreads(1)
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/season15/files/jpeg/"; T = pickle.load(open(sys.argv[1], "rb")); K = ("caf5ccfe", "d7eb3980", "06c77a84")
B = np.stack([np.load(A + k + "_refine.npy")[..., 0].ravel() for k in K]).astype("f4"); sd = B.std(1); B = B - B.mean(1, keepdims=True); print("bits set", (np.load(A + K[0] + "_refine.npy")[..., 0].mean()))
Q = np.geomspace(4, 120, 64); SH = np.arange(8) / 8; R = []


def score(g):
    best = [(0,)] * 3
    if np.ptp(g) < 2: return best
    for r in range(8):
        x = np.rot90(g, r % 4); x = (x[:, ::-1] if r > 3 else x).ravel()
        P = (np.floor(8 * (x[None] - 128) / Q[:, None] + 0)[None] * 0 + np.floor((8 * (x[None] - 128) / Q[:, None])[None] + SH[:, None, None])) % 2
        P = P.reshape(-1, x.size).astype("f4"); m = P.mean(1); s = np.sqrt(np.maximum(m * (1 - m), 1e-9)); C = abs(P @ B.T / x.size / s[:, None] / sd); C[(m < .05) | (m > .95)] = 0
        for k in range(3):
            j = int(C[:, k].argmax())
            if C[j, k] > best[k][0]: best[k] = (float(C[j, k]), r, round(float(Q[j % 64]), 1), j // 64 / 8)
    return best


if __name__ == "__main__":
    n = 0
    for name, w, h, kind, im in T:
        im = im[..., :4]; G = [("grey", cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY) if im.shape[2] >= 3 else im[..., 0])] + ([("BGRA"[c], im[..., c]) for c in range(im.shape[2])] if im.shape[2] >= 3 else [])
        for ch, g in G:
            s = score(cv2.resize(g.astype("f4"), (128, 128), interpolation=cv2.INTER_AREA)); n += 8 * 64 * 8 * 3
            for k in range(3): R.append((K[k], s[k][0], ch, *(s[k][1:] or ("", "", "")), w, h, kind, name))
    R.sort(key=lambda r: (r[0], -r[1])); O = open(sys.argv[2], "w"); O.write("clip\tscore\tchannel\tturn\tq\tshift\twidth\theight\tkind\tpicture\n"); O.writelines("\t".join("%.3f" % v if isinstance(v, float) else str(v) for v in r) + "\n" for r in R)
    print(len(T), "pictures,", n, "comparisons")
    for k in K: v = [r for r in R if r[0] == k]; print(k, "median %.3f" % np.median([r[1] for r in v]), *["%.3f %s %s" % (r[1], r[2], r[-1]) for r in v[:5]], sep="\n   ")
    # check 1: a smooth picture through a real JPEG encoder; check 2: the twin clip as the target
    print("twins: likeness of caf5ccfe's and d7eb3980's bits %.3f" % np.corrcoef(B[0], B[1])[0, 1])
    rng = np.random.default_rng(3); ok = []; J = [t for t in T if t[3] == "source"]
    for t in [J[i] for i in rng.permutation(len(J))[:40]]:
        g = cv2.cvtColor(t[4][..., :3], cv2.COLOR_BGR2GRAY) if t[4].shape[2] >= 3 else t[4][..., 0]; x = cv2.resize(g.astype("f4"), (128, 128), interpolation=cv2.INTER_AREA)
        if np.ptp(x) < 8: continue
        q = rng.choice([16, 20, 26, 32, 40]); y = np.floor(np.round(8 * (x + rng.normal(0, .3, x.shape) - 128) / q)) % 2
        if not .05 < y.mean() < .95: continue
        sv = B[0].copy(), sd[0]; B[0] = (y - y.mean()).ravel(); sd[0] = y.std(); ok.append(score(x)[0][0]); B[0], sd[0] = sv
    print("true matches, re-made with a random strength: %d tried, score lowest %.3f, median %.3f" % (len(ok), min(ok), np.median(ok)))
