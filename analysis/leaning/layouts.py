"""B of CHECKS.txt: is any other picture of set.npz out of its layout?   nice PY -B analysis/leaning/layouts.py GALLERY.npz > analysis/leaning/layouts.txt   (project folder; GALLERY.npz: analysis/pictures-study/gallery.py). Writes layouts.tsv"""
import sys, csv, numpy as np
sys.path[:0] = ["analysis/leaning", "analysis/pictures-study"]
from fix import load, SET
from pic import load as frames
from unrate import fit, source_index
from PIL import Image
Z = np.load(SET); X = load(); G = np.load(sys.argv[1]); T = {r["name"]: r for r in csv.DictReader(open("analysis/shared-sources/set.tsv"), delimiter="\t")}
O = "viewer/composites/one-offs/"; S = "viewer/composites/series/"; g = np.random.default_rng(17); D8 = np.arange(-12, 13); KS = (1, 2, 3, 4)
def grey(a): a = np.asarray(a, np.float32); m = a[..., 0] >= 0; return np.where(m, np.maximum(a, 0) @ np.float32([.299, .587, .114]), 0).astype(np.float32), m
def slow(f, sp, w, h, skip=0, folder=O):
    "second program: repeated frames out by analysis/pictures-study/unrate.py, one frame kept for each pixel"
    p = frames([folder + f]); _, ph, _ = fit(p, sp); s = source_index(len(p), sp, ph); p = p[np.r_[True, np.diff(s) > 0]][skip:]; p = p[:w * h]; return np.r_[p, np.full((w * h - len(p), 3), -1.)].reshape(h, w, 3)
def partners():
    P = {"BROTHER": ("the corrected array", X["BROTHER"]), "LOCK": ("RELOCK", Z["RELOCK"]), "RELOCK": ("LOCK, copy of 2022", Z["LOCK"])}
    for n, h in (("BRILL 49999", 50), ("BRINE", 160), ("NIL", 31)): P[n] = ("BRILL, copy of 2022", Z["BRILL"][:h])
    P["BRILL"] = ("BRILL 49999 (first 50 rows)", np.r_[Z["BRILL 49999"], np.full((950, 1000, 3), -1)])
    A = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(np.int16); P["GOLDEN"] = ("copy of 2022", A)
    for k in Z.files:
        if k.startswith("GOLDEN "):
            y0, y1, x0, x1 = {"top left": (0, 376, 0, 384), "top right": (0, 376, 386, 769), "bottom left": (386, 674, 0, 384), "bottom right": (386, 674, 386, 769), "strip": (676, 769, 0, 769)}[k[7:].split(",")[0]]
            q = A[y0:y1, x0:x1]; P[k] = ("copy of 2022", q[(1 - y0) % 2::2, (1 - x0) % 2::2] if k.endswith("second") else q)
    P["DEPTH"] = ("HARVEST, rows 0 to 171", Z["HARVEST"][:172]); P["HARVEST"] = ("DEPTH (first 172 rows)", np.r_[Z["DEPTH"], np.full((528, 700, 3), -1)]); P["HARVEST top left, first"] = ("DEPTH (first 170 rows)", np.r_[Z["DEPTH"][2:, :372], np.full((148, 372, 3), -1)]); P["HARVEST top right"] = ("DEPTH (first 170 rows)", np.r_[Z["DEPTH"][2:, 376:], np.full((151, 324, 3), -1)])
    P["CLEAN"] = ("picture of the wiki page", G["CLEAN"]); P["LOYAL"] = ("first frame left out", frames([O + "loyal.rgb"])[1:].reshape(256, 256, 3)); P["RAPID"] = ("first frame left out", frames([O + "rapid.rgb"])[1:].reshape(500, 500, 3)); P["BROAD"] = ("picture of the wiki page", G["BROAD"])
    for n, w, h in (("PORT", 332, 332), ("RUN", 449, 449), ("NODE", 699, 299), ("CFO", 365, 271), ("GEN", 240, 208), ("COEF", 83, 76)): P[n] = ("unrate.py", slow(n.lower() + ".rgb", 25, w, h))
    F = np.concatenate([slow(f"fond-{i}.rgb", 4, 5700, 1, 0, S)[0] for i in range(8)]).reshape(228, 200, 3); L, B = Z["FOND lines"], Z["FOND bands"]; cl = lambda p: [int(np.abs(F.astype(int) - p[:, [c]]).mean((0, 2)).argmin()) for c in range(p.shape[1])]
    P["FOND bands"] = ("unrate.py", F[:, cl(B)]); P["FOND lines"] = ("unrate.py", F[:, cl(L)])
    J = frames([O + "jalvinsach.rgb"]).reshape(250, 1000, 3)[2:]; P["JALVINSACH even rows"] = ("left half at 1,000 wide", J[:, :500]); P["JALVINSACH odd rows"] = ("right half at 1,000 wide", J[:, 500:])
    b = frames([O + "bring.rgb"]); r = np.full((147 * 147, 3), -1.); k = np.floor(np.arange(len(b)) * 2.).astype(int); k = k[k < 147 * 147]; r[k] = b[:len(k)]; P["BRING"] = ("frames laid again", r.reshape(147, 147, 3))
    return P
def against(a, b):
    "B1: for each block of rows the best shift of the list"
    H, W = a.shape[:2]; n = 8 if H >= 64 else 4 if H >= 16 else 1; ya, ma = grey(a); yb, mb = grey(b); ya, ma, yb, mb = (v.ravel() for v in (ya, ma, yb, mb)); out = []
    for y in range(0, H, n):
        s = np.arange(y * W, min(H, y + n) * W); c = []
        for d in range(-40, 41):
            t = s + d; k = (t >= 0) & (t < len(yb)); i, j = s[k], t[k]; q = ma[i] & mb[j]; u, v = ya[i][q], yb[j][q]; c.append(np.corrcoef(u, v)[0, 1] if q.sum() > 30 and u.std() > 0 and v.std() > 0 else -1)
        c = np.array(c); e = int(c.argmax()); out.append((y, min(H, y + n) - 1, e - 40, c[e], c[40]))
    return out
def flat(a):
    y, m = grey(a); y, m = y.ravel().astype(np.float64), m.ravel().astype(float); k = np.ones(41); n = np.convolve(m, k, "same"); z = (y - np.convolve(y * m, k, "same") / np.maximum(n, 1)) * m; return z / z.std()
def surplus(z, W):
    "T(p, e): rows (cuts averaged by four) x 7"
    N = len(z); C = np.arange(5 * W, N - 5 * W, max(1, W // 4)); PR = []
    for k in KS:
        P = np.empty((len(C), len(D8)))
        for j, d in enumerate(D8):
            L = k * W + d; q = np.zeros(N); q[:N - L] = z[:N - L] * z[L:]; cs = np.r_[0, np.cumsum(q)]; P[:, j] = cs[C] - cs[C - L]      # pairs s < p <= s + L
        P /= k * W; law = np.median(P, 0) if len(P) > 40 else P.mean(0); PR.append((P, law))
    T = np.zeros((len(C), 7))
    for P, law in PR:
        p = P[:, 3:-3]; p = p - p.mean(1, keepdims=True); p = p / (np.linalg.norm(p, axis=1, keepdims=True) + 1e-9)
        for e in range(-3, 4): q = law[3 - e:len(D8) - 3 - e]; q = q - q.mean(); T[:, e + 3] += p @ (q / (np.linalg.norm(q) + 1e-9)) / len(KS)
    n = len(C) // 4 * 4; return C[:n:4] + W // 2, T[:n].reshape(-1, 4, 7).mean(1)
def phases(z):
    f = np.fft.rfft(z); return np.fft.irfft(np.abs(f) * np.exp(2j * np.pi * g.random(len(f))), len(z))
def inside(a):
    H, W = a.shape[:2]
    if H < 24 or W < 24: return None
    z = flat(a); at, T = surplus(z, W); gain = T.max(1) - T[:, 3]; e = T.argmax(1) - 3; lim = max((lambda t: (t.max(1) - t[:, 3]).max())(surplus(phases(z), W)[1]) for _ in range(20)); hit = 0
    for _ in range(20):
        p = int(g.integers(.1 * len(z), .9 * len(z))); q = np.insert(z, p, z[p]); A2, t = surplus(q, W); near = np.abs(A2 - p) <= 1.5 * W
        if near.any(): i = np.flatnonzero(near)[(t[near].max(1) - t[near][:, 3]).argmax()]; hit += t[i].max() - t[i, 3] > lim and t[i].argmax() == 4
    c = np.flatnonzero((gain > lim) & (e != 0)); return lim, hit, [(int(at[i] // W), int(e[i])) for i in c], len(at)
def joins(a, ends):
    H, W = a.shape[:2]; z = flat(a); at, _ = surplus(z, W); C = np.array(ends); R = []
    law = []
    for k in KS:
        P = np.array([[(lambda L: float((z[max(0, p - L):p] * z[max(0, p - L) + L:p + L][:min(L, p)]).sum()) if p + L <= len(z) else 0.)(k * W + d) for d in D8] for p in np.r_[C, np.arange(5 * W, len(z) - 5 * W, W * 3)]]); law.append((P[:len(C)], np.median(P[len(C):], 0)))
    T = np.zeros((len(C), 7))
    for P, l in law:
        p = P[:, 3:-3]; p = p - p.mean(1, keepdims=True); p /= np.linalg.norm(p, axis=1, keepdims=True) + 1e-9
        for e in range(-3, 4): q = l[3 - e:len(D8) - 3 - e]; q = q - q.mean(); T[:, e + 3] += p @ (q / np.linalg.norm(q)) / len(KS)
    return T
if __name__ == "__main__":
    P = partners(); rows = []; print("B1 and B2, every picture")
    for k in [*Z.files, "BROTHER, corrected"]:
        a = (X["BROTHER"] if k == "BROTHER, corrected" else Z[k]).astype(np.int16); H, W = a.shape[:2]; o = [k, W, H]; t = f"{k} {W} x {H}: "
        if k in P:
            n, b = P[k]; r = against(a, np.asarray(b, np.float32)); seen = [x for x in r if x[3] >= .3]; off = [x for x in seen if x[2] and x[3] > x[4] + .1]; o += [n, len(r), len(seen), len(off), ("rows %d to %d" % (off[0][0], off[-1][1]) if off else ""), " ".join(sorted({f"{x[2]:+d}" for x in off}, key=int)), "%.2f" % np.median([x[3] for x in seen]) if seen else ""]
        else: o += ["none held", "", "", "", "", "", ""]
        i = inside(a); o += ["%.2f" % i[0], i[1], len(i[2]), " ".join(f"{y}:{e:+d}" for y, e in i[2][:12]), i[3]] if i else ["", "too small", "", "", ""]
        rows.append(o); print(" | ".join(map(str, o)), flush=True)
    with open("analysis/leaning/layouts.tsv", "w") as f: w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow("picture width height partner blocks seen off off_rows shifts likeness limit found_of_20 slips slip_rows rows_tested".split()); w.writerows(rows)
    print("B4, joins between files: best e at each join")
    def show(n, a, ends): T = joins(a.astype(np.int16), ends); e = T.argmax(1) - 3; print(n, "|", " ".join(f"{v:+d}" if v else "0" for v in e), "| mean T for -3 to 3:", T.mean(0).round(3), flush=True); return e
    e = show("BROTHER, set.npz", Z["BROTHER"], np.cumsum([8196] * 16 + [8197] * 15)); print("   0-1 to 14-15 with 0:", int((e[:15] == 0).sum()), "of 15 | 15-16 to 30-31 with +1:", int((e[15:] == 1).sum()), "of 16")
    e = show("BROTHER, corrected", X["BROTHER"], np.arange(1, 32) * 8196); print("   with 0:", int((e == 0).sum()), "of 31")
    show("CLEAN, set.npz", Z["CLEAN"], np.arange(1, 8) * 32771); show("CLEAN, wiki page", G["CLEAN"], np.arange(1, 8) * 32768)
    show("BRINE", Z["BRINE"], np.arange(1, 16) * 10000); show("BROAD", Z["BROAD"], np.arange(1, 10) * 100000); show("FORM", Z["FORM"], np.arange(1, 3) * 113850)
    show("FMI", Z["FMI"], np.arange(1, 14) * (78 * 92 // 16))
