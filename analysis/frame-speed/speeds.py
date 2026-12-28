"""How many different pictures a second does each second-channel video really show?
A video made at a lower speed than it was saved at has frames held for longer, in a fixed rhythm. For each speed F (0.5 to the saved
speed, steps of 0.5) every frame that ought to be a repeat is checked; "broken" is the share of colour changes that fall on one,
divided by the share luck would give (1 = no rhythm). The lowest F with under 0.1 is the speed; if there is none, the saved speed is. Speeds above the saved one drop frames and cannot be seen this way.
Colours count as changed when any channel moves by more than 6 levels. The first 60,000 frames of each video are used.
Run from the project folder: python3 -I analysis/frame-speed/speeds.py > analysis/frame-speed/speeds.tsv"""
import json, os
import numpy as np
C = "viewer/composites/"
SKIP = {"lock", "delock", "nameless", "per", "brill-b", "quot"}
print("video\tframes\tsaved_fps\tstill_pictures\tspeed\tbroken\tpictures_in_all\tnearest_square\thow_far_off")
for v in json.load(open("viewer/web/manifest.json"))["videos"]:
    if v["coll"] not in ("one-offs", "series", "brine") or v["slug"] in SKIP: continue
    p = f"{C}{v['coll']}/{v['slug']}.rgb"
    if not os.path.exists(p): continue
    x = np.fromfile(p, np.uint8).reshape(-1, 3).astype(int); n = len(x)
    fps = round(n / (v["pictureEnd"] + .04)); y = x[:60000]
    d = np.abs(np.diff(y, axis=0)).max(1) > 6; k = np.arange(len(y)); best = (fps, 1)
    if d.sum() > 20:
        for f in np.arange(.5, fps, .5):
            w = min((d & (np.diff(np.floor(k * f / fps + ph).astype(int)) == 0)).sum() for ph in np.arange(0, 1, 1 / 60)) / d.sum() / (1 - f / fps)
            if w < .1: best = (f, w); break
    t = n * best[0] / fps; s = max(1, round(t ** .5))
    print(v["coll"] + "/" + v["slug"], n, fps, "%.3f" % (1 - d.mean()), best[0], "%.4f" % best[1], "%.1f" % t, f"{s} x {s}", "%+.2f%%" % (100 * (t / s / s - 1)), sep="\t", flush=True)
