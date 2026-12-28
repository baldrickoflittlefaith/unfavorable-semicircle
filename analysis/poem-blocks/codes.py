"""codes.py   Published codes tried on the blocks. No key and no guessed alphabet.   nice python3 -B analysis/poem-blocks/codes.py > analysis/poem-blocks/codes.txt"""
import math
from lib import *
from pieces import parse, choices
AB = "abcdefghijklmnopqrstuvwxyz "
def model():
    t = re.sub(r"[^a-z]+", " ", open(A + "/widths-and-delock/public/1342-0.txt", encoding="utf-8").read().lower()); m = np.zeros((27, 27))
    for w in (t, t.replace(" ", "")): v = np.array([AB.index(c) for c in w]); np.add.at(m, (v[:-1], v[1:]), 1)         # with and without word spaces
    q = m + .5; o = np.full((28, 28), OTHER); o[:27, :27] = np.log(q / q.sum(1, keepdims=True) * 27); o[26, 26] = OTHER; return np.maximum(o, OTHER)
OTHER = -1.5
M = model(); C27 = np.full(256, 27); 
for k, c in enumerate(AB): C27[ord(c)] = k; C27[ord(c.upper())] = k
def score(v):
    """best stretch: largest sum of log(chance of the letter pair in English / 1 in 27); every other character costs 1.5"""
    if len(v) < 2: return 0.0, (0, 0)
    c = np.concatenate([[0], np.cumsum(M[v[:-1], v[1:]])]); lo = np.minimum.accumulate(c); d = c - lo; e = int(d.argmax()); return float(d[e]), (int(np.argmin(c[:e + 1])), e + 1)
ITA = "#E\nA SIU\rDRJNFCKTZLWHYPQOBG#MXV#"                                              # ITA2, letters; first bit sent = lowest
FIG = "#3\n- '87\r$4#,!:(5+)2#6019?&#./;#"                                              # what stands there after a figure shift
def baudot(n):
    o = []; f = False
    for x in n:
        if x == 27: f = True
        elif x == 31: f = False
        else: o.append((FIG if f else ITA)[x])
    return o
MO = dict(zip([".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."], AB))
def strings(cs, b):
    f = cs.full(b); s = parse(cs, b)[2]; ch = choices(cs.text, s)[2]; C = [c for c in cs.cuts(b)]; many = [(c, n) for c, n in C if n > 1]; r1, r2 = [], []
    for r, x in zip(cs.r, b):
        if r == 1: r1.append(int(x > 0)); r2.append(int(x > 0))
        else: r1 += [int(x > 0), int(x > 1)]; r2 += [int(x > 1), int(x > 0)]
    bits = {"steps full/short": f, "steps with/without a block": (b > 0).astype(int), "slots, lone block before the space": r1, "slots, lone block after the space": r2, "slots of the piece rule": s, "words joined/not": [int(c < n - 1) for c, n in many], "words whole/not": [int(c == 0) for c, n in many], "run/single": ch}
    on = np.where(ch)[0]; nums = {"cut": [c for c, n in C], "single letters": [c + 1 for c, n in C], "length of the last chunk": [n - c for c, n in C], "the same, words with a run": [n - c for c, n in many if c < n - 1], "singles between runs": np.diff(np.concatenate([[-1], on])) - 1}
    pick = {"first letters of last chunks": [], "last letters of last chunks": [], "letters of last chunks": [], "letters not in last chunks": [], "last single letters": []}
    for (a, e), (c, n) in zip(cs.words, C):
        w = cs.text[a:e]; j = c < n - 1
        if j: pick["first letters of last chunks"].append(w[c]); pick["last letters of last chunks"].append(w[-1]); pick["letters of last chunks"] += w[c:]
        if j and c: pick["last single letters"].append(w[c - 1])
        pick["letters not in last chunks"] += w[:c] if j else w
    mor = [[int(b[k] > 0) for k in w] for w in cs.inner if w]
    return bits, nums, pick, mor
def tries(cs, b):
    bits, nums, pick, mor = strings(cs, b); out = []
    for nm, v in bits.items():
        for d in (0, 1):
            w = np.array(v)[::-1 if d else 1]
            for pol in (0, 1):
                x = w ^ pol
                for L in (5, 7, 8):
                    for st in range(L):
                        m = (len(x) - st) // L
                        if m < 4: continue
                        g = x[st:st + m * L].reshape(m, L)
                        for o in (0, 1):
                            n = g @ (1 << (np.arange(L) if o else np.arange(L)[::-1])); t = baudot(n) if L == 5 else [chr(q) for q in n]
                            out.append((score(C27[[ord(c) for c in t]]) if t else (0, (0, 0)), (nm, "%s, start %d, %s, %s, %s bit first" % ({5: "Baudot", 7: "ASCII 7", 8: "ASCII 8"}[L], st, "backwards" if d else "forwards", "turned over" if pol else "as is", "lowest" if o else "highest"), "".join(t))))
    for nm, v in nums.items():
        for d in (0, 1):
            for z in (0, 1): t = [AB[q - z] if 0 <= q - z < 26 else "#" for q in np.array(v)[::-1 if d else 1]]; out.append((score(C27[[ord(c) for c in t]]), (nm, "A = %d, %s" % (z, "backwards" if d else "forwards"), "".join(t))))
    for d in (0, 1):
        for pol in (0, 1):
            for e in (0, 1): t = [MO.get("".join(".-"[q ^ pol] for q in (w[::-1] if e else w)), "#") for w in mor][::-1 if d else 1]; out.append((score(C27[[ord(c) for c in t]]), ("words as Morse", "%s, each %s, block = %s" % ("backwards" if d else "forwards", "backwards" if e else "forwards", ".-"[1 ^ pol]), "".join(t))))
    for nm, v in pick.items():
        for d in (0, 1): t = "".join(c for c in v if c.isalpha())[::-1 if d else 1]; out.append((score(C27[[ord(c) for c in t]]) if t else (0, (0, 0)), ("LETTERS PICKED: " + nm, "backwards" if d else "forwards", t)))
    return out
def best(cs, b):
    """best score by source; the picked letters are poem letters and are kept apart"""
    r = {}
    for sc, info in tries(cs, b):
        k = info[0]
        if k not in r or sc[0] > r[k][0][0]: r[k] = (sc, info)
    return r
def judge(cs, N, seed=9, show=True):
    g = np.random.default_rng(seed); x = best(cs, cs.b); res = {}
    for nm, sh in (("A", cs.A), ("B", cs.B)):
        nul = [best(cs, sh(g)) for _ in range(N)]; S = {k: [n[k][0][0] for n in nul if k in n] for k in x}; code = [k for k in x if "PICKED" not in k]
        res[nm] = {k: (np.mean(S[k]), max(S[k]), p_of(x[k][0][0], S[k])) for k in x}; mu = {k: (np.mean(S[k]), np.std(S[k]) + 1e-9) for k in code}
        z = lambda v: max((v[k][0][0] - mu[k][0]) / mu[k][1] for k in code); zs = [z(n) for n in nul]; res[nm]["all codes"] = (z(x), max(zs), p_of(z(x), zs))
    if show:
        print("source | best score | shuffles A: mean, most, p | shuffles B: mean, most, p | setting | best stretch")
        for k, (sc, info) in x.items(): print(" | ".join([k, "%.1f" % sc[0], "%.1f, %.1f, %.3f" % res["A"][k], "%.1f, %.1f, %.3f" % res["B"][k], info[1], repr(info[2][sc[1][0]:sc[1][1]])]))
        print("all codes together, best standard score, most in shuffles, p: A %.1f, %.1f, %.3f | B %.1f, %.1f, %.3f" % (res["A"]["all codes"] + res["B"]["all codes"]))
    return x, res
if __name__ == "__main__":
    print("settings tried:", len(tries(real, real.b))); x, res = judge(real, 1000); bits = strings(real, real.b)[0]
    print("\nshare of ones in each string (ASCII letters 7 bit: about 0.55 to 0.6; Baudot English about 0.45):", {k: round(float(np.mean(v)), 3) for k, v in bits.items()})
    al = [i for i in tries(real, real.b)]; print("known extra words in any reading (bureau, belat, atacost, cost):", [(i[1][0], i[1][1]) for i in al if re.search("bureau|belat|atacost|ofcost", i[1][2].lower())])
