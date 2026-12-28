"""planted_text.py   The poem with a known text in its blocks: can codes.py read it?   nice python3 -B analysis/poem-blocks/planted_text.py > analysis/poem-blocks/planted_text.txt"""
import math, random
from lib import *
import codes as bc
from pieces import parse
g = np.random.default_rng(77); MSG = "a smart reader with no context can follow every page and how we got there and what was found at the end of the long walk by the river"
def case(slot):
    """slot blocks -> the steps that would be read: one character in 105 is replaced, a space among them too, which then shows as a mark"""
    hit = g.random(len(TEXT)) < 1 / 105; idx = [i for i, c in enumerate(TEXT) if c != " " or hit[i]]
    return Case(idx, [int(sum(slot[a:b])) for a, b in zip(idx, idx[1:])])
M_ = len(TEXT) - 1; realslot = np.array(parse(real, real.b)[2])
def natural():                                                                            # blocks by the piece rule with a chance of 0.117, no message
    return pieces_by(lambda k, i: g.random() < 0.117)
def pieces_by(choose):
    s = np.ones(M_, int); i = k = 0
    while i < len(TEXT):
        if TEXT[i] == "\r": s[i] = 0; i += 2; continue
        if TEXT[i + 1:i + 2] in ("", "\r"): i += 1; continue
        r = choose(k, i); k += 1; j = i + 1
        if r:
            while j < len(TEXT) and TEXT[j] != "\r" and (j == i + 1 or TEXT[j - 1] != " "): j += 1
            s[i:j - 1] = 0
        i = j
    return s, k
low = lambda n: [c for c in MSG.upper().replace(" ", "")][:n]; ita = {c: k for k, c in enumerate(bc.ITA) if c.isalpha()}
def bitsof(L, n): return [int(q) for c in low(n) for q in (format(ord(c), "07b") if L == 7 else format(ita[c], "05b"))]
def show(nm, n, slot):
    cs = case(slot); x, res = bc.judge(cs, 100, show=False); k = max((q for q in x if "PICKED" not in q), key=lambda q: (x[q][0][0] - res["B"][q][0])); sc, info = x[k]; print("  %s, %d letters | all codes p: A %.3f, B %.3f | %s, %s | %r" % (nm, n, res["A"]["all codes"][2], res["B"]["all codes"][2], k, info[1], info[2][sc[1][0]:sc[1][1]]), flush=True)
if __name__ == "__main__":
    print("TEXTS IN THE BLOCKS (from the start of the poem; after the text the blocks go on by chance). All codes against 100 shuffles; least possible p 0.010")
    for L, nm in ((7, "ASCII 7 bit in the slots"), (5, "Baudot in the slots")):
        for n in (100, 60, 40, 25, 15, 10, 6):
            b = bitsof(L, n)[:M_]; s = natural()[0]; s[:len(b)] = b; show(nm, min(len(b) // L, n), s)
    for n in (90, 40, 25, 15, 10):
        b = bitsof(5, n); s, k = pieces_by(lambda k, i: b[k] if k < len(b) else g.random() < .117); show("Baudot in the choice run/single, piece rule kept (%d choices)" % k, min(k // 5, n), s)
    for n in (56, 40, 25, 15, 10):
        m = [ord(c) - 64 for c in low(n)]; on = set(np.cumsum(m) - 1); st = {"w": 0, "q": 0}
        def ch(k, i):
            if st["q"] >= len(m): return g.random() < .117
            st["w"] += 1
            if st["w"] > m[st["q"]]: st["w"] = 0; st["q"] += 1; return True
            return False
        s, k = pieces_by(ch); show("A = 1 in the singles between runs, piece rule kept", st["q"] if st["q"] < len(m) else n, s)
