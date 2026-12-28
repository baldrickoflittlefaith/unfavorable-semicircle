"""Parts B and C of CHECKS.txt: every flat picture that has its own pixel grid, one pixel for one frame, against the videos.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/check.py > analysis/composite-check/check.txt      Writes check.json. With names after it, only those."""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
A = "analysis/"; WP = A + "widths-and-delock/pictures/"; G = A + "pictures-study/gallery/"
def raw(*p): return rgb(*p), None
def out(f, *p, g=30):   # repeats taken out, video by video
    V, S = [], []
    for q in p:
        for n in sorted(glob.glob(C + q), key=key):
            if "2b" in n: continue
            x = np.fromfile(n, np.uint8).reshape(-1, 3).astype(np.float32); i = undo(x, f, g); V.append(x[i]); S.append(np.diff(np.r_[i, len(x)]))
    return np.concatenate(V), np.concatenate(S)
def fond(): F = rgb("series/fond-*.rgb"); return F[np.concatenate([k * 42751 + np.round(np.arange(5700) * 7.5 + 3).astype(int) for k in range(8)])], None
def nbrill(): x = rgb("one-offs/n-brill.rgb"); return np.stack([np.median(x[i:i + 125], 0) for i in range(0, len(x) - 62, 125)]), None
one = lambda n: "one-offs/" + n + ".rgb"
JOBS = [  # file, list of colours it may have been made from
 (D + "LOCK_composite.full.png", lambda: raw(one("lock"))), (D + "RELOCK_composite.png", lambda: raw(one("relock"))), (D + "lock-relock-diff-highlight.png", lambda: raw(one("relock"))),
 (D + "BRILL49999_composite.png", lambda: raw(one("brill-49999-long"))), (D + "BRILLN_composite.png", nbrill), (D + "BRINE_composite.full.png", lambda: raw("brine/*.rgb")),
 (D + "Numbered_2016-07-12_composite.full.png", lambda: raw(*[f"series/numbered-{n}.rgb" for n in "260265 673624 160096 629096 544105 537539 953125 254167 347862 113450".split()])), (D + "FEND_object_in_2-d_composite.full.png", lambda: raw("series/fend-*.rgb")), (D + "FEND_composite.full.png", lambda: raw("series/fend-*.rgb")),
 (D + "FOND_composite.full.png", fond), (A + "fond-page/walk/fond.png", fond), (D + "JALVINSACH_composite.png", lambda: raw(one("jalvinsach"))), (D + "BROTHER_composite.full.png", lambda: raw("series/brother-*.rgb")),
 (G + "brother-512x512.png", lambda: out(23, "series/brother-*.rgb")), (D + "HARVEST_composite.png", lambda: raw(one("harvest"))), (D + "SLIM_composite.full.png", lambda: raw("series/slim-*.rgb")),
 *[(D + "Locus_composite_by_hellajt.full.png", (lambda n=n: raw(f"series/locus-{n}.rgb")), f" | LOCUS {n}") for n in range(16)], (D + "RAPID_composite.png", lambda: raw(one("rapid"))), (G + "rapid-500.png", lambda: raw(one("rapid"))), (D + "CLEAN_composite_495.55.full.png", lambda: raw("series/clean-*.rgb")),
 (D + "FOLD_37.png", lambda: raw(one("fold"))), (D + "BREADTH_composite.full.jpg", lambda: raw("series/breadth-*.rgb")), (D + "STEM_Composite_by_hellajt.png", lambda: raw(one("stem"))), (D + "diagonal.composite.horizontal.png", lambda: raw(one("diagonal"))),
 (D + "GOLDEN.png", lambda: raw(one("golden"))), (D + "june_22_GOLDEN_version.png", lambda: raw(one("golden"))), (D + "DUAL_real.full.png", lambda: raw("series/dual-*.rgb")), (D + "Bring_147.png", lambda: raw(one("bring"))),
 (D + "Broad_combined.full.png", lambda: raw("series/broad-*.rgb")), (D + "574016_composite.full.png", lambda: raw(one("574016"))), (D + "Ddr_done.full.png", lambda: raw(one("ddr-done"))), (D + "REVI.full.png", lambda: raw(one("revi"))),
 (A + "twitter-pages/revi-32.png", lambda: out(25, one("revi"))), (D + "PORT_composite_398_width.full.png", lambda: raw(one("port"))), (WP + "port-332.png", lambda: out(25, one("port"))), (D + "RUNcomposite_539s673.full.png", lambda: raw(one("run"))), (WP + "run-449.png", lambda: out(25, one("run"))),
 (D + "Node_composite_width_839.full.png", lambda: raw(one("node"))), (WP + "node-699.png", lambda: out(25, one("node"))), (D + "COEF_unadjusted_composite.full.png", lambda: raw(one("coef"))), (WP + "coef-83.png", lambda: out(25, one("coef"))),
 (A + "disputed-pages/coef-83-enlarged.png", lambda: out(25, one("coef"))), (D + "Neosquare.full.png", lambda: raw(one("neo"))), (D + "AZO_0_composite_RGB_600x327_1x1.full.png", lambda: raw(one("azo-0"))), (D + "DIFF_36.full.png", lambda: raw(one("diff"))), (D + "DIFF_6.full.png", lambda: raw(one("diff"))),
 (D + "Cfo_composite.full.png", lambda: raw(one("cfo"))), (WP + "cfo-365.png", lambda: out(25, one("cfo"))), (D + "GEN_composite_288_width.full.png", lambda: raw(one("gen"))), (D + "GEN_red_channel.png", lambda: raw(one("gen"))), (WP + "gen-240.png", lambda: out(25, one("gen"))),
 (D + "ROOT-alpha.full.png", lambda: raw(one("root"))), (D + "Form0+1+2.png", lambda: raw(one("form-*"))), (WP + "form-1664.png", lambda: raw(one("form-*"))), (D + "Loyal_composite.full.png", lambda: raw(one("loyal"))), (D + "Cullet_composite.full.png", lambda: raw(one("cullet"))),
 (A + "true-sizes-page/cullet-960.png", lambda: out(25, one("cullet"))), (D + "Bering_composite.png", lambda: raw(one("bering"))), ("findings/bering.png", lambda: raw(one("bering"))), (D + "og_series_100.full.png", lambda: raw("clips/original-series.rgb")), (D + "QUOT_composite.full.png", lambda: raw(one("quot"))),
 (A + "stem-size/stem-1000.png", lambda: raw(one("stem"))), (A + "repeat-page/lock-output.png", lambda: raw(one("lock")))]
if __name__ == "__main__":
    import os
    want = sys.argv[1:]; res = json.load(open("analysis/composite-check/check.json")) if want and os.path.exists("analysis/composite-check/check.json") else {}
    for f, make, *tag in JOBS:
        if not os.path.exists(f) or want and not any(w in f for w in want): continue
        P, ok = pic(f); P, ok, z = shrink(P, ok)
        if min(P.shape[:2]) < 2: continue
        V, S = make()
        try: R, at, k = analyse(P, ok, V, f.replace(D, "").replace(A, "") + "".join(tag) + (f" (reduced {z} times)" if z > 1 else ""), S); f += "".join(tag)
        except Exception as e: print("\n== " + f, "FAILED", repr(e)); continue
        if tag and not R["recognised"]: print(f"\n== {f}: not recognised, {R['direction']['score']}"); continue
        say(R); res[f] = R
    json.dump(res, open("analysis/composite-check/check.json", "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
