"""steady.py : phase of the cut along GOLDEN's sound, and the steady advance. Run: PYTHON -B steady.py"""
from unstretch import *
def miss(x, c, adv, w=.12):
    """Median over pieces of the overlap's difference, in shares of the wave's spread, just behind the cut at phase c."""
    n = int(len(x)/P)-3; G = np.arange(0, int(P*w), 8); s = ((np.arange(1, n)+c)*P).astype(int); s = s[s > 1300]; L = int(round(P-adv)); a = x[s[:, None]+G]; b = x[s[:, None]+G-L]; sd = x[s[:, None]+np.arange(-1000, 1000, 40)].std(1); k = sd > 6
    return np.median(np.abs(a-b).mean(1)[k]/sd[k]), k.sum()
if __name__ == "__main__":
    # Just behind the cut the repeat is good; just before it (the last part of the old piece) it is not. The cut is the steepest fall.
    for t in np.r_[300, 1000:19900:1000, 19700]:
        # block phase counted from the start of the file
        x = read("GOLDEN", t, 120)*128+128; g = np.arange(0, 1, .02); off = (t*F) % 1; m = np.array([miss(x, (c-off) % 1, 506.3, .06)[0] for c in g]); d = np.roll(m, 2)-np.roll(m, -2); i = d.argmax(); print("%6d s: cut at phase %.2f of the file's blocks; before %.2f, behind %.2f; pieces %d" % (t, g[i], np.roll(m, 2)[i], np.roll(m, -2)[i], miss(x, .3, 506.3)[1]), flush=True)
    x = read("GOLDEN", 6000, 600)*128+128; off = (6000*F) % 1
    for a in np.arange(494, 519, 1.): print("advance %.0f: %.3f" % (a, min(miss(x, (c-off) % 1, a)[0] for c in np.arange(0, 1, .05))))
