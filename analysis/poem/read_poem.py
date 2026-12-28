"""read_poem.py OUTDIR: the English text in the sound of FEND group C, read from three copies of it.
  nice python3 analysis/poem/read_poem.py /tmp/poemwork      (from anywhere; needs numpy, scipy, ffmpeg; about 3 minutes, 2 GB)
Copies: FEND 12 (the whole sound), FOND 0's right channel (from byte 8731) and MAX TEND (from byte 8735, at 0.475 of FOND's volume, shifted up).
Each is 8-bit text at 100 bytes a second. The page is 236 characters wide (UTF-8 characters, not bytes). The text wanders down it: each
character of the text, spaces included, is one place further down or further right than the one before.
Writes poem.txt and letters.tsv (every character with the value measured in each copy) next to this script, and the raw reading to OUTDIR.
The two numbers that turn a heard value into a byte (per copy) are fitted on the words listed in SURE; none of the doubtful letters is in them."""
import sys, pathlib, numpy as np
from scipy.signal import fftconvolve
H = pathlib.Path(__file__).resolve().parent; P = H.parents[1]; sys.path.insert(0, str(H.parent / "sound-files"))
from textread import values; from sparse_read import shape, read
W = pathlib.Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True)
A = P / "archive-org/unfavorablesemicircle_201912/youtube2"
FEND = str(A / "FEND 12-aHdHjDQxbOo.webm"); FOND = str(A / "FOND 0-3a9LSIXuKNc.webm"); MAX = str(P / "one-offs/second-channel/♐MAX_TEND MALFORM-rc__oa08k4Q.webm")
SURE = ["thesquareman", "seawater", "seeps", "eneath", "hidden", "generation", "willsoonarrive", "Violet", "rangeoften", "moonofyesteryear", "nanocean",
        "monsoon", "becomesfrighten", "systemiswelldistilled", "simplething", "sourceoflost", "windofsilence", "distortion", "flesh"]
LEN = 121786
def refine(v, x, base, sup):
    """learn the smearing shape from the copy itself and solve again"""
    h = shape(); K = len(h) // 2; L = 60; p = np.nonzero(sup)[0]; rows = np.unique(np.clip((p[p < 130000, None] + np.arange(-15, 16)).ravel(), 0, len(v) - 1))
    x = x.copy(); y = v - base
    for it in range(2):
        xp = np.pad(x, L); M = np.empty((len(rows), L + 1)); M[:, 0] = xp[rows + L]
        for j in range(1, L + 1): M[:, j] = xp[rows + L - j] + xp[rows + L + j]
        tail = fftconvolve(x, np.where(np.abs(np.arange(-K, K + 1)) > L, h, 0), "same"); c = np.linalg.lstsq(M, y[rows] - tail[rows], rcond=None)[0]
        h = h.copy(); h[K - L:K + L + 1] = np.r_[c[::-1], c[1:]] * (.944 / c[0])
        g = fftconvolve(y - fftconvolve(x, h, "same"), h, "same") * sup; d = g.copy(); gg = g @ g
        for i in range(150):
            if gg < 1e-4: break
            q = fftconvolve(fftconvolve(d, h, "same"), h, "same") * sup + 1e-4 * d; al = gg / (d @ q); x += al * d; g -= al * q; g2 = g @ g; d = g + g2 / gg * d; gg = g2
    return x, y - fftconvolve(x, h, "same")
def copy(name, path, ch, ph, start, k=1., o=0.):
    v = (values(path, ch, 100, ph=ph)[0].astype(float) - o) / k
    nz = np.nonzero(np.abs(v - (128 - o) / k) > 1.5)[0]; v = v[:nz[-1] + 1]
    x, base, sup, _ = read(v, shape()); x, r = refine(v, x, base, sup)
    x, sup, r = (np.pad(a[start:start + LEN], (0, max(0, start + LEN - len(a)))) for a in (x, sup, r))
    print("%s: %d places stand out, left over sd %.3f" % (name, sup.sum(), r[200:-200].std()))
    return x, sup
C = {"fend12": copy("FEND 12", FEND, 0, .983, 0), "fond_right": copy("FOND right", FOND, 1, .983, 8731),
     "max_tend": copy("MAX TEND", MAX, 0, .483, 8735, .475, 67.3)}
sup = C["fend12"][1]; ref = C["fend12"][0]
big = sup & (np.abs(ref) > 20)
for n in C: C[n] = (C[n][0] / np.median(C[n][0][big] / ref[big]), C[n][1])
sd = {n: np.std((C[n][0] - ref)[big & (np.abs(C[n][0] - ref) < 3)]) for n in C if n != "fend12"}
print("disagreement with FEND 12 (sd):", {n: round(float(s), 3) for n, s in sd.items()})
def text_of(x, cal):
    """returns the track: list of (character index, lead position, bytes)"""
    t = cal[0] * (32 + x) + cal[1]
    cont = sup & (t >= 123.5) & (t <= 191.5); cont[1:] &= (t[:-1] >= 123.5) & sup[:-1]; cont[0] = False
    cidx = np.cumsum(~cont) - 1; lead = np.nonzero(sup & ~cont)[0]; at = {int(cidx[i]): int(i) for i in lead}
    def unit(i):
        k = i + 1
        while k < len(t) and cont[k]: k += 1
        return list(range(i, k))
    cs = sorted(at); best = {}; back = {}
    for c in cs:
        best[c] = 1.; back[c] = None
        for step in range(1, 11):                     # places moved: dr lines down and dc across (right, rarely left)
            for dr in range(0, step + 1):
                for dc in ([step - dr] if step == dr or dr == 0 else [step - dr, dr - step]):
                    p = c - dr * 236 - dc
                    if p in best and p < c:
                        val = best[p] + 1 - .45 * (step - 1) - (.02 if dr == 0 else 0) - (.25 if dc < 0 else 0)
                        if val > best[c]: best[c], back[c] = val, (p, step)
    end = max(best, key=best.get); path = []
    while True:
        b = back[end]; path.append((end, at[end], unit(at[end]), 0 if b is None else b[1]))
        if b is None: break
        end = b[0]
    return path[::-1], cidx
def char(t, u):
    q = int(round(float(t[u[0]])))
    if len(u) == 1: return "\n" if q in (10, 13) else chr(q) if 32 < q < 127 else "\ufffd"
    if abs(t[u[0]] - 13) < 2.5 or abs(t[u[0]] - 10) < 2: return "\n"
    return "\ufffd"
# first pass with a plain guess, then fit each copy's two numbers on the sure words and read again
combined = lambda cals: sum((cals[n][0] * (32 + C[n][0]) + cals[n][1]) / s ** 2 for n, s in weights.items()) / sum(1 / s ** 2 for s in weights.values())
weights = {"fend12": .28, "fond_right": .35, "max_tend": .45}
cals = {n: (.988, .46) for n in C}
for rnd in range(2):
    t = combined(cals); path, cidx = text_of(t - 32, (1, 0))
    letters = [(u[0], char(t, u)) for _, _, u, _ in path if len(u) == 1 and char(t, u) != "\n"]; s = "".join(c for _, c in letters)
    pairs = []
    for w in SURE:
        score, i = max((sum(abs(ord(s[i + k]) - ord(w[k])) <= 1 for k in range(len(w))), i) for i in range(len(s) - len(w)))
        if score >= len(w) - 1: pairs += [(letters[i + k][0], ord(w[k])) for k in range(len(w))]
        else: print("sure word not found:", w)
    pos, true = np.array(pairs).T
    for n in C:
        v = 32 + C[n][0][pos]; ok = np.abs(v - true) < 2.5; a, b = np.polyfit(v[ok], true[ok], 1); e = a * v[ok] + b - true[ok]; cals[n] = (a, b); weights[n] = e.std()
        if rnd: print("%s: byte = %.4f * heard %+.3f on %d sure letters; error sd %.3f; rounds right %.4f" % (n, a, b, ok.sum(), e.std(), (np.abs(e) < .5).mean()))
t = combined(cals); path, cidx = text_of(t - 32, (1, 0))
each = {n: cals[n][0] * (32 + C[n][0]) + cals[n][1] for n in C}
out = ""; rows = []
for j, (c, i, u, step) in enumerate(path):
    out += " " * max(step - 1, 0)
    ch = char(t, u); line = out.count("\n") + 1; col = len(out) - out.rfind("\n")
    out += ch
    rows.append((j, c // 236, c % 236, line, col, ch, i, u))
(W / "poem_read.txt").write_text(out, encoding="utf-8")
with open(H / "letters.tsv", "w", encoding="utf-8") as f:
    print("n\tpage_line\tpage_column\ttext_line\ttext_column\tread\tbyte_in_fend12\t" + "\t".join(C) + "\tcombined\t(values are bytes; a multi-byte unit lists each)", file=f)
    for j, pr, pc, line, col, ch, i, u in rows:
        print(j, pr, pc, line, col, {"\n": "<line end>"}.get(ch, ch), i, *[",".join("%.2f" % each[n][k] for k in u) for n in C], ",".join("%.2f" % t[k] for k in u), sep="\t", file=f)
others = int(sup.sum() - sum(len(u) for *_, u in rows)); print("characters in the text %d; other bytes on the page %d" % (len(rows), others))
# the scattered characters: how often each one comes up
used = {k for *_, u in rows for k in u}
import collections
cont = sup & (t >= 123.5) & (t <= 191.5)
single = [int(round(float(t[k]))) for k in np.nonzero(sup)[0] if k not in used and not cont[k] and t[k] < 127 and not (k + 1 < len(t) and cont[k + 1])]
F = collections.Counter(chr(q) for q in single if 32 < q < 127)
letters_ = {c: F[c] for c in "abcdefghijklmnopqrstuvwxyz"}; print("scattered single characters", len(single), "| lower-case letters", sum(letters_.values()), "|", letters_)
print("digits", {c: F[c] for c in "0123456789"}, "| punctuation", sum(v for c, v in F.items() if not c.isalnum()), "| upper-case", sum(v for c, v in F.items() if c.isupper()))
order = "".join(chr(int(round(float(t[k])))) if 32 < t[k] < 127 else "." for k in np.nonzero(sup)[0] if k not in used and not cont[k])
print("in the order of the file, first 300:", order[:300])
# line by line
lines = out.split("\n"); lines = [l.strip() for l in lines if l.strip()]
for n, l in enumerate(lines, 1): print("%2d %s" % (n, l))
# poem.txt: the reading, with every change made by hand listed here. \ufffd = a many-byte filler character. [..] marks a letter put in where the
# sound has another character (a filler written over it, or a value on the wrong side of a rounding edge; see letters.tsv and README in the report).
FIX = {1: [], 3: [("qock", "[r]ock")], 4: [("generation\ufffd", "generation "), ("sooo", "soo[n]")], 5: [("n\ufffd range", " [o]range")],
       6: [("( ri\ufffdf", " ri[se]"), ("thefblue", "the blue")], 7: [("\ufffdA", "A"), ("droq", "dro[p]"), ("in\ufffda", "in a")],
       8: [("storm     becomes", "storm becomes"), ("fri ghten\ufffd ed", "frighten[ed]")], 10: [("Whil\ufffd", "Whil[e]"), ("t \ufffdruth", "t[r]uth"), ("aklpcated", "a[l]l[o]cated")],
       11: [("messaue o \ufffdf", "messa[g]e o[ ]f")], 13: [("to\ufffd mmorow", "tommorow"), ("trabks", "tra[c]ks")],
       14: [("I \ufffdidde \ufffdn", "[H][i]dden"), ("nf all", "[o]f all")], 15: [(" ir ", " i[s] ")], 17: [("past- is", "past[,] is"), ("t \ufffdo", "to")],
       18: [("future\ufffd      has penmanship-", "future has penmanship[,]")], 19: [("aas blready b  een", "[h]as [a]lready been")]}
final = []
for n, l in enumerate(lines, 1):
    for old, new in FIX.get(n, []):
        if old not in l: print("line", n, "no longer reads", repr(old))
        l = l.replace(old, new)
    final.append(l.replace("o[ ]f", "of").replace("  ", " ").strip("\ufffd "))
(H / "poem_as_read.txt").write_text("\n".join(lines) + "\n", encoding="utf-8"); (H / "poem.txt").write_text("\n".join(final) + "\n", encoding="utf-8")
print("\n".join(final))
# the scattered characters down the columns (the order of the file, printed above, is along the lines)
keys = sorted((int(cidx[k]) % 236, int(cidx[k]) // 236, k) for k in np.nonzero(sup)[0] if k not in used and not cont[k] and 32 < t[k] < 127)
print("\nscattered characters read down the columns, first 300:", "".join(chr(int(round(float(t[k])))) for *_, k in keys)[:300])
