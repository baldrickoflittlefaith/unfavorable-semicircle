"""list_error.py : the error on the known characters 0 to T (37 lines; the six lines beside the cut left out), and the list moved by whole lines with volume and constant from the main text"""
from word import *
if __name__ == "__main__":
    ALL = {}
    for nm, Q in (("round 7", P7), ("cut at 0.88", ideal(.88))):
        for c in COPIES:
            x = sound(*c); _, t0, g, h, _ = calib(x, c, Q); gm, hm, _, _ = main_volume(*c)
            for cal, G, Hh in (("A", g, h), ("B", gm, hm)):
                e = []
                for b in range(0, 111, 5):
                    k = np.arange(b, b + 5); sel = np.ones(NL - 6, bool); sel[max(b - 5, 0):b + 4] = False; q = calib(x, c, Q, sel); g_, h_ = (q[2], q[3]) if cal == "A" else (G, Hh)
                    w, _ = solve_free(x, q[1], g_, h_, Q, v, [[I(i)] for i in k], max(b - 6, 0), b + 11); e += [(i, w[j] - LIST[i]) for j, i in enumerate(k)]
                d = np.array([t for i, t in e if i % 3 == 0 and i < 111]); ALL[nm, c, cal] = d; hi = d[-10:]
                print("%-11s CLEAN %d %-4s %s 0 to T: E %.2f, worst %.2f, rounded right %.2f, mean %+.2f | K to T mean %+.2f, S %.2f T %.2f" % (nm, *c, cal, np.sqrt((d ** 2).mean()), abs(d).max(), (abs(d) < .5).mean(), d.mean(), hi.mean(), 83 + d[35], 84 + d[36]))
            if nm == "round 7" and c[0] == 0:
                r = []
                for l in range(-3, 4):
                    m = model(np.r_[np.full(LAG, 128.), LIST, np.full(LAG, 128.)], Q)[9:105]; e = np.maximum(gm * m + hm, 0) - np.maximum(wave(x, t0 + 3 * D * l, 9, 105), 0); r.append((float(np.sqrt((e ** 2).mean())), l))
                print("     volume and constant from the main text, list moved by lines: misfit", " ".join("%+d %.2f" % (l, e) for e, l in sorted(r)))
    for cal in "AB": a, b = ALL["round 7", (0, "webm"), cal], ALL["round 7", (0, "rar"), cal]; print(cal, "mean of both encodings, 0 to T: E %.2f; correlation of the errors %.2f" % (np.sqrt((((a + b) / 2) ** 2).mean()), np.corrcoef(a, b)[0, 1]))
