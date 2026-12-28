"""Every whole-number row width from 12 to half the length, with the frame rate undone first. For each shift: likeness of the colours
to themselves, minus the middle value of the shifts 3-12 to either side. 'Spreads' = that rise over its usual size at far shifts.
A width counts if it and its multiples stand well above the chance level printed on each line, and no simpler cause
explains it (line lengths in a text, the saving rhythm of the video). Usage: python3 -I widths.py > widths.txt"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
S = {"neo": rgb("neo")}
S["azo-0 (live)"] = undo_rate(raw601(LIVE, "azo-0-live"))[0]
for i in (1, 2, 3, 4): S[f"azo-{i}"] = undo_rate(rgb(f"azo-{i}"))[0]
S["azo-0 to 4 joined"] = np.concatenate([S["azo-0 (live)"]] + [S[f"azo-{i}"] for i in (1, 2, 3, 4)])
d = undo_rate(raw601(ARCH + "♐DIFF.webm", "diff"))[0][1:]; S["diff"] = d; S["diff green only"] = d[:, 1:2]
r = raw601(ARCH + "♐ROOT.webm", "root"); k = np.where(r.max(1) < 14, 0, np.arange(len(r))); np.maximum.accumulate(k, out=k); S["root as saved, black filled in"] = r[k]; S["root at 25"] = undo_rate(r[k])[0]
q = r[k]; c = np.cumsum(np.pad(q, ((201, 200), (0, 0)), mode="edge"), 0, dtype=np.float64); S["root, slow drift taken out"] = (q - (c[401:] - c[:-401]) / 401).astype(np.float32); S["root's black flashes"] = (r.max(1) < 14)[:, None] * 100.
for i in (0, 1, 2): S[f"form-{i}"] = rgb(f"form-{i}")
S["form-0 to 2 joined"] = np.concatenate([S[f"form-{i}"] for i in (0, 1, 2)])
for n, x in S.items():
    H = len(x) // 2; ac = autocorr(x, min(H + 15, len(x) - 2)); side = np.sort(np.stack([np.roll(ac, s) for s in (*range(-12, -2), *range(3, 13))]), 0); up = ac - (side[9] + side[10]) / 2
    L = np.arange(12, min(H, len(ac) - 13)); u = up[L]; w = np.sqrt(1 - L / len(x)); far = L > len(L) // 10; sd = 1.4826 * np.median(np.abs(u[far] * w[far])); z = u * w / sd; o = np.argsort(-z)[:6]
    # comb: average z over the first 8 multiples that fit, for every width up to an eighth of the range
    W = np.arange(20, len(L) // 8); comb = sum(z[k * W - 12] for k in range(1, 9)) / np.sqrt(8); t = np.argsort(-comb)[:3]
    print(f"{n}: {len(x)} colours, widths 12-{L[-1]} ({len(L)} tried). Best single: " + ", ".join(f"{L[i]} ({z[i]:.1f})" for i in o) + f" | chance best about {np.sqrt(2 * np.log(len(L))):.1f} | best with its first 8 multiples ({len(W)} tried): " + ", ".join(f"{W[i]} ({comb[i]:.1f})" for i in t), flush=True)
