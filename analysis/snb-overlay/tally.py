"""tally.py : the marks on both searches. Writes matches.tsv, tally.txt is its print."""
import collections, sys
from plain import *
from other_way import examples, TEN
RULE = dict(p=.4, m=.4, off=.6); fam = lambda i: "FILE" if K[int(i)]["file"] else "NON-FILE"
def load(s, w, lo=.4):
    d = pickle.load(open(f"{W}/{s}-{w}.pkl", "rb")); h, f, names = d[0], d[1], d[-1]; i = np.flatnonzero(f[:, 0] >= lo); h, f = h[i], f[i]; q = of(names, h[:, 4], f[:, 2], h[:, 3]) if len(h) else np.zeros((0, 2)); ok = (q[:, 0] < RULE["p"])&(q[:, 1] < RULE["m"])&(f[:, 3] < RULE["off"]*f[:, 0]); return h[ok], f[ok], names, d
DONE = [s for s in "abc" if all(os.path.exists(f"{W}/{s}-{w}.pkl") for w in ("real", "back", "other"))]; print("searches read:", *DONE)
D_ = {(s, w): load(s, w) for s in DONE for w in ("real", "back", "other")}; T = {}; M = []
for s in DONE:
    for F in ("FILE", "NON-FILE"):
        if (s, F) in (("a", "NON-FILE"), ("c", "FILE")): continue
        row = {}
        for w in ("back", "other", "real"):
            h, f, *_ = D_[s, w]; m = np.array([fam(i) == F for i in h[:, 0]], bool) if len(h) else np.zeros(0, bool); v = f[m, 0]; pl = h[m]; key = [(int(a[4]), round(a[5], 1)) for a in pl]; row[w] = (v, key); print(f"search {s.upper()}, {F}, {w:5}: hits / different places over", {c: (int((v >= c).sum()), len({k for k, x in zip(key, v) if x >= c})) for c in (.4, .45, .5, .55, .6, .65, .7, .8)}, "highest %.3f" % (v.max() if len(v) else 0))
        T[s, F] = max(.5, *(max(row[w][0], default=0) for w in ("back", "other"))); print(f"   -> mark {T[s, F]:.3f}")
        h, f, names, _ = D_[s, "real"]; m = np.array([fam(i) == F for i in h[:, 0]], bool)&(f[:, 0] > T[s, F]); M.append((s, F, h[m], f[m], names))
def ladder(c, s): return (12*np.log2(44100/(c*s))+.125) % .25-.125
o = open(f"{H}/matches.tsv", "w"); o.write("search\tkind\tsoundtrack\ttime\tlength\treference\tref_start\tref_file\tspeed\tsemitones\tlikeness\toff_1.5%\tclock\tladder_offset\n"); rows = []; txt = []
for s, F, h, f, names in M:
    if not len(h): continue
    g = h.copy(); g[:, 2] = f[:, 1]; g[:, 5] = f[:, 2]; u = fine(Tracks(names, 2300, 1), Refs(X), g, span=.002, step=.0002, slide=.004)
    for a in range(len(h)):
        k = K[int(h[a, 0])]; sp = u[a, 1]; rows.append((s, F, names[int(h[a, 4])], u[a, 2], h[a, 3], int(h[a, 0]), sp, f[a, 0], f[a, 3], k["clock"], ladder(k["clock"], sp) if k["clock"] else np.nan)); txt.append(f"{s.upper()}\t{F}\t{rows[-1][2]}\t{u[a, 2]:.3f}\t{h[a, 3]}\t{k['k']}{k['c']} {k['a']:.3f}\t{h[a, 1]:.3f}\t{k['file']}\t{sp:.4f}\t{12*np.log2(sp):.3f}\t{f[a, 0]:.3f}\t{f[a, 3]:.3f}\t{k['clock']:.1f}\t{rows[-1][10]:.4f}\n")
cn = collections.Counter()                                                    # matches.tsv: the three best references of every place, 0.05 s
for i in np.argsort([-r[7] for r in rows]):
    k = (rows[i][2], round(rows[i][3]/.05)); cn[k] += 1
    if cn[k] <= 3: o.write(txt[i])
o.close(); al = {(x["track"], x["side"], round(x["start"], 2)) for x in pickle.load(open(os.environ["TEXT"], "rb")) if x["ratio"] <= .35}   # analysis/belt-text: sounds of the search index
ix = lambda i: (K[i]["k"], K[i]["c"], round(K[i]["a"], 2)) in al
for n in sorted({r[2] for r in rows}): x = [r for r in rows if r[2] == n]; print(f"{n}: matches {len(x)}, different places {len({round(r[3], 1) for r in x})}; with a FILE reference {len({round(r[3], 1) for r in x if K[r[5]]['file']})}, with one that analysis/belt-text reads as the search index of a Blueprint {len({round(r[3], 1) for r in x if ix(r[5])})}; highest likeness there {max([r[7] for r in x if ix(r[5])], default=0):.2f}")
pickle.dump(rows, open(f"{W}/rows.pkl", "wb")); print(len(rows), "matches over the marks")
# share of each soundtrack
g, tm, short = examples(); G = {}
for l in open(f"{H}/../sn-samples/sounds-BR.tsv"):
    k, c, a, d, q, _ = l.rstrip("\n").split("\t"); G.setdefault(k+c, []).append((float(a), float(d), q))
exg = {(v[0]+v[1], round(v[2]+.004, 3)): q for q, v in g.items()}; hitg = {F: set() for F in ("FILE", "NON-FILE")}
for s, F, h, f, names in M:
    if s == "b": hitg[F] |= {exg.get((names[int(x[4])], round(x[5], 3))) for x in h}
print("groups of sounds matched: FILE", len(hitg["FILE"]), "NON-FILE", len(hitg["NON-FILE"]), "any", len(hitg["FILE"]|hitg["NON-FILE"]), "of", len(g))
print("soundtrack | direct (A, FILE), share of time | groups (B), FILE | groups (B), any | FILE by A or B | any by A, B or C | matches A | different speeds")
for n in TEN:
    t = np.zeros(1801, bool); fa = t.copy(); fb = t.copy(); an = t.copy(); dc = t.copy(); x = [r for r in rows if r[2] == n and r[0] == "a"]
    for r in x: fa[int(r[3]*10):int((r[3]+r[4])*10)+1] = 1
    for r in rows: dc[int(r[3]*10):int((r[3]+r[4])*10)+1] |= r[2] == n and r[0] == "c"
    for a, d, q in G[n]:
        z = slice(int(round(a*10)), max(int(round((a+d)*10)), int(round(a*10))+1)); fb[z] |= q in hitg["FILE"]; an[z] |= q in hitg["FILE"]|hitg["NON-FILE"]
    print(f"{n:6} {fa.mean():6.1%} {fb.mean():6.1%} {an.mean():6.1%} {(fa|fb).mean():6.1%} {(fa|an|dc).mean():6.1%} {len(x):5d} {len({round(12*np.log2(r[6]), 1) for r in x})}")
# ladder
for s in DONE:
    v = [(r[5], r[6], r[10]) for r in rows if r[0] == s and r[9]]; u = {}
    for i, sp, l in v: u.setdefault((i, round(12*np.log2(sp), 1)), []).append(l)
    L = np.array([np.median(x) for x in u.values()]); 
    if len(L): print(f"search {s.upper()}: {len(v)} matches with a clock, {len(L)} different (reference, speed); within 0.02 of the ladder of 44,100: {np.mean(abs(L) < .02):.0%} (chance 16%); offsets in steps of 0.01:", np.histogram(L, 25, (-.125, .125))[0], "| best ladder at", max((float(np.mean(abs((L-c+.125) % .25-.125) < .02)), round(float(c), 3)) for c in np.arange(-.125, .125, .005)))
print("speeds of matches, semitones:", np.percentile([12*np.log2(r[6]) for r in rows], [0, 10, 50, 90, 100]).round(1) if rows else "none")
