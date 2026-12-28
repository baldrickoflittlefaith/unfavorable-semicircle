"""BRILL 49999 and BRINE laid on the 1000 x 1000 picture that @unfavorablesem posted in 2022. Frame t is taken to show pixel first + floor(t x F / 30 + start).
Which F, and which first pixel, makes the video's colours most like the picture's? BRILL 49999: every F from 30 to 70, in steps
of 0.02, starting at pixel 0. BRINE: every F from 50 to 60, in steps of 0.01, with video k starting at pixel 10,000 x k, then finer, with the first pixel
free by 4 either way. Score: 1 = same, 0 = no link.
Run from the project folder: nice python3 -I analysis/true-sizes-page/against2022.py > analysis/true-sizes-page/against2022.txt"""
import glob, re, numpy as np
from PIL import Image
key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float).mean(1)
L = lambda pat: [np.fromfile(p, np.uint8).reshape(-1, 3).astype(float).mean(1) for p in sorted(glob.glob("viewer/composites/" + pat), key=key)]
def s(x, F, first):
    i = np.floor(np.arange(len(x)) * F / 30 + first).astype(int); ok = (i >= 0) & (i < len(Q)); return np.corrcoef(x[ok], Q[i[ok]])[0, 1]
x = L("one-offs/brill-49999-long.rgb")[0]
g = [(s(x, F, .35), F) for F in np.arange(30, 70.01, .02)]; g.sort(reverse=True); print("BRILL 49999, from pixel 0, whole video: best", ", ".join(f"{F:.2f} ({c:.3f})" for c, F in g[:4]), "middle %.3f" % np.median([c for c, _ in g]), flush=True)
for k, x in enumerate(L("brine/*.rgb")):
    g = sorted(((max(s(x, F, 1e4 * k + o) for o in (0, .5)), F) for F in np.arange(50, 60.001, .01)), reverse=True)
    z = max((s(x, F, 1e4 * k + o), F, o) for F in g[0][1] + np.arange(-8, 9) * .002 for o in np.arange(-4, 4.1, .25)); i = 1e4 * k + z[2] + (len(x) - 1) * z[1] / 30
    print(f"BRINE {k}: best speed {z[1]:.3f}, first pixel {1e4 * k:.0f} {z[2]:+.2f}, score {z[0]:.3f}; at exactly 55.5 {max(s(x, 55.5, 1e4 * k + o) for o in np.arange(-3, 3.1, .25)):.3f}; middle of all speeds {np.median([c for c, _ in g]):.3f}; last frame falls on pixel {i - 1e4 * k:.0f} of 0 to 9,999", flush=True)
