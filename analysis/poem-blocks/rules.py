"""rules.py [N]   Rules of a program, a page or a sound against the 609 steps.   nice python3 -B analysis/poem-blocks/rules.py > analysis/poem-blocks/rules.txt   (needs Pillow; about 5 minutes)"""
import sys
from PIL import ImageFont
from lib import *
F = "/usr/share/fonts/liberation/Liberation"
SCAT = sorted((int(r["place"]), int(r["bytes"]) - 1) for r in R if r["bytes"] != "1"); SP = np.array([a for a, _ in SCAT]); SE = np.concatenate([[0], np.cumsum([b for _, b in SCAT])])
def look(cl, y, K): return np.maximum(np.bincount(cl[y == 1], minlength=K), np.bincount(cl[y == 0], minlength=K)).sum()
def run(cs, N=1000, seed=7, quiet=False, mods=True):
    g = np.random.default_rng(seed); T = cs.text; i = cs.idx[:-1]; j = cs.idx[1:]; y = cs.full(cs.b)
    AA = [cs.A(g) for _ in range(N)]; BB = [cs.B(g) for _ in range(N)]; YA = [cs.full(b) for b in AA]; YB = [cs.full(b) for b in BB]; W = {}
    for u, (a, e) in enumerate(cs.words):
        for q in range(a, e): W[q] = (q - a, e - q, e - a, u)
    ln = np.cumsum([c == "\n" for c in "x" + T])[:-1]; start = [0] + [q + 1 for q, c in enumerate(T) if c == "\n"]
    fonts = {n: ImageFont.truetype(F + n + "-Regular.ttf", 1000) for n in ("Sans", "Serif")}; w = lambda n, q: fonts[n].getlength(T[q]) if T[q] not in "\r\n" else 0
    ids = lambda L: np.array([sorted(set(L)).index(v) for v in L])
    cl = {"a letter after": ids([T[q] for q in j]), "b letter before": ids([T[q] for q in i]), "ab both letters": ids([T[p] + T[q] for p, q in zip(i, j)]),
          "c vowel/consonant pair": ids([(T[p].lower() in "aeiou", T[q].lower() in "aeiou") for p, q in zip(i, j)]), "d upper/lower case": ids([(T[p].isupper(), T[q].isupper()) for p, q in zip(i, j)])}
    for bit in range(7): cl["e bit %d of the letter after" % bit] = np.array([ord(T[q]) >> bit & 1 for q in j])
    for n in fonts: cl["f width of the letter, " + n] = np.array([w(n, q) for q in j])
    for n in fonts:                                                                     # width written since the word began
        acc = {}; [acc.__setitem__(q, (acc[q - 1] if q - 1 in acc and T[q - 1] not in " \r\n" else 0) + w(n, q)) for q in range(len(T))]; cl["f width since the word began, " + n] = np.array([acc[q] for q in j])
    cl["g place in the line"] = np.array([q - start[ln[q]] for q in j]); cl["h place in the word"] = np.array([W[q][0] if q in W else 99 for q in j]); cl["i place from the word's end"] = np.array([W[q][1] if q in W else 99 for q in j])
    cl["j line"] = np.array([ln[q] for q in j]); cl["k length of the word"] = np.array([W[q][2] if q in W else 99 for q in j]); cl["k word (its letters)"] = ids([T[slice(*cs.words[W[q][3]])] + str(W[q][0]) if q in W else T[q] for q in j])
    out = []
    def thr(v, y): o = np.argsort(v, kind="stable"); v = v[o]; c = np.concatenate([[0], np.cumsum(2 * y[o] - 1)]); ok = np.concatenate([[True], v[1:] != v[:-1], [True]]); c = c[ok]; t = c[-1]; return int(max((len(y) + abs(2 * c - t)).max() // 2, 0))
    for name, v in cl.items():
        if name[0] == "f": f = lambda y, v=v: thr(v, y)
        else: K = int(v.max()) + 1; f = lambda y, v=v, K=K: look(v, y, K)
        x = f(y); a = [f(q) for q in YA]; b = [f(q) for q in YB]; out.append((name, "%d" % x, "%.0f" % np.mean(a), max(a), p_of(x, a), "%.0f" % np.mean(b), max(b), p_of(x, b)))
    def family(name, vals, ms):                                                         # vals(b) -> the number whose remainder is taken
        S = np.zeros((1 + 2 * N, len(ms)))
        for k, (b, yy) in enumerate(zip([cs.b] + AA + BB, [y] + YA + YB)):
            v = vals(b); S[k] = [look(v % m, yy, m) for m in ms]
        res = []
        for lo in (1, 1 + N):
            mu, sd = S[lo:lo + N].mean(0), S[lo:lo + N].std(0) + 1e-9; Z = (S - mu) / sd; top = Z.max(1); k = int(Z[0].argmax()); res.append((top[0], ms[k], int(S[0, k]), mu[k], p_of(top[0], top[lo:lo + N])))
        out.append((name, "%d (m = %d)" % (res[0][2], res[0][1]), "%.0f" % res[0][3], "z %.1f" % res[0][0], res[0][4], "%.0f (m = %d: %d)" % (res[1][3], res[1][1], res[1][2]), "z %.1f" % res[1][0], res[1][4]))
    if mods:
        family("m number of the character mod 2..300", lambda b: j, list(range(2, 301))); family("l place in the string mod 2..1000", lambda b: cs.places(b)[1:], list(range(2, 1001)))
        if cs is real: family("n time (byte number) mod 2..1000", lambda b: (lambda p: p + SE[np.searchsorted(SP, p)])(cs.places(b)[1:]), list(range(2, 1001)))
    def line(b): p = cs.places(b); row = (p - p[0]) // 235; return -np.abs(np.arange(len(p)) - np.arange(len(p))).max() if 0 else -np.abs((cs.idx - cs.idx[0]) - row * (cs.idx[-1] - cs.idx[0]) / row[-1]).max()
    x = line(cs.b); a = [line(b) for b in AA]; b_ = [line(b) for b in BB]; out.append(("q column follows a straight line: largest distance", "%.1f" % -x, "%.1f" % -np.mean(a), "%.1f" % -max(a), p_of(x, a), "%.1f" % -np.mean(b_), "%.1f" % -max(b_), p_of(x, b_)))
    def eq(b): r = np.diff(np.concatenate([[-1], np.where(b > 0)[0], [len(b)]])); return np.bincount(r).max()   # chunk lengths in steps
    x = eq(cs.b); a = [eq(b) for b in AA]; b_ = [eq(b) for b in BB]; out.append(("r chunks of the commonest length", x, "%.0f" % np.mean(a), max(a), p_of(x, a), "%.0f" % np.mean(b_), max(b_), p_of(x, b_)))
    if not quiet:
        base = max(y.sum(), len(y) - y.sum()); print("steps", len(y), "| full", y.sum(), "| short", len(y) - y.sum(), "| 'always the same answer' gives", base, "| shuffles", N)
        print("rule | steps right (best setting) | shuffles A: mean, best, p | shuffles B: mean, best, p"); [print(" | ".join(str(round(q, 4)) if isinstance(q, float) else str(q) for q in o)) for o in out]
        L = len(out); print("rules in the list:", L, "| corrected mark p <", "%.5f" % (.05 / L)); print("pass against A:", [o[0] for o in out if o[4] * L < .05]); print("pass against A and B:", [o[0] for o in out if o[4] * L < .05 and o[7] * L < .05])
    return out
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; run(real, N)
    print("\no differences between the three videos: the table holds one place for each mark, filled in all three copies:", sum(1 for r in P), "marks; the page starts 0, 87.31 and 87.35 s into the videos")
    vec = collections.Counter(D); print("p distinct steps:", dict(vec)); best = max(((sum(v for d, v in vec.items() if d % W in (s, )), W, s) for W in range(2, 2001) for s in {d % W for d in vec}), key=lambda t: (t[0], -t[1]))
    print("  page of width W, 2 to 2000: most steps that move the column by one and the same amount:", best, "(steps, W, amount)"); print("  the same if W must be larger than 50:", max(((sum(v for d, v in vec.items() if d % W == s), W, s) for W in range(51, 2001) for s in {d % W for d in vec}), key=lambda t: (t[0], -t[1])))
    S = [r for r in R if r[KEY] == "" and r["certainty"] != "edge" and r["bytes"] == "1"]; sp = np.array([int(r["place"]) for r in S]); ch = [r["reading"] for r in S]; pl = {p: c for p, c in zip(PL, RD)}
    g = np.random.default_rng(3); f = lambda c, s: sum(pl.get(p + s) == q for p, q in zip(sp, c)); xs = [k * 235 + e for k in range(-4, 5) for e in (-2, -1, 0, 1, 2) if (k, e) != (0, 0)]; x = [f(ch, s) for s in xs]; nul = [max(f(g.permutation(ch), s) for s in xs) for _ in range(300)]
    print("s scattered characters equal to the poem's character 0 to 4 blocks and 0 to 2 places away: most", max(x), "at", xs[int(np.argmax(x))], "| shuffled: mean %.1f, most %d, p %.3f" % (np.mean(nul), max(nul), p_of(max(x), nul)))
