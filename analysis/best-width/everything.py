"""The best width of every video, chart and series held, beside the width at which the composite maker opens it.
   nice python3 -B analysis/best-width/everything.py PART "NAMES"      (project folder)
NAMES is a pattern for the names to do. Writes everything-PART.tsv, and list-PART.tsv, the same list for agree.mjs.
typed-before.json holds the widths that were typed into the composite maker by hand before this work."""
import json, re, sys
import numpy as np
sys.path.insert(0, "analysis/best-width")
from cases import *
MOST = 2_100_000   # longer joined lists take too much memory (MOTH, LOCUS)
PART, ONLY = sys.argv[1], re.compile(sys.argv[2])
typed = json.load(open("analysis/best-width/typed-before.json"))
manifest = json.load(open("viewer/web/manifest.json"))
family = lambda key: re.sub(r"^brine/.*", "brine", re.sub(r"^(series/[a-z]+)-\d+b?$", r"\1", key))
get = lambda table, key: typed[table].get(key, typed[table].get(family(key)))


def default(key, frames, widths, left=None):
    """The width at which the composite maker opens this, and where it comes from (function hint of the page)."""
    known, used = get("KNOWN", key), get("USED", key)
    guess = [g for g in widths if g * 40 > frames / g]
    width, kind = (known[0], "established") if known else (used, "used") if used else (guess[0], "guessed") if guess else (round(frames ** .5), "square")
    if left:
        size = get("ONCE", key)
        width, kind = (size, "established") if size else (round(width * left / frames, 2), "in proportion")
    return width, kind


items = []
for v in manifest["videos"]:
    if "pixels" in v:
        items.append((f"{v['coll']}/{v['slug']}", [f"{C}{v['coll']}/{v['slug']}.rgb"], v["pixels"]["widths"]))
for name in ("brine", "brother", "belt"):
    items.append((name, files(name + "/*.rgb"), next(s["pixels"]["widths"] for s in manifest["series"] if s["coll"] == name)))
for name in ("fend", "fond", "numbered", "brother", "slim", "clean", "breadth", "dual", "broad"):
    items.append((f"series/{name}", files(f"series/{name}-*.rgb"), []))
items += [("one-offs/form", files("one-offs/form-*.rgb"), []), ("one-offs/azo", files("one-offs/azo-*.rgb"), [])]
for s in manifest["clips"]:
    items.append((s["key"], [C + s["key"] + ".rgb"], s["pixels"]["widths"]))
listing = open(f"analysis/best-width/list-{PART}.tsv", "w")
sys.stdout = open(f"analysis/best-width/everything-{PART}.tsv", "w")
items = [item for item in items if ONLY.search(item[0])]
print("name\tvideos\tframes\tnew in 30\twidth\tword\tscore\tscrambled\tfirst half\tsecond half\tslip\tother widths\topens at\tkind\ttilt of that width")
for key, paths, widths in items:
    paths = [p for p in paths if glob.glob(p)]
    videos = [B.read_colours(p) for p in paths]
    if not videos or sum(map(len, videos)) > MOST:
        continue
    print(key, 0, *paths, sep="\t", file=listing, flush=True)
    frames = sum(map(len, videos))
    for new in [0] + ([get("RHYTHM", key)] if get("RHYTHM", key) else []):
        use = [B.leave_out_repeats(v, new) for v in videos] if new else videos
        joined = np.concatenate(use)
        best, found, _ = B.best_widths(joined)
        opens, kind = default(key, frames, widths, len(joined) if new else None)
        if not best:
            print(key, len(videos), len(joined), new or "all", "-", "none", *[""] * 7, opens, kind, "", sep="\t", flush=True)
            continue
        slip = None
        if len(use) > 1:
            best, slip = B.across_the_joins(use, best)
        sure = B.judge(joined, best)
        others = [f"{w:.3f} ({p:.0f})" for w, p in found if p >= max(B.LIMIT, best[1] / 4) and abs(w - best[0]) > .7][:4]
        print(key, len(videos), len(joined), new or "all", f"{best[0]:.4f}", sure["word"], f"{best[1]:.2f}", f"{max(sure['controls']):.2f}", *["" if not h else f"{h[0]:.3f}" for h in sure["halves"]],
              "" if not slip else f"row {slip[0]:.3f}, {slip[1]:+.2f} late, {slip[2]:.1f}", "; ".join(others), opens, kind, f"{(opens - best[0]) * len(joined) / best[0]:+.1f}", sep="\t", flush=True)
