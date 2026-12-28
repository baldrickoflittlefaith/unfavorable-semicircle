"""pulse.py : step A. Pulse at 200 bytes a second from the list in CLEAN 2; the bytes of plays 2 and 3 with nothing given"""
from lib7 import *
x = left(video(2), 284.49426, 321.1); O = [1528, 3827, 6132]; KN = np.setdiff1d(np.arange(767), ODD)
def piece(o, s, a=0, n=767): return grid(x, 1 + s / 200, 200, n, o + a)
def known(o, s, a=30, b=735):
    """longest run of known bytes, values a..b-1 of the list, with context"""
    return B[a - LAG:b + LAG], piece(o, s, a, b - a)
if __name__ == "__main__":
    # odd places are 93..112 and 760..766 of the list: use 140 to 730 only
    a, b = 113 + LAG, 760 - LAG
    r = []
    for s in np.arange(.10, .30, .01): v, y = known(O[0], s, a, b); r.append((fit([v], [y])[1], s))
    print("start and misfit of play 1:", min(r)); s = min(r)[1]; v, y = known(O[0], s, a, b); P, e = fit([v], [y]); print("pulse at whole places:", np.round(P[0], 3)[LAG-6:LAG+7], "constant", P[0][-1])
    for nm, Q in (("fitted", P), ("ideal", ideal())):
        for o in O[1:]:
            n = 767 - 113 - 7; Y = piece(o, s, 113, n); q, sd, m = solve(Q, Y, ctx=(B[113-LAG:113], np.r_[B[760:], np.full(LAG, 60.)][:LAG])); true = B[113:760]; d = (q - true)[LAG:-LAG]; t = true[LAG:-LAG]; ch = (t > 13); print("%-7s play at %d: misfit %.2f | characters: within 0.5 %.3f, RMS %.2f, worst %.2f, mean %.2f | line ends: RMS %.2f | spread for unit noise %.2f" % (nm, o, m, (abs(d[ch]) < .5).mean(), np.sqrt((d[ch]**2).mean()), abs(d[ch]).max(), d[ch].mean(), np.sqrt((d[~ch]**2).mean()), np.median(sd)))
    np.savez(os.environ.get("ROUND7_TMP", ".") + "/p200.npz", P=P, s=s)
