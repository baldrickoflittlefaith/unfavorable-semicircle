"""facts.py: the figures on the wiki page of the poem, from three copies of the sound.   nice python3 -B analysis/poem-page/facts.py > analysis/poem-page/facts.txt
Reads FEND 12, FOND 0 (right channel) and MAX TEND with read_one.py's functions, at the instant that suits each copy, sets each copy's scale on the words in
SURE (the list of analysis/poem/read_poem.py, with its "nanocean" corrected; no doubtful letter is in them), and averages them. Run from the project folder. numpy and ffmpeg only.
Writes uncorrected.txt (the average and each copy by itself) and characters.tsv next to this script."""
import sys, glob, numpy as np, collections; sys.path.insert(0, "analysis/poem-page")
from read_one import *
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; H = "analysis/poem-page/"
COPY = {"FEND 12": (A + "FEND 12-aHdHjDQxbOo.webm", 0), "FOND right": (A + "FOND 0-3a9LSIXuKNc.webm", 87.31), "MAX TEND": (glob.glob("one-offs/second-channel/*MAX_TEND*")[0], 87.35)}
SURE = ["thesquareman", "seawater", "seeps", "eneath", "hidden", "generation", "willsoonarrive", "Violet", "rangeoften", "moonofyesteryear", "anocean",
        "monsoon", "becomesfrighten", "systemiswelldistilled", "simplething", "sourceoflost", "windofsilence", "distortion", "flesh"]
N = 121784; L = {}; raw = {}
for n, (f, t) in COPY.items():
    w, count = sound(f, t); s, level, left, blank, _ = measure(w, N); L[n] = level; raw[n] = np.interp((np.arange(N) + s) * SR / RATE, np.arange(len(w)), w)
    print("%s: %d bytes, sampled at %.4f s + byte/100, a blank rests at %.2f, scale of the marks x %.4f, %d marks, left over sd %.3f" % (n, count, t + s / RATE, blank, 96 / (128 - blank), (level != 32).sum(), left))
sup = np.sum([L[n] != 32 for n in L], 0) >= 2; print("marks in all three:", np.all([L[n] != 32 for n in L], 0).sum(), "| in two or more:", sup.sum())
avg = np.where(sup, np.median(list(L.values()), 0), 32); page = characters(avg); path = track(page); at = np.array([i for _, i, _ in path])
let = [i for i in at if 40 < avg[i] < 130]; s = "".join(char(avg[i] * .966 + 1.2) for i in let); T = []
for u in SURE:
    good, j = max((sum(abs(ord(s[j + m]) - ord(u[m])) <= 1 for m in range(len(u))), j) for j in range(len(s) - len(u)))
    if good < len(u) - 1: print("not found:", u, good); continue
    T += [(let[j + m], ord(u[m])) for m in range(len(u))]
pos, true = np.array(T).T; val = {}; wt = {}
for n in L:
    ok = np.abs(L[n][pos] * .966 + 1.2 - true) < 2.5; a, b = np.polyfit(L[n][pos][ok], true[ok], 1); val[n] = np.where(sup, a * L[n] + b, 32); e = val[n][pos][ok] - true[ok]; wt[n] = 1 / e.std() ** 2
    blank = np.median(raw[n]); g = 96 / (128 - blank)
    print("%s: byte = %.4f x level %+.3f on %d of %d sure letters; unscaled: byte = %.4f x (wave - %.2f) + %.2f; error sd %.3f, largest %.2f; rounds right %.1f%%" % (n, a, b, ok.sum(), len(true), a * g, blank, 32 * a + b, e.std(), np.abs(e).max(), 100 * (np.abs(e) < .5).mean()))
X = sum(val[n] * wt[n] for n in L) / sum(wt.values()); e = X[pos] - true; print("average of the three: error sd %.3f, largest %.2f, rounds right %.1f%% of %d" % (e.std(), np.abs(e).max(), 100 * (np.abs(e) < .5).mean(), len(e)))
r = [np.corrcoef(val[a][pos] - true, val[b][pos] - true)[0, 1] for a, b in (("FEND 12", "FOND right"), ("FEND 12", "MAX TEND"), ("FOND right", "MAX TEND"))]; print("do the errors go together? correlation FEND-FOND %.2f, FEND-MAX %.2f, FOND-MAX %.2f" % tuple(r))
# the page
size = collections.Counter(1 if avg[i] < 150 else 2 if avg[i] < 212 else 3 for i in page.values()); onpath = set(at.tolist()); rest = [i for i in page.values() if i not in onpath]
chars = N - size[2] - 2 * size[3]; print("\npage: %d bytes, %d characters = %.2f rows of %d; not blank %d (%.2f%%): one byte %d, two bytes %d, three bytes %d" % (N, chars, chars / WIDTH, WIDTH, len(page), 100 * len(page) / chars, size[1], size[2], size[3]))
print("on the path %d; elsewhere %d, of which one byte %d, symbols %d" % (len(path), len(rest), sum(avg[i] < 150 for i in rest), sum(avg[i] >= 150 for i in rest)))
lead = np.array([X[i] for i in page.values() if avg[i] >= 150]); print("first bytes of symbols: two-byte mean %.2f sd %.2f, three-byte mean %.2f" % (lead[lead < 208].mean(), lead[lead < 208].std(), lead[lead > 208].mean()))
# the readings, and the comparison with the repaired text
out = {"average": X, **val}; plain = {n: [l.strip() for l in text(path, b).split("\n")] for n, b in out.items()}
own = [l for l in plain["average"] if l]; prog = open("analysis/poem/poem_as_read.txt", encoding="utf-8").read().split("\n")[:-1]
fixed = [l.replace("[", "").replace("]", "") for l in open("analysis/poem/poem.txt", encoding="utf-8").read().split("\n") if l]
print("\nlines", len(own), len(prog), len(fixed)); [print("program: %s\nhere:    %s" % (p, o)) for p, o in zip(prog, own) if p != o]
def align(a, b):
    """a: characters read, b: letters wanted. pairs (index in a or None, index in b or None), fewest changes; a near miss in value is preferred"""
    D = np.zeros((len(a) + 1, len(b) + 1)); D[:, 0] = np.arange(len(a) + 1); D[0] = np.arange(len(b) + 1)
    cost = lambda i, j: 0 if a[i] == b[j] else .9 if abs(ord(a[i]) - ord(b[j])) <= 2 else 1.1
    for i in range(len(a)):
        for j in range(len(b)): D[i + 1, j + 1] = min(D[i, j] + cost(i, j), D[i, j + 1] + 1, D[i + 1, j] + 1)
    i, j, o = len(a), len(b), []
    while i or j:
        if i and j and D[i, j] == D[i - 1, j - 1] + cost(i - 1, j - 1): i -= 1; j -= 1; o.append((i, j))
        elif i and D[i, j] == D[i - 1, j] + 1: i -= 1; o.append((i, None))
        else: j -= 1; o.append((None, j))
    return o[::-1]
rows = [[]]; prev = ""
for c, i, n in path:
    q = char(X[i])
    if q != "\n": rows[-1].append((c, i, q))
    elif prev != "\n": rows.append([])
    prev = q
rows = [z for z in rows if z]; tally = collections.Counter(); each = collections.Counter(); inline = collections.Counter(); print("\nline | read | wanted | page row, column | FEND 12 | FOND | MAX TEND | average | in the line")
for ln, (row, want) in enumerate(zip(rows, fixed), 1):
    b = want.replace(" ", ""); P = align([q for *_, q in row], b)
    for a, j in P:
        if a is not None and j is not None:
            for n in val: each[n] += char(val[n][row[a][1]]) == b[j]
        tally["wanted"] += j is not None
        if a is not None and j is not None and row[a][2] == b[j]: tally["same"] += 1; continue
        kind = "missing" if a is None else "extra" if j is None else "changed"; tally[kind] += 1; inline[ln] += 1
        c, i, q = row[a] if a is not None else (0, 0, "-"); near = "".join(x for x in (b[:j] + "[" + b[j] + "]" + b[j + 1:] if j is not None else "extra"))
        print(ln, "|", q, "|", b[j] if j is not None else "nothing", "|", kind, "|", divmod(c + PAD, WIDTH), "|", " | ".join("%.2f" % val[n][i] for n in val) if a is not None else "", "| %.2f" % X[i] if a is not None else "", "|", near)
print(dict(tally), "| lines without a difference:", [l for l in range(1, 20) if not inline[l]]); print("letters equal to the repaired text, each copy alone:", dict(each))
with open(H + "uncorrected.txt", "w", encoding="utf-8") as f:
    for n in plain: print("== %s ==\n%s\n" % ({"average": "Weighted average of the three copies"}.get(n, n + " alone"), "\n".join(l for l in plain[n] if l)), file=f)
with open(H + "characters.tsv", "w", encoding="utf-8") as f:
    print("n\tpage_row\tpage_column\tread\tbyte\t" + "\t".join(val) + "\taverage\tplaces_moved", file=f)
    for j, (c, i, n) in enumerate(path): print(j, *[z + 1 for z in divmod(c + PAD, WIDTH)], char(X[i]).replace("\n", "<line end>"), i, *["%.2f" % val[m][i] for m in val], "%.2f" % X[i], n, sep="\t", file=f)
# how the copies differ among themselves
three = [[char(val[n][i]) for n in val] for i in at if avg[i] < 150]; print("one-byte characters on the path %d: all three copies agree on %d, two of three on %d" % (len(three), sum(len(set(t)) == 1 for t in three), sum(len(set(t)) == 2 for t in three)))
# layout
real = [(c, char(X[i]), n) for c, i, n in path]; print("\nsteps between neighbours on the path (rows down, places right):"); st = collections.Counter()
for (c, a, _), (d, b, _) in zip(real, real[1:]):
    m = (d - c + 100) // WIDTH; x = d - c - m * WIDTH; st[m, x] += 1
    if x < 0 or m + x > 2: print("   after %r before %r: %d down, %d across" % (a, b, m, x))
print("  ", st.most_common())
# the older reading (analysis/poem/read_poem.py) at the same letters, and every letter that either reading gives differently from the repaired text
old = {int(r[6]): (r[5], r[10]) for r in (l.rstrip("\n").split("\t") for l in open("analysis/poem/letters.tsv", encoding="utf-8")) if r[0] != "n"}
print("\nline | adopted | page row, column (from 1) | older reading, value | FEND 12 | FOND | MAX TEND | average | read now | in the line"); older = settled = 0; onletters = set(); word = []; edge = []
for ln, (row, want) in enumerate(zip(rows, fixed), 1):
    b = want.replace(" ", ""); w = [m for m, z in enumerate(want) if z != " "]
    for a, j in align([q for *_, q in row], b):
        if a is None or j is None: continue
        c, i, q = row[a]; o, v = old.get(i, ("none", "")); onletters.add(i); new = not word or want[w[j] - 1] == " " or j == 0; edge += [((ln, "".join(z for _, z in word[-1])), c - word[-1][-1][0], ln == lastln)] if new and word else []; word += [[]] if new else []; word[-1].append((c, b[j])); lastln = ln; older += o != b[j]; settled += o != b[j] and q == b[j]
        if o != b[j] or q != b[j]: print(ln, "|", b[j], "|", *[z + 1 for z in divmod(c + PAD, WIDTH)], "|", o, v, "|", " | ".join("%.2f" % val[n][i] for n in val), "| %.2f |" % X[i], q, "|", want[:w[j]] + "[" + b[j] + "]" + want[w[j] + 1:])
print("letters the older reading had different: %d of 570; %d of them now read as the repair" % (older, settled))
print("characters on the older path that are not on this one:", [(o, v) for i, (o, v) in sorted(old.items()) if i not in onpath and o != "<line end>"], "| here and not there:", sorted(char(X[i]) for i in onpath if i not in old))
# control: the longest chain among the scattered characters alone
left = {c: i for c, i in page.items() if i not in onpath}; print("longest chain with the poem's characters taken out: %d of %d" % (len(track(left)), len(left)))
gaps = sum(n - 1 for _, _, n in path[1:]) + 4      # the 4 are the characters on the path that belong to no word
print("chance that a given place holds a scattered character: %.2f%%; expected on %d letters: %.1f, on %d places without a letter between them: %.1f" % (100 * len(left) / chars, len(onletters), len(onletters) * len(left) / chars, gaps, gaps * len(left) / chars))
print("scattered one-byte characters:", collections.Counter("lower-case letters" if char(X[i]).islower() else "digits" if char(X[i]).isdigit() else "upper-case" if char(X[i]).isupper() else "other" for i in left.values() if avg[i] < 150))
# how the words lie: D = the next letter is one row down, R = one place right
import random
W = [("".join(z for _, z in w), "".join({1: "R", WIDTH: "D"}.get(y[0] - x[0], "?") for x, y in zip(w, w[1:]))) for w in word]; kinds = lambda z: "one letter" if not z else "all down" if "R" not in z else "all right" if "D" not in z else "down then right" if "RD" not in z else "turns back"
print("\nwords", len(W), dict(collections.Counter(kinds(z) for _, z in W)), "| steps inside words", dict(collections.Counter("".join(z for _, z in W))), "| other:", [w for w in W if "?" in w[1] or "RD" in w[1]])
print("down then right:", " ".join(a[:len(z.rstrip("R")) + 1] + "/" + a[len(z.rstrip("R")) + 1:] for a, z in W if kinds(z) == "down then right"))
print("all right:", " ".join(a for a, z in W if kinds(z) == "all right"))
long = [z for _, z in W if z]; total = sum(map(len, long)); n = sum(z.count("R") for z in long); rng = random.Random(1); got = []
for _ in range(10000):
    m = set(rng.sample(range(total), n)); i = c = 0
    for z in long: c += "RD" in "".join("R" if i + q in m else "D" for q in range(len(z))); i += len(z)
    got.append(c)
print("the same %d right steps placed at random in the %d: words that turn back, lowest %d, middle %d of 10,000 tries" % (n, total, min(got), sorted(got)[5000]))
print("from the last letter of a word to the first of the next on the same line, by how the word ended:"); tab = collections.Counter()
for (l, a), d, same in edge:
    z = next(z for q, z in W if q == a); m = (d + 100) // WIDTH
    if same: tab["down" if z.endswith("D") else "right" if z else "one letter", (m, d - m * WIDTH)] += 1
print("  ", tab.most_common())
print("line ends (carriage return 13, line feed 10):", [("%.1f %.1f" % (X[path[j][1]], X[path[j + 1][1]]), {1: "side by side"}.get(path[j + 1][0] - path[j][0], "other")) for j in range(len(path) - 1) if char(X[path[j][1]]) == char(X[path[j + 1][1]]) == "\n"])
near = [(z, round(float(X[page[c]]), 2)) for w in word for c, z in w if abs(abs(X[page[c]] - round(float(X[page[c]]))) - .5) < .1 and X[page[c]] < 130]; print("letters within 0.1 of the border between two characters:", len(near), near)
print("value minus letter over the %d letters that read as the repaired text: sd %.3f, largest %.2f" % ((lambda e: (len(e), np.std(e), np.abs(e).max()))(np.array([X[page[c]] - ord(z) for w in word for c, z in w if char(X[page[c]]) == z]))))
D = [(c - a, page[c] - page[a]) for w in word for (a, _), (c, _) in zip(w, w[1:]) if c - a == WIDTH]; print("steps one row down inside words: %d, all 236 characters; in bytes %s" % (len(D), sorted(collections.Counter(d for _, d in D).items())))
# the alphabet page (35 marks are too few to learn the smear from, so the assumed one is kept)
w, count = sound(A + "FEND 2-YUMaPwNLWSg.webm", 0); s = instant(w); level, left, blank, _ = solve(w, s, 8729); i =       np.flatnonzero(np.abs(level - 32) > 6); i = i[(i > 100) & (i < 8500)]      # not the edge of the sound
print("\nFEND 2: %d bytes, blank rests at %.2f, %d marks at bytes %s, spacing %s" % (count, blank, len(i), i[:3].tolist() + ["..."] + i[-1:].tolist(), set(np.diff(i).tolist())))
for name, want in (("b to z, 1 to 9, 0", "bcdefghijklmnopqrstuvwxyz1234567890"), ("a to y, 1 to 9, 0", "abcdefghijklmnopqrstuvwxy1234567890")):
    t = np.array([ord(q) for q in want], float); a, b = np.polyfit(level[i], t, 1); e = a * level[i] + b - t; print("  read as %s: byte = %.4f x level %+.3f, error sd %.3f, a blank would be %.2f" % (name, a, b, e.std(), 32 * a + b))
print("\ndistance of a letter's measured byte from the adopted text, 566 letters that are not overwritten:"); G = [(page[c], ord(z)) for w in word for c, z in w if char(X[page[c]]) == z]; gi, gt = np.array(G).T
for n, b in out.items(): e = np.abs(b[gi] - gt); print("  %s: median %.2f, within half a step %.1f%%, within one step %.1f%%, largest %.2f" % (n, np.median(e), 100 * (e < .5).mean(), 100 * (e < 1).mean(), e.max()))
