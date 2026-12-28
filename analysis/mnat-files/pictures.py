"""Claim B: the one-bit layers of the JPEGs in two season 15 clips, decoded from the MP4 files without cleaning.
usage, from the project folder: PYTHON -B analysis/mnat-files/pictures.py OUT.png > analysis/mnat-files/pictures.txt"""
import glob, subprocess, sys, numpy as np
sys.path.insert(0, "analysis/season15/ue4"); sys.argv, args = ["x"], sys.argv; import clips
seg = lambda tc, cid, ss, se, al: [255, 0xC4, 0, 20, tc, 1] + [0] * 16 + [255, 0xDA, 0, 8, 1, cid, tc & 15, ss, se, al, 127, 127]
T = seg(16, 1, 1, 5, 2) + seg(17, 3, 1, 63, 1) + seg(17, 2, 1, 63, 1) + seg(16, 1, 6, 63, 2) + seg(16, 1, 1, 63, 0x21) + [255, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]
def dec(n):
    f = glob.glob(f"archive-org/first-channel-clips/original/♐{n}-*.mp4")[0]; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float); return x
bit = np.unpackbits(np.arange(256, dtype="u1")[:, None], axis=1)                   # 256 x 8, highest bit first
def layer(x, tab, colour0):
    out = np.zeros(128 * 128 * 3, int)
    for i, v in enumerate(x[:6144]):
        ok = np.arange(256)
        if colour0: ok = ok[(bit[:, [(j) for j in range(8) if (8 * i + j) % 3]] == 0).all(1)]
        out[8 * i:8 * i + 8] = bit[ok[np.abs(tab[ok] - v).argmin()]]
    return out.reshape(128, 128, 3)
def blurred(x, tab):
    """bytes with colour bits 0 whose blurred sound is nearest to x; the blur (25 values and a level) is fitted in turn with the bytes"""
    n = 6144; x = x[:n]; ok = [np.arange(256)[(bit[:, [j for j in range(8) if (8 * i + j) % 3]] == 0).all(1)] for i in range(3)]; H = clips.H; level = 0.0
    b = np.array([ok[i % 3][np.abs(tab[ok[i % 3]] - x[i]).argmin()] for i in range(n)])
    for turn in range(5):
        G = np.correlate(H, H, "full"); c = 24; y = x - level; e = np.correlate(np.pad(y - np.convolve(tab[b], H, "same"), 12), H, "valid")   # e: remainder seen through the filter
        def move(i, d):
            lo, hi = max(0, i - c), min(n, i + c + 1); e[lo:hi] -= d * G[lo - i + c:hi - i + c]
        for sweep in range(60):
            ch = 0
            for i in range(n - 1):
                d = tab[ok[i % 3]] - tab[b[i]]; f = tab[ok[(i + 1) % 3]] - tab[b[i + 1]]
                J = -2 * (d[:, None] * e[i] + f[None] * e[i + 1]) + G[c] * (d[:, None] ** 2 + f[None] ** 2) + 2 * G[c + 1] * d[:, None] * f[None]; u, v = np.unravel_index(J.argmin(), J.shape)
                if J[u, v] < -1e-9: move(i, d[u]); move(i + 1, f[v]); b[i] = ok[i % 3][u]; b[i + 1] = ok[(i + 1) % 3][v]; ch += 1
            if not ch: break
        v = np.pad(tab[b], 12); M = np.c_[np.lib.stride_tricks.sliding_window_view(v, 25)[:, ::-1], np.ones(n)]; w = np.linalg.lstsq(M, x, rcond=None)[0]; rest = x - M @ w; H, level = w[:25], w[25]
        print("   blur fitted, turn", turn + 1, "remainder, share of the power", round(float((rest ** 2).mean() / x.var()), 4), "middle of the filter", H[10:15].round(2), "level", round(float(level), 3))
    return np.unpackbits(b.astype("u1")).reshape(128, 128, 3)
R = {}
for n, e in (("62963", "u8"), ("7965", "alaw")):
    x = dec(n)[1600:14600]; t = clips.lp(clips.TAB[e][T], 1); r = clips.ncc(x, t); k = int(r.argmax()); far = np.r_[r[:max(k - 200, 0)], r[k + 200:]].max(); s = k + len(T)
    print(f"{n} as {e}: libjpeg's row of labels, {len(T)} bytes, fits at {r[k]:.3f} at place {k}; elsewhere at most {far:.3f}; other formats", {q: round(float(clips.ncc(x, clips.lp(clips.TAB[q][T], 1)).max()), 2) for q in clips.TAB if q != e})
    b = np.sign(x[s:s + 6144]); print("   sign of a height equal to that N bytes later:", {N: round(float((b[N:] == b[:-N]).mean()), 3) for N in (46, 47, 48, 49, 50)}, "heights left after the labels", int(np.flatnonzero(abs(x) > .02)[-1]) - s)
    R[n] = [layer(x[s:], clips.TAB[e], c) for c in (False, True)] + [blurred(x[s:], clips.TAB[e])]
for i, w in enumerate(("(i) all bytes allowed", "(ii) colour bits 0", "(iii) blur fitted")):
    A, B = (R[n][i][..., 0] for n in ("62963", "7965")); m = {f"moved {d} {ax}": round(float((A == np.roll(B, d, a)).mean()), 3) for a, ax in ((0, "rows"), (1, "columns")) for d in (16, 32, 64)}
    print(w, "agreement of the brightness bits", round(float((A == B).mean()), 4), m, "share of ones", round(float(A.mean()), 3), round(float(B.mean()), 3), "colour bits 0:", [round(float((R[n][i][..., 1:] == 0).mean()), 3) for n in R])
L = {n: np.load(f"analysis/season15/files/jpeg/{k}_refine.npy").reshape(128, 128, -1)[..., 0] for n, k in (("62963", "caf5ccfe"), ("7965", "d7eb3980"))}
print("against the cleaned layers of the wiki page:", {n: [round(float((R[n][i][..., 0] == (L[n] > 0)).mean()), 4) for i in (0, 1, 2)] for n in L}, "moved by 16 rows", {n: round(float((R[n][2][..., 0] == np.roll(L[n] > 0, 16, 0)).mean()), 4) for n in L}, "cleaned pair:", round(float(((L["62963"] > 0) == (L["7965"] > 0)).mean()), 4))
P = (np.arange(128 * 128) * 3 % 8).reshape(128, 128); A, B = (R[n][2][..., 0] for n in ("62963", "7965"))
print("descriptive: agreement by the place of the bit in its byte, highest first:", [round(float((A == B)[P == p].mean()), 3) for p in range(8)], "with our layers", {n: [round(float((R[n][2][..., 0] == (L[n] > 0))[P == p].mean()), 3) for p in range(8)] for n in L})
from PIL import Image
g = np.full((276, 2 * 256 + 60), 90, "u1")
for j, n in enumerate(R): g[10:266, 20 + j * 276:276 + j * 276] = np.kron(R[n][2][..., 0], np.ones((2, 2))) * 235 + 12
Image.fromarray(g).save(args[1], optimize=True)
