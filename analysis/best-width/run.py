"""Runs the new and the old formula on the cases of cases.py.   nice python3 -B analysis/best-width/run.py design|aside|fresh|films-design|films-aside|films-fresh|none > .../X.txt   (project folder)
A line: name | true row | new: row, word, score, scrambled, tilt in columns over the height, RIGHT / STRAIGHT | old: the same"""
import sys
import numpy as np
sys.path.insert(0, "analysis/best-width")
from cases import *


def line(name, videos, truth):
    joined = np.concatenate(videos)
    best, found, _ = B.best_widths(joined)
    slip = None
    if best and len(videos) > 1:
        best, slip = B.across_the_joins(videos, best)
    sure = B.judge(joined, best) if best else dict(word="none", controls=[0])
    old, old_whole = old_formula(joined)
    out = []
    for width in (best[0] if best else 0, old, old_whole):
        tilt = (width - truth) * len(joined) / truth if width else np.inf
        right = abs(width - truth) <= min(1, truth / 100)
        out.append((width, tilt, right, right and abs(tilt) <= 1))
    (n, nt, nr, ns), (o, ot, orr, os_), (h, ht, hr, hs) = out
    said = sure["word"] != "none"
    print(f"{name} | {truth:.3f} | {n:.3f} {sure['word']} {best[1] if best else 0:.1f} (scrambled {max(sure['controls']):.1f}) tilt {nt:+.1f} {'RIGHT' if nr and said else 'no'} {'STRAIGHT' if ns and said else 'no'}"
          f" | old {o:.2f} tilt {ot:+.1f} {'RIGHT' if orr else 'no'} {'STRAIGHT' if os_ else 'no'}, whole {h} tilt {ht:+.1f} {'STRAIGHT' if hs else 'no'}" + (f" | inside {slip[0]:.3f}, late {slip[1]:+.2f}, {slip[2]:.1f}" if slip else ""), flush=True)
    return nr and said, ns and said, orr, os_, said, hs


def films(pictures, seeds):
    for picture in pictures:
        for seed in seeds:
            r = np.random.default_rng(1000 * seed + len(picture))
            width, rows = int(r.integers(60, 700)), int(r.integers(40, 400))
            speed = [30, 25, 23, 38, 55.5, 31, 14.5, 60][int(r.integers(8))]
            noise, videos, late = [0, 5, 15, 40][int(r.integers(4))], [1, 1, 4, 12][int(r.integers(4))], int(r.integers(0, 4))
            late = late if videos > 1 else 0
            v, truth = film(DOC + picture, width, rows, speed, noise, videos, late, seed)
            yield f"{picture[:12]} {width} x {rows}, {speed} a second, noise {noise}, {videos} videos, {late} late", v, truth


def nothing(kind, seed):
    """Lists without rows, made from the cases kept aside."""
    r = np.random.default_rng(seed)
    source = [p for _, p, _, _ in ASIDE if not p.startswith("columns")]
    x = np.concatenate([B.read_colours(p) for p in files(source[seed % len(source)])[:1]])
    n = int(r.integers(1000, 60000))
    x = x[:n] if len(x) > n else x
    if kind == "order":
        return x[r.permutation(len(x))]
    if kind == "pieces":
        cuts = np.sort(r.choice(np.arange(1, len(x)), len(x) // 12, replace=False))
        parts = np.split(x, cuts)
        return np.concatenate([parts[i] for i in r.permutation(len(parts))])
    if kind == "held":   # colours without order, each held for 2 to 30 frames
        return np.repeat(r.integers(0, 256, (n, 3)), int(r.choice([2, 3, 5, 6, 10, 15, 30])), 0)[:n].astype(float)
    slow = np.cumsum(r.normal(0, 1, (n, 3)), 0) * r.choice([.02, .2, 1]) + r.normal(0, r.choice([2, 10, 30]), (n, 3))
    if kind == "noise":
        return np.clip(np.round(128 + slow - slow.mean(0)), 0, 255)


if __name__ == "__main__":
    what = sys.argv[1]
    if what in ("design", "aside", "fresh"):
        got = [line(n, load(p, k), w) for n, p, k, w in dict(design=DESIGN, aside=ASIDE, fresh=FRESH)[what]]
    elif what == "films-design":
        got = [line(*c) for c in films(["Hand_With_Reflecting_Sphere.jpg", "Under1.jpg", "Bering_original_picture.png"], range(1, 9))]
    elif what == "films-aside":
        got = [line(*c) for c in films(["Latex4.jpg", "Crem.jpeg", "Lanyard.jpeg", "june_22_LOCK_version.png"], range(101, 111))]
    elif what == "films-fresh":
        got = [line(*c) for c in films(["Hull.jpeg", "delock_color_map.jpeg", "Brother.jpeg", "hearthstone-heroes-warcraft-2015-04-27.png"], range(201, 211))]
    elif what == "none":
        reported = 0
        for kind in ("order", "pieces", "noise", "held"):
            scores = []
            for seed in range(1000, 1070):
                x = nothing(kind, seed)
                best, found, _ = B.best_widths(x)
                word = B.judge(x, best)["word"] if best else "none"
                scores.append(max([best[1] if best else 0] + [found[0][1] if found else 0]))
                if word != "none":
                    reported += 1
                    print(f"  false width: {kind} {seed}, {len(x)} colours, {best[0]:.3f} {best[1]:.1f} {word}")
            print(f"{kind}: 70 lists, best scores: middle {np.median(scores):.1f}, 95% below {np.quantile(scores, .95):.1f}, highest {max(scores):.1f}", flush=True)
        print(f"A width was reported in {reported} of 280 lists")
        sys.exit()
    n = len(got)
    print(f"{n} cases. New: right {sum(g[0] for g in got)}, straight {sum(g[1] for g in got)}, no width reported {sum(not g[4] for g in got)}. Old: right {sum(g[2] for g in got)}, straight {sum(g[3] for g in got)}, at the best whole number {sum(g[5] for g in got)}")
