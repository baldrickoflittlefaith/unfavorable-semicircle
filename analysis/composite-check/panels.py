"""Pictures that contain a composite as a panel, or show a part of one, or smooth it: found by brightness at every place, at sizes 1.5% apart, in 8 turns; then the colour order (parts B3, C).
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/panels.py > analysis/composite-check/panels.txt      Writes panels.json. With words after it, only pictures whose name holds one of them."""
import sys; sys.path.insert(0, "analysis/composite-check")
from lib import *
from scipy.fft import rfft2, irfft2
from scipy.ndimage import gaussian_filter
def size(a, w, h, how=Image.BOX): return np.asarray(Image.fromarray(np.asarray(a, np.float32)).resize((max(1, w), max(1, h)), how), np.float32)
def size3(a, w, h, how=Image.BOX): return np.stack([size(a[..., c], w, h, how) for c in range(3)], -1)
def field(y):
    m = [next_fast_len(n, True) for n in y.shape]; z = y - y.mean(); I = np.pad(np.cumsum(np.cumsum(z, 0, dtype=np.float64), 1), ((1, 0), (1, 0))); J = np.pad(np.cumsum(np.cumsum(z.astype(np.float64) ** 2, 0), 1), ((1, 0), (1, 0))); return rfft2(z, m), I, J, m, y.shape
def ncc(F, t):
    f, I, J, m, sh = F; h, w = t.shape
    if h > sh[0] or w > sh[1]: return None
    t = t - t.mean(); e = (t ** 2).sum(dtype=np.float64); q = irfft2(f * np.conj(rfft2(t, m)), m)[:sh[0] - h + 1, :sh[1] - w + 1]; b = lambda S: S[h:, w:] - S[:-h, w:] - S[h:, :-w] + S[:-h, :-w]; v = b(J) - b(I) ** 2 / (h * w); q = np.where(v > h * w * .05, q / np.sqrt(np.maximum(v, 1e-6) * max(e, 1e-6)), 0); j = np.unravel_index(np.argmax(np.abs(q)), q.shape); return float(q[j]), int(j[0]), int(j[1])
def find(big, small, lo, hi, blur=1.5, work=450):
    """Where in `big` does `small` lie, drawn lo to hi times its own size? Returns (score, turn, scale, y, x) for each turn."""
    z = min(1, work / max(big.shape[:2])); B = gaussian_filter(size(bright(big), round(big.shape[1] * z), round(big.shape[0] * z)), blur); F = field(B); y = bright(small); out = {}
    for k in range(8):
        s = turn(y, k) if k else y; s = {0: y, 1: y[:, ::-1], 2: y[::-1], 3: y[::-1, ::-1], 4: y.T, 5: y.T[:, ::-1], 6: y.T[::-1], 7: y.T[::-1, ::-1]}[k]
        for step, around in ((1.015, None), (1.003, 1)):
            S = np.exp(np.arange(np.log(lo), np.log(hi) + 1e-9, np.log(step))) if around is None else out[k][1] * step ** np.arange(-6, 7) if k in out else []
            for c in S:
                h, w = round(s.shape[0] * c * z), round(s.shape[1] * c * z)
                if min(h, w) < 6: continue
                r = ncc(F, gaussian_filter(size(s, w, h, Image.BOX if c * z < 1 else Image.BICUBIC), blur))
                if r and (k not in out or abs(r[0]) > abs(out[k][0])): out[k] = (r[0], c, r[1] / z, r[2] / z)
    return out
def judge(big, small, lo, hi, part=False):
    """part: the picture is a piece of the reference, so the reference is the field."""
    a, b = (small, big) if part else (big, small); o = find(a, b, lo, hi); s = sorted(o, key=lambda k: -abs(o[k][0])); k = s[0]; c, z, y, x = o[k]; t = turn(b, k); H, W = round(t.shape[0] * z), round(t.shape[1] * z); best = None
    for ww in range(W - 3, W + 4):                                                     # to the exact pixel, at full size
        hh = round(ww * t.shape[0] / t.shape[1]); T = size3(t, ww, hh, Image.BOX if z < 1 else Image.NEAREST); tb = bright(T); y0, x0 = max(0, int(y) - 6), max(0, int(x) - 6); cut = a[y0:y0 + hh + 14, x0:x0 + ww + 14]
        if cut.shape[0] < hh or cut.shape[1] < ww: cut = a[max(0, a.shape[0] - hh - 14):, max(0, a.shape[1] - ww - 14):]; y0, x0 = a.shape[0] - cut.shape[0], a.shape[1] - cut.shape[1]
        r = ncc(field(bright(cut)), tb)
        if r and (best is None or abs(r[0]) > abs(best[0])): best = (r[0], r[1], r[2], T, cut, y0, x0)
    if best is None: return dict(recognised=False, note="does not fit")
    r, dy, dx, T, cut, y0, x0 = best; A = cut[dy:dy + T.shape[0], dx:dx + T.shape[1]]; P, V = (T, A) if part else (A, T); g = 1.5 * max(1, z); sm = [np.stack([gaussian_filter(q[..., c], g) for c in range(3)], -1) for q in (P, V)]; res = {}
    for nm, (p, v) in dict(plain=(P, V), smoothed=sm).items():
        p = 255 - p if r < 0 else p; d = verdict(p.reshape(-1, 3), v.reshape(-1, 3), np.repeat(np.arange(len(p)), p.shape[1])); t_ = d["table"]; res[nm] = dict(verdict=d["verdict"], strength=d["colour"], best=d["best"], best_scores=t_[d["best"]], second=d["second"], second_scores=t_[d["second"]], asis=t_["RGB"], strips=d["strips"], bright=round(abs(corr(bright(p), bright(v))), 3))
    n = abs(o[s[1]][0]); return dict(direction=TURNS[k], inverted=c < 0, score=round(abs(c), 3), next=TURNS[s[1]], next_score=round(n, 3), scale=round(T.shape[1] / t.shape[1], 3), at=[x0 + dx, y0 + dy], recognised=bool(abs(c) >= .7 and abs(c) - n >= .1), **res)

def lay(x, w, n=None):
    r = n or int((len(x) - int(w)) // w) + 1; i = np.round(np.arange(r) * w).astype(int)[:, None] + np.arange(int(round(w))); return x[np.minimum(i, len(x) - 1)]
one = lambda n: rgb("one-offs/" + n + ".rgb"); mem = {}
def R(n):
    if n in mem: return mem[n]
    A = lambda f, *q: np.concatenate([x[undo(x, f)] for p in q for g in sorted(glob.glob(C + p), key=key) if "2b" not in g for x in [np.fromfile(g, np.uint8).reshape(-1, 3).astype(np.float32)]])
    def hold(x, f, n, ph=.35): p = np.minimum(np.ceil((np.arange(n) + 1 - ph) * 30 / f).astype(int) - 1, len(x) - 1); return x[np.maximum(p, 0)]          # lost pixels show the frame before them
    def clipnum(k, w, h):
        z = np.load(f"analysis/blends/data/clips-{k}.npz"); m = np.array([int(re.search(r"\d+", str(s))[0]) for s in z["stem"]]); y, u, v = ((z["whole"].astype(float) - [16, 128, 128]) * 255 / [219, 224, 224]).T; c = np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1).clip(0, 255); V = np.full((w * h, 3), 0, np.float32); q = m < w * h; V[m[q]] = c[q]; return V.reshape(h, w, 3)
    def brill(): z = np.load("analysis/layout/tab.npz", allow_pickle=True); b = z["season"] == 99; V = np.zeros((30000, 3), np.float32); m = z["num"][b].astype(int); q = m < 30000; V[m[q]] = z["rgb"][b][q]; return V.reshape(30, 1000, 3)
    M = dict(lock=lambda: lay(one("lock"), 197.36, 250), relock=lambda: lay(one("relock"), 197.36, 250), lock180=lambda: lay(one("lock"), 180), lock190=lambda: lay(one("lock"), 190), lock250=lambda: hold(one("lock"), 38, 62500).reshape(250, 250, 3), port=lambda: lay(A(25, "one-offs/port.rgb"), 332), port398=lambda: lay(one("port"), 398), port332raw=lambda: lay(one("port"), 332), port398out=lambda: lay(A(25, "one-offs/port.rgb"), 398),
        run=lambda: lay(A(25, "one-offs/run.rgb"), 449), run539=lambda: lay(one("run"), 538), node=lambda: lay(A(25, "one-offs/node.rgb"), 699), node838=lambda: lay(one("node"), 838), cfo=lambda: lay(A(25, "one-offs/cfo.rgb"), 365), cfo438=lambda: lay(one("cfo"), 438), gen=lambda: lay(A(25, "one-offs/gen.rgb"), 240), gen288=lambda: lay(one("gen"), 288), golden=lambda: lay(one("golden"), 769), harvest=lambda: one("harvest").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8], harvest750=lambda: one("harvest").reshape(700, 750, 3),
        brother=lambda: lay(A(23, "series/brother-*.rgb"), 512), brother511=lambda: lay(A(23, "series/brother-*.rgb"), 511), clean=lambda: np.concatenate([hold(np.fromfile(C + f"series/clean-{i}.rgb", np.uint8).reshape(-1, 3).astype(np.float32), 31, 32768) for i in range(8)]).reshape(512, 512, 3), broad=lambda: lay(rgb("series/broad-*.rgb"), 1000), jalv=lambda: lay(one("jalvinsach"), 500), jeven=lambda: lay(one("jalvinsach"), 500)[::2], jodd=lambda: lay(one("jalvinsach"), 500)[1::2], rapid=lambda: lay(one("rapid"), 500), rapid499=lambda: lay(one("rapid"), 499),
        fond=lambda: rgb("series/fond-*.rgb")[np.concatenate([k * 42751 + np.round(np.arange(5700) * 7.5 + 3).astype(int) for k in range(8)])].reshape(228, 200, 3), brine=lambda: np.concatenate([hold(np.fromfile(C + f"brine/{i}.rgb", np.uint8).reshape(-1, 3).astype(np.float32), 30 * 541 / 540.5 if 0 else 55.5, 10000, 1) for i in range(16)]).reshape(160, 1000, 3), brine541=lambda: lay(rgb("brine/*.rgb"), 540.6), b49999=lambda: hold(one("brill-49999-long"), 38, 50000).reshape(50, 1000, 3), brill=brill, slim=lambda: lay(A(28.8, "series/slim-*.rgb"), 300), loyal=lambda: lay(one("loyal"), 256),
        bring=lambda: lay(one("bring"), 147), bring147=lambda: hold(one("bring"), 60, 21609).reshape(147, 147, 3) if 0 else np.repeat(one("bring"), 2, 0)[:21609].reshape(147, 147, 3), diagonal=lambda: lay(one("diagonal"), 210), form=lambda: lay(one("form-*"), 1664), breadth=lambda: lay(rgb("series/breadth-*.rgb"), 1376), revi=lambda: lay(A(25, "one-offs/revi.rgb"), 32), revi38=lambda: lay(one("revi"), 38), delock=lambda: None,
        el=lambda: clipnum("EL", 70, 70), lee=lambda: clipnum("LEE", 128, 128), ria=lambda: clipnum("RIA", 25, 25), mul=lambda: clipnum("MUL", 64, 64), nil=lambda: clipnum("NIL", 1000, 30), s5=lambda: 0)
    for s in range(1, 26): M[f"s{s}"] = (lambda s=s: rgb(f"clips/season-{s}.rgb"))
    M["s7b"] = lambda: rgb("clips/season-7b.rgb")
    if "@" in n: a, w = n.split("@"); mem[n] = lay(M[a](), float(w)); return mem[n]
    if ":" in n: a, b = n.split(":"); y0, y1, x0, x1 = map(int, b.split(",")); return R(a)[y0:y1, x0:x1]
    mem[n] = M[n](); return mem[n]
A_ = "analysis/"; Q = A_ + "pictures-study/gallery/"; DI = A_ + "dithering/"; GP = A_ + "golden-page/"
# picture, reference (name, or name:rows and columns), "in" (the reference lies in the picture) or "part" (the picture is a part of the reference)
JOBS = [(Q + "brother-512x512.png", "brother", "in"), (Q + "clean-512x512.png", "clean", "in"), (Q + "broad-1000-rows-filled.png", "broad", "in"), (Q + "fond-200x228.png", "fond", "in"), (Q + "rapid-500.png", "rapid", "in"), (Q + "rapid-499-straightened.png", "rapid499", "in"), (Q + "brother-511-straightened.png", "brother511:100,400,0,511", "in"), (Q + "slim-300-smoothed.png", "slim", "in"),
 (Q + "golden-quadrants-smoothed.png", "golden:0,376,0,384", "in"), (Q + "golden-quadrants-smoothed.png", "golden:0,360,385,769", "in"), (Q + "golden-quadrants-smoothed.png", "golden:385,675,0,384", "in"), (Q + "golden-quadrants-smoothed.png", "golden:385,675,385,769", "in"), (Q + "brill-family.png", "brill", "in"), (Q + "brill-family.png", "brine", "in"), (Q + "brill-family.png", "nil", "in"), (Q + "brill-family.png", "b49999", "in"),
 (DI + "smooth-jalvinsach.png", "jalv", "in"), (DI + "fig-harvest-tl-two-pictures.png", "harvest:2,320,0,372", "in"), (DI + "smooth-harvest-tr.png", "harvest:2,285,376,700", "in"), (DI + "smooth-harvest-bottom.png", "harvest:330,626,30,660", "in"), (DI + "smooth-rapid.png", "rapid", "in"), (DI + "fig-golden-tr-two-pictures.png", "golden:0,376,386,769", "in"), (DI + "smooth-golden-bl.png", "golden:386,674,0,384", "in"),
 (A_ + "brother-tile/brother-tiled.png", "brother", "in"), (A_ + "brother-texture/brother-exact.png", "brother", "in"), (A_ + "brother-texture/brother-exact-tiled.png", "brother", "in"), (A_ + "disputed-pages/cfo-four-copies.png", "cfo", "in"), (A_ + "second-pages/bring-sizes.png", "bring", "in"), (A_ + "second-pages/bring-sizes.png", "bring147", "in"), (A_ + "least-known/bring.png", "bring147", "in"),
 (A_ + "twitter-pages/revi-sizes.png", "revi", "in"), (A_ + "twitter-pages/revi-sizes.png", "revi38", "in"), (A_ + "true-sizes-page/port-widths.png", "port", "in"), (A_ + "true-sizes-page/port-widths.png", "port398", "in"), (A_ + "breadth-flat/breadth-flat-stretched.png", "breadth", "in"),
 (A_ + "blends/el-70-wide.png", "el", "in"), (A_ + "blends/lee-128-wide.png", "lee", "in"), (A_ + "blends/ria-25-wide.png", "ria", "in"), (A_ + "blends/lee-grey-areas.png", "lee", "in"), (A_ + "blends/mul-figures-five-readings.png", "mul:12,52,18,50", "in"), (A_ + "cab-mul/mul-orange-difference-removed.png", "mul", "in"),
 (GP + "fig-bottom-left.png", "golden:386,674,0,384", "in"), (GP + "fig-bottom-right.png", "golden:386,674,386,769", "in"), (GP + "fig-top-left.png", "golden:0,376,0,384", "in"), (GP + "fig-top-right.png", "golden:0,376,386,769", "in"), (GP + "fig-strip.png", "golden:676,769,386,769", "in"), (A_ + "forgery-test/OUR-FAKE-lock-better-not-original.png", "lock250", "in"), (A_ + "forgery-test/OUR-RECONSTRUCTION-clean-not-original.png", "clean", "in"), (A_ + "forgery-test/OUR-RECONSTRUCTION-golden-not-original.png", "golden", "in"), (A_ + "forgery-test/OUR-RECONSTRUCTION-brill-not-original.png", "brine", "in"),
 (A_ + "harvest-page/numbered.png", "harvest", "in"), (A_ + "june-2022/lock-seen-and-unseen.png", "lock250", "in"), (A_ + "numbered-brine/four-pictures.png", "brine541:0,100,0,541", "in"), (A_ + "repeat/composites.png", "lock", "in"), (A_ + "repeat/composites.png", "port", "in"), (A_ + "repeat/composites.png", "b49999", "in"), (A_ + "second-channel-page/frames-to-picture.png", "harvest", "in"), (A_ + "what-is-this-page/walk/frames-to-picture.png", "lock", "in"), (A_ + "shorter-pages/lock-rows.png", "lock", "in"), (A_ + "shorter-pages/lock-size.png", "lock250", "in"), (A_ + "shorter-pages/jalvinsach.png", "jeven", "in"), (A_ + "shorter-pages/jalvinsach.png", "jodd", "in"), (A_ + "sharpened/loyal-sharpened.png", "loyal:0,128,128,256", "in"),
 (A_ + "weaves/fig-jalvinsach.png", "jeven", "in"), (A_ + "woven-rule/woven-rule.png", "golden:0,376,0,384", "in"), (A_ + "woven-rule/woven-rule.png", "golden:386,674,386,769", "in"), (A_ + "woven-rule/woven-rule.png", "harvest:2,320,0,372", "in"), (A_ + "missing-page/complete.png", "brill:0,30,0,1000", "in"), (A_ + "brill-page/rows.png", "brill", "in"), (A_ + "family-pages/n-brill-rows.png", "brill", "in"), (A_ + "how-made-page/frames.png", "lock250", "in"),
 (A_ + "letters-pages/season-17-gaps.png", "s17@100", "in"), (A_ + "missing-page/scrambled.png", "s17@95", "in"), ("findings/season17-straightened.png", "s17@100", "in"), ("findings/season16-straightened.png", "s16@100", "in"), (WP_ := "analysis/widths-and-delock/pictures/port-message.png", "port", "part"), ("analysis/widths-and-delock/pictures/run-message.png", "run", "part"),
 (D + "GOLDEN_text.png", "golden", "part"), (D + "golden_text_oldthought.png", "golden", "part"), (D + "golden_text_xor.png", "golden", "part"), (D + "golden_text_interpolation.png", "golden", "part"), (D + "GOLDEN_there_is_always_more.png", "golden", "part"), (D + "HARVEST_text.png", "harvest750", "part"), (D + "HARVEST_text2.png", "harvest750", "part"), (D + "harvest_decompose.webp", "harvest750", "in"), (D + "harvest_decompose_north_west.png", "harvest750", "part"), (D + "harvest_decompose_south.webp", "harvest750", "part"), (D + "Node_+_harvest_flags.png", "harvest750:60,160,20,140", "in"), (D + "Node_+_harvest_flags.png", "node838:5,60,5,70", "in"),
 (D + "PORT_composite_-_bottom_left_corner_zoomed_in.png", "port398", "part"), (D + "PORT_composite_-_top_left_corner_zoomed_in.png", "port398", "part"), (D + "RAPID_shift.png", "rapid499", "in"), (D + "broad_narrow.png", "broad", "in"), (D + "Panhandles.png", "run539", "in"), (D + "recursive_CFO.png", "cfo438", "in"), (D + "FORM_0_-_right_side_detail.png", "form@1664", "part"), (D + "Harvest_composite_by_hellajt.png", "harvest750", "in")]
if __name__ == "__main__":
    import os
    want = sys.argv[1:]; J = "analysis/composite-check/panels.json"; res = json.load(open(J)) if want and os.path.exists(J) else {}
    for f, r, how in JOBS:
        if want and not any(w in f for w in want): continue
        if not os.path.exists(f): print("missing", f); continue
        P, ok = pic(f); P[~ok] = 0; b = R(r); s = P.shape[1] / b.shape[1]; lim = (max(.12 * s, 12 / b.shape[1]), min(1.0, P.shape[0] / b.shape[0] / s) * s * 1.02) if how == "in" else (1 / 12, 1.6)
        if how == "part": lim = (max(lim[0], 24 / P.shape[1]), min(lim[1], b.shape[1] / P.shape[1], b.shape[0] / P.shape[0]))
        try: d = judge(P, b, *lim, part=how == "part")
        except Exception as e: print(f, r, "FAILED", repr(e)); continue
        res[f + " | " + r] = d; print(f"\n== {f.replace(D, '')} | {r} | {how}\n   {json.dumps({k: v for k, v in d.items() if not isinstance(v, dict)}, default=str)}"); [print(f"   {k}: {json.dumps(d[k], default=str)}") for k in ("plain", "smoothed") if k in d]; sys.stdout.flush()
        json.dump(res, open(J, "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
