"""layout.py   The poem with its blocks, the moves of a cursor, and the count of steps that a mechanism leaves unexplained. Used by the other programs."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "poem-blocks"))
from common import TEXT, IDX, REM, BL, P, PL, RD, vis
T, M = TEXT, len(TEXT)
SEEN = [min(b, r) for b, r in zip(BL, REM)]                      # blocks in each step, extra blocks counted as one
STEP = [k for k, r in enumerate(REM) for _ in range(r)]          # the step that each slot belongs to
LAST = [i + 1 == M - 1 or STEP[i] != STEP[i + 1] for i in range(M - 1)]

def kind(c, punct): return "space" if c == " " else "end" if c in "\r\n" else "punct" if punct and not c.isalnum() else "word"
def arrow(a): return min(M, a + (2 if T[a] == "\r" else 1))
def right(a, punct, over_line_end=False):                        # to the start of the next word
    if T[a] == "\r" and not over_line_end: return a + 2
    k, i = kind(T[a], punct), a
    while i < M and kind(T[i], punct) == k and k in ("word", "punct"): i += 1
    while i < M and (T[i] == " " or over_line_end and T[i] in "\r\n"): i += 1
    return i
def word_end(a, punct=True):                                     # to the end of the word
    if T[a] == "\r": return a + 2
    i = a
    while i < M and T[i] == " ": i += 1
    if i == M or T[i] == "\r": return i
    k = kind(T[i], punct)
    while i < M and kind(T[i], punct) == k: i += 1
    return i
def left(e, punct):                                              # to the first character of the word before the cursor
    if T[e - 1] == "\n": return e - 2
    i = e
    while i > 0 and T[i - 1] == " ": i -= 1
    if i == 0 or T[i - 1] == "\n": return i
    k = kind(T[i - 1], punct)
    while i > 0 and kind(T[i - 1], punct) == k: i -= 1
    return i
def line_end(a): i = T.find("\r", a); return a + 2 if i == a else M if i < 0 else i
def by(k):
    def f(a):
        for _ in range(k):
            if a < M: a = arrow(a)
        return a
    return f
RIGHT = {"E": lambda a: right(a, False), "P": lambda a: right(a, True), "N": word_end, "VW": lambda a: right(a, False, True), "Vw": lambda a: right(a, True, True), "L": line_end}
RIGHT["S"] = lambda a: a + 1 if T[a] == " " and T[a + 1] in " \r" else right(a + 1, False) if T[a] == " " else right(a, False)   # added later
RIGHT.update({"K%d" % k: by(k) for k in range(2, 13)})
LEFT = {"EL": lambda e: left(e, False), "PL": lambda e: left(e, True)}
def pieces(name, single=True):
    """for each start: possible (end, is it a jump, was a jump possible at this place)"""
    out = [[] for _ in range(M)]
    if name in LEFT:
        for e in range(1, M + 1):
            if T[e - 1] == "\r": continue
            s = e - 2 if T[e - 1] == "\n" else e - 1; j = LEFT[name](e); out[s].append((e, 0, int(j < s)))
            if j < s: out[j].append((e, 1, 1))
        return out
    for a in range(M):
        s = arrow(a); j = RIGHT[name](a) if name in RIGHT else s
        if single or j == s: out[a].append((s, 0, int(j > s)))
        if j > s: out[a].append((j, 1, 1))
    return out
def fit(table, seen=SEEN):
    """least steps against the mechanism (V), least jumps for it (R), places with a choice (F), and the pieces used"""
    best = {(0, 0): (0, 0, 0, None)}; at = [[] for _ in range(M + 1)]; at[0] = [0]
    for a in range(M):
        for acc in (0, 1):
            v = best.get((a, acc))
            if v is None: continue
            for e, jump, free in table[a]:
                c, n = v[0], acc
                for i in range(a, min(e, M - 1)):
                    n += i == e - 1
                    if LAST[i]: c += n != seen[STEP[i]]; n = 0
                new = (c, v[1] + jump, v[2] + free, (v, (a, e, jump, free))); old = best.get((e, n))
                if old is None or new[:2] < old[:2]: best[(e, n)] = new
    end = min((best[k] for k in ((M, 0), (M, 1)) if k in best), key=lambda v: v[:2]); V, R, F, hist = end; path = []
    while hist: path.append(hist[1]); hist = hist[0][3]
    return V, R, F, path[::-1]
def broken(path, seen=SEEN):
    s = [0] * (M - 1)
    for a, e, *_ in path:
        if e < M: s[e - 1] = 1
    return s, [k for k in range(len(seen)) if sum(s[IDX[k]:IDX[k + 1]]) != seen[k]]
def bits(V, R, F, settings=1): c = lambda n, k: (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2); return c(F, R) + c(len(SEEN), V) + math.log2(settings)
def observe(s): return [min(sum(s[IDX[k]:IDX[k + 1]]), REM[k]) for k in range(len(REM))]
def real_slots():
    """blocks per slot, unreadable sides set as the edit control would have them"""
    s, bad = broken(fit(pieces("E"))[3])
    for k in bad:
        for i in range(IDX[k], IDX[k + 1]): s[i] = SEEN[k] if REM[k] == 1 else int(SEEN[k] == 2)
    return s
