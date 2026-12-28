"""tune.py GROUPS STRANDS FRAMES AUDIO : choice of the form, by the left-out error over eight strands together. CHECKS.txt, step 1b"""
from solve import *
if __name__ == "__main__":
    PL = playings(*sys.argv[1:4]); T = [[p for p in PL if p["strand"] == n][0] for n in (3, 8, 10, 19, 25, 28, 64, 66)]
    for k in eval(sys.argv[5]):
        r = []
        for P in T: e = np.concatenate([q[2] for q in left_out(P, sys.argv[4], **k)["E"]]); r.append((np.median(abs(e)), np.sqrt((e ** 2).mean())))
        r = np.array(r); print("%-24s mean of logs: median %.2f RMS %.2f | medians %s RMS %s" % (k, *np.exp(np.log(r).mean(0)), np.round(r[:, 0], 2).tolist(), np.round(r[:, 1], 1).tolist()), flush=True)
