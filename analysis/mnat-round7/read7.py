"""read7.py : the short texts of CLEAN 2 (4:45) and CLEAN 0 (5:58), line ends given"""
from plant7 import *
from bed7 import LE
def group(x, pat, firsts, starts):
    q, m, s, one = read(x, pat, firsts, starts); return q, m, s
ch = lambda q, pat: "".join(chr(int(round(t))) if 32 <= round(t) < 127 else "~" if i not in ends(pat) else "\\n" if ends(pat)[i] == 10 else "" for i, t in enumerate(q))
if __name__ == "__main__":
    st = np.arange(.12, .25, .01); x = left(video(2), 284.49426, 321.1); G = []
    for g in range(3):
        G.append([o + 59 * k for o in (g * 2299 + (0 if g == 0 else 0),) for k in range(1, 25)])
    # the second and third block begin 2299 and 4604 values after the first: found with the block itself
    y0 = grid(x, 1 + .18 / 200, 200, 7000)[:, 0]; tpl = np.median([y0[59*k:59*k+59] for k in range(1, 24)], 0); c = [(np.corrcoef(y0[o:o+59], tpl)[0, 1], o) for o in range(0, 6900)]; on = [o for r, o in c if r > .97]; print("rounds of the block at", on)
    P3 = [[o for o in on if a <= o < b] for a, b in ((59, 1470), (2200, 3790), (4500, 6100))]
    q, m, s = group(x, PAT2, sum(P3, []), st); print("CLEAN 2, %d rounds, start %.2f, misfit %.2f\n " % (len(sum(P3, [])), s, m), show(q, PAT2), "\n ", ch(q, PAT2))
    R = [group(x, PAT2, p, [s])[0] for p in P3]; [print("  group", i + 1, len(P3[i]), "rounds:", ch(r, PAT2)) for i, r in enumerate(R)]; f = [i for i in range(59) if i not in ends(PAT2)]; print("  largest spread between groups %.2f, RMS from whole numbers %.3f" % (max(np.ptp([r[i] for r in R]) for i in f), np.sqrt(np.mean([(q[i] - round(q[i]))**2 for i in f]))))
    np.save(TMP + "clean2-block.npy", q)
    x = left(video(0), 356.88551, 363.1777); y0 = grid(x, 1 + .2 / 200, 200, 1000)[:, 0]; c = [(np.corrcoef(y0[o:o+143], y0[143:286])[0, 1], o) for o in range(0, 857)]; on = [o for r, o in c if r > .97]; print("CLEAN 0: rounds at", on)
    print("  all heights, first round, sampled:", np.round(y0[:143]).astype(int).tolist()); print("  end:", np.round(y0[700:900]).astype(int).tolist())
    q, m, s = group(x, PAT0, on, np.arange(.1, .3, .01)); print("CLEAN 0, %d rounds, start %.2f, misfit %.2f\n " % (len(on), s, m), show(q, PAT0), "\n ", ch(q, PAT0))
    for p in (on[::2], on[1::2]): r = group(x, PAT0, p, [s])[0]; print("  rounds", p, show(r, PAT0), "\n ", ch(r, PAT0))
    np.save(TMP + "clean0-block.npy", q)
