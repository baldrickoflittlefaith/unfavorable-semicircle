"""score.py CACHE_FOLDER   All readings of mnat's recipe, the single steps, and this project's program on each copy (CHECKS.txt). Run from the project folder."""
import sys, csv, itertools, numpy as np
sys.path[:0] = ["analysis/poem-page", "analysis/poem-blocks"]
import read_poem as rp; from common import TEXT, IDX, LINES
C = sys.argv[1]; Z = np.load(C + "/recipe.npz"); K = {n: dict(np.load(f"{C}/{n}.npz")) for n in ("FEND 5", "FEND 10", "FEND 12", "FOND 0", "MAX TEND")}
T = list(csv.DictReader(open("analysis/poem-page/characters.tsv", encoding="utf-8"), delimiter="\t")); BYTE = np.array([int(r["byte"]) for r in T])
sel = [k for k, i in enumerate(IDX) if TEXT[i] not in " \r\n"]; WANT = "".join(TEXT[IDX[k]] for k in sel); PL = BYTE[sel]; assert len(WANT) == 570, len(WANT)
WORD = [next(w for w in [TEXT[max(TEXT.rfind(" ", 0, IDX[k]), TEXT.rfind("\n", 0, IDX[k])) + 1:].split()[0]]) for k in sel]
off = max(range(-3, 4), key=lambda o: K["FEND 5"]["marks"][PL + o].sum())                    # numbering of the table against that of our program
offs = {"G": off, "M": off, "Z": off + 1}; print("numbering offset", off)
char = lambda v: chr(int(round(v))) if 32 < round(v) < 127 else "\ufffd"
def P(v, o=off): got = [char(x) for x in v[PL + o]]; return sum(a == b for a, b in zip(got, WANT)), [(n, WORD[n], WANT[n], got[n]) for n in range(570) if got[n] != WANT[n]]
def align(text):
    """smallest number of changes against the 570; among equals the most matches -> right, extras, list of (place, wanted, printed)"""
    g = "".join(text.split()); n, m = len(WANT), len(g); D = np.zeros((n + 1, m + 1), int); D[0] = np.arange(m + 1) * 1000; D[:, 0] = np.arange(n + 1) * 1000; G = np.array([ord(c) for c in g]); ar = np.arange(1, m + 1) * 1000
    for i in range(1, n + 1):
        best = np.minimum(D[i - 1, :-1] + np.where(G == ord(WANT[i - 1]), -1, 1000), D[i - 1, 1:] + 1000)
        D[i, 1:] = np.minimum(np.minimum.accumulate(best - ar) + ar, i * 1000 + ar)
    i, j, bad, right, extra = n, m, [], 0, []
    while i or j:
        if i and j and D[i, j] == D[i - 1, j - 1] + (-1 if WANT[i - 1] == g[j - 1] else 1000):
            i -= 1; j -= 1; right += WANT[i] == g[j]
            if WANT[i] != g[j]: bad.append((i, WORD[i], WANT[i], g[j]))
        elif i and D[i, j] == D[i - 1, j] + 1000: i -= 1; bad.append((i, WORD[i], WANT[i], ""))
        else: j -= 1; extra.append((i, g[j]))
    return right, len(extra), bad[::-1], extra[::-1]
def show(bad): return ", ".join(f"{w}: {a}>{b or 'lost'}" for _, w, a, b in bad)
def size(level): b = np.median(level); return (level - b) * 96 / (128 - b)
def ruler(alpha, start):
    """straight line through the 25 clicks (the first 25 taller than 40)"""
    k = np.flatnonzero(alpha > 40); k = k[k > 10][:25]; assert len(k) == 25 and len(set(np.diff(k))) == 1, k; let = np.arange(25) + ord(start); return k, let, np.polyfit(alpha[k], let, 1)
def page(sz, thr, collapse):
    pg = {}; pl = i = 0
    while i < len(sz):
        if abs(sz[i]) >= thr: pg[pl] = i
        i += 1 if not collapse or sz[i] < 118 else 2 if sz[i] < 180 else 3; pl += 1
    return pg
def chain235(pg):
    """S1: from the mark nearest place 233 (counted from 0), next = 1 or 2 places on plus 0 to 4 rows of 235"""
    keys = sorted(pg); s0 = min(keys, key=lambda p: abs(p - 233)); sc = {s0: (1., None, 1)}
    for p in keys:
        for r in (1, 2):
            for b in range(5):
                q = p - r - 235 * b
                if q in sc and p > s0:
                    v = sc[q][0] + 1 - .45 * (r == 2) - .45 * max(0, b - 2)
                    if p not in sc or v > sc[p][0]: sc[p] = (v, q, r)
    p = max(sc, key=lambda p: sc[p][0]); path = []
    while p is not None: path.append((pg[p], sc[p][2])); p = sc[p][1]
    return path[::-1]
def text(path, num): return "".join(" " * (s - 1) + rp.to_character(num[i]) for i, s in path)

print("\n== 1. THE RECIPE ON FEND 5, every reading =="); rows = []; paths = {}; low = {}
for f, h, late in itertools.product(("F0", "F1"), "GZM", (0, 3)):
    if h == "M" and late: continue                                        # the highest point does not depend on it
    lev = Z[f"FEND 5|{f}|{h}|{late}"]; alp = Z[f"FEND 10|{f}|{h}|{late}"]; sz, sa = size(lev), size(alp)
    for thr, col in itertools.product((6, 10, 20), (0, 1)): paths[f, h, late, thr, col] = chain235(page(sz, thr, col))
    for rl, st in itertools.product("ABCD", "ba"):
        k, let, line = ruler(sa, st)
        num = np.polyval(np.polyfit(alp[k], let, 1), lev) if rl == "A" else np.polyval(line, sz) if rl != "D" else np.polyval(np.polyfit(alp[k] - np.median(alp), let, 1), lev - np.median(lev))
        if rl == "C":
            near = let[np.argmin(np.abs(sz[:, None] - sa[k][None]), axis=1)]; inside = (sz > sa[k].min() - .5) & (sz < sa[k].max() + .5); num = np.where(inside, near, num)
        for sh in (("0",) if late else ("0", "+3", "-3", "+3 high")):
            v = num + {"0": 0, "+3": 3, "-3": -3, "+3 high": 3 * (num > 127)}[sh]; p, bad = P(v, offs[h])
            for thr, col in itertools.product((6, 10, 20), (0, 1)):
                path = paths[f, h, late, thr, col]; r, e, tb, _ = align(text(path, v)); rows.append(dict(filter=f, height=h, ruler=rl, letters=st + "-", shift="3 samples" if late else sh, clicks=thr, symbols="one place" if col else "bytes", P=p, T=r, extra=e, marks=len(path)))
                low[tuple(list(rows[-1].values())[:7])] = (v, path, bad, tb)
with open("analysis/poem-mnat/readings.tsv", "w") as o: o.write("\t".join(rows[0]) + "\n"); [o.write("\t".join(map(str, r.values())) + "\n") for r in rows]
print(len(rows), "readings in readings.tsv")
print("P by ruler, letters and shift (range over filter and height; it does not depend on the layout):")
for rl, st, sh in itertools.product("ABCD", "ba", ("0", "3 samples", "+3", "-3", "+3 high")):
    q = [r for r in rows if (r["ruler"], r["letters"], r["shift"]) == (rl, st + "-", sh)]; print(f"  {rl} {st}- {sh:10s} P {min(r['P'] for r in q):3d} to {max(r['P'] for r in q):3d}   T {min(r['T'] for r in q):3d} to {max(r['T'] for r in q):3d}")
for key in ("filter", "height", "clicks", "symbols"):
    for v in sorted({r[key] for r in rows}, key=str): q = [r for r in rows if r[key] == v and r["ruler"] == "D" and r["letters"] == "b-" and r["shift"] == "0"]; print(f"  ruler D, b-, 0: {key}={v}: P {sorted({r['P'] for r in q})} T {min(r['T'] for r in q)} to {max(r['T'] for r in q)}")
rows.sort(key=lambda r: -r["T"]); print("best by T:"); [print("  ", *r.values()) for r in rows[:8]]; print("best by P:"); [print("  ", *r.values()) for r in sorted(rows, key=lambda r: -r["P"])[:5]]
for name, key in (("PLAIN RECIPE", ("F1", "G", "D", "b-", "0", 10, "one place")), ("BEST BY T", tuple(list(rows[0].values())[:7]))):
    v, path, bad, tb = low[key]; r = align(text(path, v)); print(f"\n{name} {key}\n  P {570 - len(bad)}: {show(bad)}\n  T {r[0]}, extras {r[1]}: {show(tb)}\n" + rp.write_out(v, {i: i for i, _ in path}, [(i, s) for i, s in path]))
s0 = Z["FEND 5|F1|G|0"]; print("\nS0, every 235th character from number 234:", repr(text([(i, 1) for i in range(233, len(s0), 235)], np.polyval(ruler(size(Z["FEND 10|F1|G|0"]), "b")[2], size(s0))))[:200])

print("\n== 2 and 3. STEPS ONE AT A TIME =="); alpha_raw = K["FEND 10"]["ours"]; b5, b10 = (np.median(Z[f"FEND {n}|F1|G|0"]) for n in (5, 10)); alpha_raw = alpha_raw * (128 - b10) / (128 - b5)   # change 5: same volume
alpha = rp.remove_smear(alpha_raw - np.median(alpha_raw))[0]
ORDER = ["FEND 12", "FOND 0", "MAX TEND"]; TRI = ["FEND 5", "FOND 0", "MAX TEND"]
import contextlib, io
def combine(names, smear, refine, line=None):
    hs = [K[n]["marks" if smear else "ours"] for n in names]; line = ruler(alpha if smear else alpha_raw, "b")[2] if line is None else line
    path = ours_path(K[names[0]]["marks"]) if smear else chain235(page(hs[0], 10, 1)); on = [i for i, _ in path]; first = np.polyval(line, hs[0]); m = [h[on] for h in hs]
    ref = np.polyval(line, m[0]); nums = [np.polyval(np.polyfit(x, ref, 1), x) for x in m]
    if refine:
        with contextlib.redirect_stdout(io.StringIO()) as out: lines, w = rp.refine_scale(m, nums)
        return np.average([np.polyval(l, h) for l, h in zip(lines, hs)], axis=0, weights=w), path
    return np.mean([np.polyval(np.polyfit(x, ref, 1), h) for x, h in zip(m, hs)], axis=0), path
def ours_path(marks): pg = rp.lay_out(marks); return [(pg[p], s) for p, s in rp.follow_the_poem(pg)]
def report(name, num, path): p, bad = P(num); r = align(text(path, num)); print(f"{name:58s} P {p} T {r[0]} extras {r[1]}"); return p, r[0], bad, r
keep = {}
for smear, refine, tri in itertools.product((0, 1), (0, 1), (0, 1)):
    num, path = combine(TRI if tri else ["FEND 5"], smear, refine); keep[smear, refine, tri] = report(f"smear removed {smear}, scale refined {refine}, three copies {tri}", num, path) + (num, path)
for k, v in keep.items(): print(k, "P wrong:", show(v[2]) if len(v[2]) < 60 else f"{len(v[2])} places")
print("\n== 2. OUR PROGRAM ON EACH COPY ==")
fw = K["FOND 0"]["whole"][:int(K["FOND 0"]["start"]) - 100]
with contextlib.redirect_stdout(io.StringIO()): fond_line = rp.scale_from_alphabet(fw, K["FOND 0"]["smear"])
f_line = ruler(alpha, "b")[2]; one = {}
for n in ("FEND 5", "FEND 12", "FOND 0", "MAX TEND"):
    line = fond_line if n in ("FOND 0", "MAX TEND") else f_line
    if n == "MAX TEND": a = ours_path(K["FOND 0"]["marks"]); i = [q for q, _ in a]; line = np.polyfit(K[n]["marks"][i], np.polyval(fond_line, K["FOND 0"]["marks"][i]), 1)
    num, path = combine([n], 1, 1, line); one[n] = report("program, " + n, num, path) + (num, path); print("   P wrong:", show(one[n][2])); print("   T wrong:", show(one[n][3][2])); num0, _ = combine([n], 1, 0, line); report("   first scale only", num0, path)
m = [K[n]["marks"] for n in ORDER]; path = ours_path(m[0]); on = [i for i, _ in path]; fond = np.polyval(fond_line, m[1][on]); 
with contextlib.redirect_stdout(io.StringIO()): lines, w = rp.refine_scale([x[on] for x in m], [np.polyval(np.polyfit(x[on], fond, 1), x[on]) for x in m])
num3 = np.average([np.polyval(l, x) for l, x in zip(lines, m)], axis=0, weights=w); full = report("program, published three copies", num3, path); print("   P wrong:", show(full[2])); print("   T wrong:", show(full[3][2]), "extras", full[3][3])
printed = open("analysis/poem-page/read_poem.txt", encoding="utf-8").read(); printed = printed[printed.index("By the"):]; r = align(printed); print("published printout: T", r[0], "extras", r[1], show(r[2]))
MN = "\n".join(LINES).replace("generation will", "generation will").replace("rise to", "ri₯e to").replace("in a monsoon", "inĀa monsoon").replace("While", "Whilì").replace("message", "messaue").replace("has already", "aas already").replace("penmanship,", "penmanship")
r = align(MN); print("mnat's published text (rebuilt from the six differences): T", r[0], "extras", r[1], show(r[2]))

print("\n== 4. COMBINING, AND THE SYMBOLS ==")
base = low["F1", "G", "D", "b-", "0", 10, "one place"]; ours_bad = {b[0] for b in full[2]}; rb = {b[0] for b in base[2]}; print("wrong in ours, right in the plain recipe:", [b for b in full[2] if b[0] not in rb]); print("wrong in both:", [b for b in full[2] if b[0] in rb])
anyb = [n for n in ours_bad if any(n not in {b[0] for b in v[2]} for k, v in low.items() if k[4] == "0" and k[3] == "b-")]; print("wrong in ours, right in any reading with b- and no shift:", [(WORD[n], WANT[n]) for n in anyb])
for w, n in [(WORD[n], n) for n in range(570) if WORD[n] in ("already", "message", "has", "rise", "While,")]: print(f"  {w} {WANT[n]}: plain recipe {base[0][PL[n] + off]:.2f}, program FEND 5 {one['FEND 5'][4][PL[n] + off]:.2f}, three copies {num3[PL[n] + off]:.2f}")
print("bytes at the five symbols on the path (first, second, third):")
for r in T:
    if float(r["average"]) > 180:
        i = int(r["byte"]) + off; print("  path mark", r["n"], "| plain recipe", np.round(base[0][i:i + 3], 1), "| program, FEND 5", np.round(one["FEND 5"][4][i:i + 3], 1), "| three copies", np.round(num3[i:i + 3], 1))
print("  U+20AF 226 130 175 | U+0100 196 128 | U+00EC 195 172")
print("+3 on every symbol of the page: shift, share of following bytes in 128-191 (0.5 either side), of first bytes at 194 or more")
pg = rp.lay_out(m[0]); L = [(i, 2 if m[0][i] < 180 else 3) for i in pg.values() if m[0][i] >= 118]; one1 = np.array([num3[i] for i, _ in L]); fol = np.array([num3[i + j] for i, n in L for j in range(1, n)])
for sh in range(-2, 9): print(f"  {sh:+d}: {np.mean((fol + sh > 127.5) & (fol + sh < 191.5)):.3f}  {np.mean(one1 + sh > 193.5):.3f}")
print("  lowest and highest following byte", fol.min().round(1), fol.max().round(1), "| first bytes of three, mean", np.mean([num3[i] for i, n in L if n == 3]).round(2), "| symbols", len(L))

print("\n== 5. ONLY THE LAYOUT EXCHANGED (change 7) ==")
import difflib
for name, pth in (("rows of 236, published path", path), ("rows of 235, first mark at place 234", chain235(page(m[0], 6, 1)))):
    raw = text(pth, num3).replace("\n\n", "\n"); lines_ = [l.strip() for l in raw.split("\n") if l.strip()]; good = [l.strip() for l in LINES]
    r = align(text(pth, num3)); print(f"{name}: {len(pth)} marks, T {r[0]} extras {r[1]}; lines {len(lines_)}; spaces printed {sum(l.count(' ') for l in lines_)}, in the corrected text {sum(l.count(' ') for l in good)}")
    print("   lines that differ:", [a for a, b in zip(lines_, good) if a != b])
sh = [(num3[int(T[k]["byte"]) + off + j], want) for k, ws in ((143, (226, 130, 175)), (199, (196, 128)), (293, (195, 172))) for j, want in enumerate(ws)]
print("shift needed by each byte of the three symbols:", [round(w - v, 2) for v, w in sh], "| one shift within 0.5 of all:", round(max(w - v for v, w in sh) - .5, 2), "to", round(min(w - v for v, w in sh) + .5, 2))
