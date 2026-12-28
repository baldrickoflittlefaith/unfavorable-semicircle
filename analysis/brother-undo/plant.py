"""Planted cases.   python -B analysis/brother-undo/plant.py SCRATCH FIRST-SEED NUMBER   (seeds 1 to 20: the gate; 101 and above: calibration)"""
import sys, time; sys.path[:0] = ["analysis/brother-undo", "analysis/brother-corner"]
from undo import *
import pictures as pc
pc.LEVELS = (61, 66, 67, 121, 126, 216, 217, 221); KINDS = ("blur", "sharpening", "resizing", "noise", "added layer")


def made(seed):
    "old state, new state, kind, strength"
    old = pc.lines(seed)[..., 0]; r = np.random.default_rng(seed + 9000); kind = KINDS[(seed - 1) % 5]
    if kind == "blur": w = round(r.uniform(.45, .8), 2); return old, blur(old, w), kind, (w,)
    if kind == "sharpening": w, a = round(r.uniform(.6, 2), 2), round(r.uniform(.5, 1.5), 2); return old, sharpen(old, w, a), kind, (w, a)
    if kind == "resizing": m = int(r.integers(370, 460)); how = [Image.BILINEAR, Image.BICUBIC][int(r.integers(2))]; return old, resize(old, m, how), kind, (m, "bilinear" if how == Image.BILINEAR else "bicubic")
    if kind == "noise": s = round(r.uniform(8, 18), 1); return old, np.clip(old + r.normal(0, s, old.shape), 0, 255), kind, (s,)
    new = old
    for k in (500, 700): top = pc.lines(seed + k)[..., 0]; new = np.where(top > 0, top, new)
    return old, new, kind, ("two drawings laid over, same levels",)


if __name__ == "__main__":
    D, first, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); named = good = bad = 0
    for seed in range(first, first + n):
        t = time.time(); old, new, kind, how = made(seed); o, w, off = video(old, new, D); name, left, best, near = forward(w, o); a = lit_right(both(w, o)); b = lit_right(both(w, o, 0))
        eq = float((state(o) == state(w))[PAIRS & (o > 30)].mean()); named += name == kind; good += kind != "added layer" and a >= .85; bad += kind == "added layer" and a < .75
        print(f"{seed:3d} {kind} {how} -> {name} | lit right {a:.3f}, own brightness {b:.3f}, unchanged {eq:.3f} | left over", {k: round(v, 3) for k, v in left.items()}, f"near {near:.2f}", best.get(name, ""), f"| lit {np.mean(o[PAIRS] > 30):.3f}, video off by over 5: {off:.3f} | {time.time() - t:.0f} s", flush=True)
    print(f"kind named {named} of {n} | lit right 85% or more in {good} pictures without a layer | layers under 75%: {bad}")
