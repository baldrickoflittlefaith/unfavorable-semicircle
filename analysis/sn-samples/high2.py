"""high2.py : high sounds of BELT 2 against its known note (328.1-328.5 s, 14 semitones up) and the low one (364.7-366.2 s), as waves. Speeds are given above the LOW note."""
from engine import *; import engine; engine.RT2 = 2.5
x = load("BE12"); sr = 32000
for c0 in (0, 1):
    N = [(14., cut(x[:, c0], sr, 328.05, 328.6)), (0., cut(x[:, c0], sr, 364.6, 366.3))]
    for a, b in ((261.0, 261.2), (283.0, 283.2), (284.4, 284.8), (290.5, 290.8), (304.1, 304.4), (305.7, 305.9), (306.4, 306.9), (308.0, 308.4), (316.9, 317.2), (318.8, 319.3), (320.6, 321.0), (355.8, 356.1), (357.2, 357.4), (358.0, 358.5), (359.6, 360.0)):
        best = []
        for c in (0, 1):
            for t in np.arange(a, b, .02):
                T = template(x[:, c], sr, t, .05, 12000)
                for base, B in N:
                    qs = grid(2 ** ((20 - base) / 12), 2 ** ((41 - base) / 12), .7 / 600); r = np.array([np.nan_to_num(score(T, q, 12000, B)[0]).max() for q in qs]); i = int(r.argmax()); st = 12 * np.log2(qs) + base; best.append((float(r[i]), float(st[i]), float(r[abs(st - st[i]) > .2].max()), "LR"[c], round(float(t), 2), "note at 328" if base else "low note"))
        best.sort(reverse=True); print("LR"[c0], "%.1f-%.1f" % (a, b), " | ".join("%.2f at %+.2f (next %.2f) %s %.2f %s" % z for z in best[:4]), flush=True)
