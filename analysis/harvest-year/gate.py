"""python gate.py OUT dev|gate [LO HI RULE] : the planted cases of CHECKS.txt. HARVEST is not compared with anything here."""
from lib_year import *
from collections import Counter
PAR = (.8, .8, 4.); black = (pr.pan.max(2) < 30); share = float(black[core].mean()); gate = gate_cases(); dev = [i for i in range(len(names)) if i not in gate]
def others(idx): return np.array([min(abs(t[j] - t[i]) for i in idx) > 1 for j in range(len(t))])
def planted(z, seed, lo, hi, msk): return seen(damage(shade(fill(z), land), PAR, share, np.random.default_rng(seed)), msk, lo, hi)
def lead(s): v = np.sort(s)[::-1]; return v[0] - v[1]
if sys.argv[2] == "dev":
    maps = {i: damage(shade(fill(raw[i]), land), PAR, share, np.random.default_rng(100 + i)) for i in dev}; rows = []
    for lo in (1.5, 2., 3.):
        for hi in (12., 25.):
            Z = Field(details(lo, hi), core).at(); r = {i: like(seen(maps[i], core, lo, hi), Z, others([i])) for i in dev}
            for rule in "AB":
                w = [score(r[i], others([i]), rule) for i in dev]; y = sum(int(a.argmax() == grp[i]) for i, (a, b) in zip(dev, w)); s = sum(int(b.argmax() == sea[i]) for i, (a, b) in zip(dev, w)); rows.append((y, s, lo, hi, rule)); print("LO %.1f HI %.0f rule %s: years right %d, season right %d of %d" % (lo, hi, rule, y, s, len(dev)), flush=True)
    print("chosen:", max(rows, key=lambda q: q[:2]))
else:
    lo, hi, rule = float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; D = details(lo, hi); Z = Field(D, core).at(); wrong = []; tab = open(pr.H0 + "/gate-cases.tsv", "w"); tab.write("case\tscenes\tright years\tfirst years\tlead\tright season\tfirst season\tlead\n")
    def one(kind, ids, z, seed, use, ZZ=Z, msk=core, keep=True):
        r = like(planted(z, seed, lo, hi, msk), ZZ, use); a, b = score(r, use, rule); gi = set(grp[ids]); right = GN[grp[ids[0]]] if len(gi) == 1 else "none"; si = set(sea[ids]); sr = SN[sea[ids[0]]] if len(si) == 1 else "none"
        if keep: tab.write("\t".join([kind, " ".join("%s-%s" % (sat[i][:2] + sat[i][2:].replace("0", ""), day[i]) for i in ids), right, GN[a.argmax()], "%.4f" % lead(a), sr, SN[b.argmax()], "%.4f" % lead(b)]) + "\n")
        return a, b, r
    ok = Counter(); perm = []; near = []; g = np.random.default_rng(11); base = {}
    wide = core & cut(B["dist"] > 182); Zw = Field(D, wide).at()
    for i in gate:
        o = others([i]); a, b, r = one("G1", [i], raw[i], 200 + i, o); base[i] = a; y = a.argmax() == grp[i]; ok["years"] += y; ok["season"] += b.argmax() == sea[i]
        if not y: wrong.append(lead(a))
        if b.argmax() != sea[i]: near.append(lead(b))
        r0 = np.where(o, r, -9); ok["nearest scene in the right years"] += grp[r0.argmax()] == grp[i]; ok["nearest scene in the right season"] += sea[r0.argmax()] == sea[i]
        s = o & (sat != sat[i]); a2, b2, _ = one("G3", [i], raw[i], 200 + i, s); ok["years, own satellite out"] += a2.argmax() == grp[i]; ok["season, own satellite out"] += b2.argmax() == sea[i]
        a3, _, _ = one("G4 water", [i], raw[i], 200 + i, o, Zw, wide); ok["years, border 182 m"] += a3.argmax() == grp[i]
        for _ in range(200):
            q = grp.copy()
            for st in sorted(set(zip(sea.tolist(), sat.tolist()))): j = np.where((sea == st[0]) & (sat == st[1]) & o)[0]; q[j] = q[g.permutation(j)]
            perm.append(score(r, o, rule, q)[0].argmax() == grp[i])
    print("G1 years right %d of 40 (30 needed)\nG2 season right %d of 40 (34 needed)\nG3 years right without the own satellite %d of 40 (24 needed); season %d" % (ok["years"], ok["season"], ok["years, own satellite out"], ok["season, own satellite out"]))
    print("G4 season: years right with exchanged labels %.1f%% (35%% at most)\nG4 water: years right with the wider border %d of 40 (26 needed)" % (100 * np.mean(perm), ok["years, border 182 m"]))
    print("   beside the marks: single nearest scene in the right years %d, in the right season %d of 40" % (ok["nearest scene in the right years"], ok["nearest scene in the right season"]))
    hazy = [(n, z) for n, z, r in zip(B["names"], B["raw"], B["r"]) if .3 <= r < .6 and "S2A" not in n]; hy = [(int(re.search(r"_(\d{4})\d{4}", n).group(1)) - 1999) // 3 for n, _ in hazy]; h = 0; still = 0
    for i in g.permutation(gate)[:20]:
        j = int(g.choice([j for j in range(len(hazy)) if hy[j] != grp[i]])); A, C = fill(raw[i]), fill(hazy[j][1]); z = A / A[land].mean() + C / C[land].mean()
        a, _, _ = one("G4 cloud, mixed with " + GN[hy[j]], [i], z, 400 + i, others([i])); h += a.argmax() == hy[j]; still += a.argmax() == grp[i]
    print("G4 cloud: the cloudy scene's years first %d of 20 (7 at most); right years %d (%d partly cloudy scenes)" % (h, still, len(hazy)))
    c = 0
    for q in range(20):
        k = q % 6; ids = list(g.choice(np.where(grp == k)[0], int(g.integers(3, 6)), replace=False)); st = np.array([fill(raw[i]) / fill(raw[i])[land].mean() for i in ids]); a, _, _ = one("C1", ids, st.mean(0) if q % 2 else np.median(st, 0), 600 + q, others(ids)); c += a.argmax() == k
    print("G5 mosaics of one group: right %d of 20 (15 needed)" % c)
    for q in range(20):
        ids = [int(g.choice(np.where(grp == k)[0])) for k in range(6)]; ids += [int(v) for v in g.choice([i for i in range(len(names)) if i not in ids], 2, replace=False)]; st = np.array([fill(raw[i]) / fill(raw[i])[land].mean() for i in ids]); a, _, _ = one("C2", ids, st.mean(0) if q % 2 else np.median(st, 0), 700 + q, others(ids)); wrong.append(lead(a))
    good = [lead(base[i]) for i in gate if base[i].argmax() == grp[i]]
    if wrong: print("lead of the first years, wrong answers (gate and C2): 95%% are under %.4f (%d cases); right answers over that: %d of %d" % (np.quantile(wrong, .95), len(wrong), sum(np.array(good) > np.quantile(wrong, .95)), len(good)))
    print("lead of the first season, wrong answers: %s" % (", ".join("%.4f" % v for v in near) or "none")); print("right by group:", {GN[k]: "%d of %d" % (sum(base[i].argmax() == k for i in gate if grp[i] == k), sum(grp[i] == k for i in gate)) for k in range(6)})
