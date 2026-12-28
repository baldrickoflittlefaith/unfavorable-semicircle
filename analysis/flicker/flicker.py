"""Search one or more videos for the 19 frames of flicker that CRIMP and RECOVER share. CHECKS.txt explains the two tests.

python3 flicker.py LIST OUTFOLDER [PART PARTS]
LIST: a table with tabs: collection, name, frames, stream facts, path. One result file is written for each video; finished ones are kept."""
import json, subprocess, sys, os
from pathlib import Path
import numpy as np

ORDER = "ABCADCACCDCCACBECDD"
N, LAGS, BLOCK = 19, 23, 8192
HELD = [2, 3, 4, 5, 6, 10, 15, 30]


def variants():
    """name of the group, name, and which of the 19 frames follow each other"""
    k = list(range(N))
    v = [("whole", "whole", k), ("first 10", "first 10", k[:10]), ("last 10", "last 10", k[9:])]
    v += [("one missing", f"without {i}", k[:i] + k[i + 1:]) for i in range(1, N - 1)]
    v += [("one repeated", f"{i} twice", k[:i] + [i] + k[i:]) for i in k]
    v += [("every second", f"every second from {p}", k[p::2]) for p in (0, 1)]
    for name, step in (("30 to 25", 6), ("30 to 24", 5), ("30 to 20", 3)):
        v += [(name, f"{name}, phase {p}", [i for i in k if i % step != p]) for p in range(step)]
    for name, step in (("25 to 30", 5), ("24 to 30", 4)):
        v += [(name, f"{name}, phase {p}", [j for i in k for j in [i] * (1 + (i % step == p))]) for p in range(step)]
    return v + [(g + " backward", n + " backward", i[::-1]) for g, n, i in v]


def shams(count=40):
    r = np.random.default_rng(19)
    return [("sham", f"sham {i}", r.permutation(N).tolist()) for i in range(count)]


def kernels(vs):
    """For each variant the weights of the distances (frame, lag): inside A, C, D; A-C; A-D; C-D; all pairs."""
    K = np.zeros((len(vs), 5, LAGS + 1, LAGS), "f4")
    for q, (_, _, idx) in enumerate(vs):
        s = [ORDER[i] for i in idx]
        for a in range(len(s)):
            for b in range(a + 1, len(s)):
                pair = "".join(sorted(s[a] + s[b]))
                kind = {"AA": 0, "CC": 0, "DD": 0, "AC": 1, "AD": 2, "CD": 3}.get(pair)
                if kind is not None: K[q, kind, a, b - a - 1] = 1
                K[q, 4, a, b - a - 1] = 1 / len(s)
        for kind in range(4): K[q, kind] /= max(K[q, kind].sum(), 1)
    return K


def shrink(w):
    """matrix that averages w points to 25 cells; a frame of 52 loses its outermost points"""
    e = np.linspace(1, 51, 26) if w == 52 else np.linspace(0, w, 26)
    return np.array([[max(0, min(e[i + 1], x + 1) - max(e[i], x)) for x in range(w)] for i in range(25)], "f4") / (e[1] - e[0])


def cells(raw, w):
    """25 x 25 cells of brightness and 2 x 25 cells of color for each frame; squared distances weigh all points alike"""
    y = raw[:, :w * w].reshape(-1, w, w)
    if w == 50:
        t = y.astype("u2"); t = t[:, ::2] + t[:, 1::2]; y = (t[:, :, ::2] + t[:, :, 1::2]).astype("f4") / 4
    else:
        m = shrink(w); y = np.einsum("ax,nxz,bz->nab", m, y.astype("f4"), m, optimize=True)
    c = w // 2; u = raw[:, w * w:].reshape(-1, 2, c, c).astype("f4")
    e = np.linspace(0, c, 6).astype(int)
    u = np.add.reduceat(np.add.reduceat(u, e[:-1], 2), e[:-1], 3) / np.outer(np.diff(e), np.diff(e)) * 5
    return np.concatenate([y.reshape(len(y), -1), u.reshape(len(u), -1)], 1).astype("f4")


def frames(path, w):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough",
                          "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    size = w * w + 2 * (w // 2) ** 2
    while b := p.stdout.read(size * BLOCK): yield np.frombuffer(b, "u1").reshape(-1, size)
    if p.wait(): raise RuntimeError("ffmpeg failed on " + path)


class Search:
    def __init__(self, template):
        self.v = variants(); self.all = self.v + shams()
        self.groups = [g for g, _, _ in self.all]
        self.K = kernels(self.all).reshape(len(self.all) * 5, -1).T.copy()      # (24 x 23, kernels)
        self.few = [i for i, g in enumerate(self.groups) if g.split(" back")[0] in ("whole", "first 10", "last 10", "sham")]
        self.len = np.array([len(i) for _, _, i in self.all])
        t = template[:, :625]; P = []
        for _, _, i in self.all: x = t[i] - t[i].mean(0); P.append(x / np.linalg.norm(x))
        u = np.linalg.svd(t - t.mean(0), full_matrices=False)[2][:6]            # six pictures hold 99% of the flicker
        self.u = u
        T = np.zeros((len(self.all), LAGS + 1, 6), "f4")
        for q, x in enumerate(P): T[q, :len(x)] = x @ u.T
        self.T = T.reshape(len(self.all), -1).T.copy()

    def values(self, f, which=None):
        """order and picture values, (start, variant). f: cells of consecutive frames, with LAGS + 1 more at the end"""
        q = np.arange(len(self.all)) if which is None else np.array(which)
        n = len(f); m = n - LAGS
        f = f - f.mean(0); D = np.zeros((n, LAGS), "f4")
        for d in range(1, LAGS + 1):
            x = f[d:] - f[:-d]; D[:n - d, d - 1] = np.einsum("ij,ij->i", x, x)
        K = self.K.reshape(-1, len(self.all), 5)[:, q].reshape(self.K.shape[0], -1); T = self.T[:, q]
        win = lambda x: np.lib.stride_tricks.sliding_window_view(x, LAGS + 1, 0).transpose(0, 2, 1)[:m]
        lit = f[:, :625] @ self.u.T
        O = np.full((m, len(q)), -9, "f4"); R = np.zeros((m, len(q)), "f4")
        wd, wl = win(D), win(lit)
        for a in range(0, m, 1024):
            s = (wd[a:a + 1024].reshape(-1, K.shape[0]) @ K).reshape(-1, len(q), 5)
            least = s[:, :, 1:4].min(2)
            O[a:a + 1024] = np.where(least >= 400, 1 - s[:, :, 0] / np.maximum(least, 1), -9)
            r = wl[a:a + 1024].reshape(-1, T.shape[0]) @ T
            R[a:a + 1024] = np.where(s[:, :, 4] >= 400, r / np.sqrt(np.maximum(s[:, :, 4], 1)), 0)
        # a variant that is shorter than the window may still end at the last frame, because the end is padded by the caller
        return O, R


def keep(best, group, names, starts, O, R, few=4):
    """keeps the highest values of each group, at least 10 frames apart"""
    for test, X in (("order", O), ("picture", np.abs(R))):
        for g in dict.fromkeys(group):
            c = [i for i, x in enumerate(group) if x == g]
            x = X[:, c]; top = x.max(1); l = best.setdefault(test, {}).setdefault(g, [])
            for i in np.argsort(-top)[:few * 8]:
                j = int(x[i].argmax()); v = float(top[i])
                if v <= -9 or (len(l) >= few and v <= l[-1][0]): break
                if any(abs(starts[i] - o[1]) < 10 and o[0] >= v for o in l): continue
                l[:] = sorted([o for o in l if abs(o[1] - starts[i]) >= 10] + [[round(v, 4), int(starts[i]), names[c[j]], round(float(R[i, c[j]]), 3), round(float(O[i, c[j]]), 3)]], reverse=True)[:few]


def search(s, blocks, long=False, seed=0):
    """goes through the cells of a video; returns the best values, true and shuffled"""
    best, chance = {}, {}; rng = np.random.default_rng(seed)
    streams = {h: [np.zeros((0, 675), "f4"), 0] for h in [1] + HELD}
    names = [n for _, n, _ in s.all]; changing = total = 0

    def run(h, f, first, block):
        if len(f) < LAGS + 1 or np.abs(np.diff(f, axis=0)).max() == 0: return
        which = None if h == 1 else s.few
        q = range(len(s.all)) if which is None else which
        g = [s.groups[i] if h == 1 else f"held {h}, {s.groups[i]}" for i in q]; n = [names[i] for i in q]
        O, R = s.values(f, which); keep(best, g, n, (first + np.arange(len(O))) * h, O, R)
        if not long or block % 8 == 0:
            O, R = s.values(f[rng.permutation(len(f))], which); keep(chance, g, n, (first + np.arange(len(O))) * h, O, R)

    b = 0
    for x in blocks:
        changing += int((np.abs(np.diff(x, axis=0)).max(1) > 2).sum())
        for h, st in streams.items():
            part = x if h == 1 else x[(h // 2 - total) % h::h]
            st[0] = np.concatenate([st[0], part])
            if len(st[0]) >= (BLOCK if h == 1 else 2048): 
                run(h, st[0], st[1], b); d = len(st[0]) - LAGS; st[0] = st[0][d:]; st[1] += d
        total += len(x); b += 1
    for h, st in streams.items():                                               # the end, padded with one far-off picture
        if len(st[0]): run(h, np.concatenate([st[0], np.tile(np.linspace(0, 255, 675, dtype="f4"), (LAGS, 1))]), st[1], 0)
    return dict(frames=total, changing=changing, best=best, chance=chance)


def template(path):
    f = np.concatenate([cells(b, 50) for b in frames(path, 50)]); return f[:N]


if __name__ == "__main__":
    rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; out = Path(sys.argv[2]); out.mkdir(exist_ok=True)
    part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    s = Search(template(next(r[4] for r in rows if r[1] == "crimp")))
    rows.sort(key=lambda r: int(r[2]))
    for r in rows[part::parts]:
        o = out / f"{r[0]}-{r[1]}.json"
        if o.exists(): continue
        w = int(r[3].split(",")[1]); long = int(r[2]) > 60000
        d = search(s, (cells(b, w) for b in frames(r[4], w)), long, len(r[1]))
        d.update(video=r[1], collection=r[0], size=w); t = o.with_suffix(".part"); t.write_text(json.dumps(d)); t.replace(o)
        print(r[1], d["frames"], flush=True)
