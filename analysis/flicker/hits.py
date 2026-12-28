"""Looks at each place above a mark that only the order test found, and at the best places by picture: strict order, and the frames side by side.
python3 hits.py LIST HITS.tsv MARKS.tsv OUTFOLDER"""
import subprocess, sys
from itertools import combinations
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from flicker import ORDER, cells, variants

rows = {(l.split("\t")[1] if l.split("\t")[0] in ("one-offs", "series") else l.split("\t")[0] + "-" + l.split("\t")[1]): l.rstrip("\n").split("\t") for l in open(sys.argv[1])}


def grab(video, first, count):
    r = rows[video]; w = int(r[3].split(",")[1])
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", r[4], "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", f"select=between(n\\,{first}\\,{first + count - 1})",
                        "-frames:v", str(count), "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(b, "u1").reshape(-1, w * w + 2 * (w // 2) ** 2), w


def strict(f, letters):
    d = lambda a, b: np.mean([((f[i] - f[j]) ** 2).sum() for i in range(len(f)) for j in range(len(f)) if i != j and letters[i] == a and letters[j] == b] or [0])
    inside = [((f[i] - f[j]) ** 2).sum() for i, j in combinations(range(len(f)), 2) if letters[i] == letters[j]]
    return 1 - np.mean(inside) / max(1, min(d(a, b) for a, b in combinations(sorted(set(letters)), 2)))


def place(variant, video, first):
    """the frames of a hit, one for each frame of the flicker, and their letters"""
    held, name = (int(variant.split(",")[0][5:]), variant.split(", ")[1]) if variant.startswith("held") else (1, variant)
    best = (-9e9,)
    for g, n, idx in variants():
        if g != name: continue
        raw, w = grab_kept(video, first, held * 24); f = cells(raw, w)[::held][:len(idx)]
        if len(f) == len(idx): v = strict(f, [ORDER[i] for i in idx]); best = max(best, (v, n, [ORDER[i] for i in idx], raw[::held][:len(idx)], w), key=lambda x: x[0])
    return best


KEPT = {}
def grab_kept(*a):
    if a not in KEPT: KEPT.clear(); KEPT[a] = grab(*a)
    return KEPT[a]


def gray(raw, w): return raw[:, :w * w].reshape(-1, w, w)


out = sys.argv[4]; lines = ["video\tframe\tsecond\tvariant\torder\tstrict order\tpicture"]
hits = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])][1:]; seen = set()
own = [["order", "whole", "", "recover", "120", "", "", ""], ["order", "whole", "", "crimp", "0", "", "", ""]]
for h in own + [h for h in hits if h[0] == "order" and h[3] not in ("crimp", "recover")]:
    if h[3].split("-")[0] in ("April", "CAB", "EL", "FMI", "LEE", "MUL", "NIL", "POINT", "RIA"): lines.append("\t".join([h[3], h[4], "", h[1], h[2], "clip, see clips", h[5]])); continue
    v = place(h[1], h[3], int(h[4])); rate = eval(rows[h[3]][3].split(",")[-1])
    lines.append("\t".join([h[3], h[4], f"{int(h[4]) / rate:.2f}", h[1], h[2], f"{v[0]:.3f}", h[5]])); print(lines[-1], flush=True)
open(out + "/strict.tsv", "w").write("\n".join(lines) + "\n")

# the picture: CRIMP, RECOVER, then the best other place by order (whole) and by picture (whole)
marks = [l.rstrip("\n").split("\t") for l in open(sys.argv[3])][1:]
show = [("CRIMP, frames 0 to 18", "crimp", 0), ("RECOVER, frames 120 to 138", "recover", 120)]
for t, word in (("order", "nearest in order"), ("picture", "nearest in picture")):
    v = next(m for m in marks if m[0] == t and m[1] == "whole")[6].split(); show.append((f"{v[1].upper().replace('-', ' ')}, from frame {v[2]}: {word} ({float(v[0]):.2f})", v[1], int(v[2])))
fig, ax = plt.subplots(4, 19, figsize=(19, 5.6), facecolor="#0c0c0c")
for r, (title, video, first) in enumerate(show):
    raw, w = grab(video, first, 19); g = gray(raw, w)
    for i in range(19):
        a = ax[r, i]; a.imshow(g[i], cmap="gray", vmin=16, vmax=235, interpolation="nearest"); a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values(): s.set_color("#666")
        if r == 0: a.set_title(ORDER[i], color="#eee", fontsize=15)
    ax[r, 0].text(0, 1.06 if r else 1.32, title, transform=ax[r, 0].transAxes, color="#eee", fontsize=14, va="bottom")
fig.subplots_adjust(left=.01, right=.99, top=.87, bottom=.02, wspace=.06, hspace=.32); fig.savefig(out + "/nearest.png", dpi=80, facecolor="#0c0c0c")
