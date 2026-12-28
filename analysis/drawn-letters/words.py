"""Known words against at least 60 others of the same length, everywhere in every picture.   nice PY -B analysis/drawn-letters/words.py WORK [part of a picture's name] > .../words.txt     (writes words.tsv)
Letters 5 to 10 pixels high are laid over the picture, over its half-size (10 to 20) and its quarter-size (20 to 40). Likeness = correlation over the box of the word, sign ignored."""
import csv, re, sys; sys.path.insert(0, "analysis/drawn-letters"); _argv = sys.argv; sys.argv = sys.argv[:2]
from scan import *
from collections import Counter
KNOWN = """DELOCK LOCK BRILL QUOT RELOCK REDLOC REDLOCK ZUFCHO LONE WINGSET RETIO LIMIT SQEN RESQEN BRINE CREM FEND FOND LOVE DEPTH JALVINSACH TEND MALFORM RETSPLIT BROTHER RECOVER HARVEST SLIM RAPID LOCUS CRIMP CLEAN FOLD BREADTH STEM
 LOYAL UPRIGHT MOTH DIAGONAL POINT GOLDEN DUAL HULL BROAD LANYARD RATE BELT BRING CULLET HOLDOUT RESET STRANGE DONE SECOND STRAND REVI PORT NODE SERN ZORO COEF DIFF ROOT FORM BERING HOMESICK STATICINDEF UNFAVORABLE SEMICIRCLE STABILITORY NEWING
 FREEBIRD SEQUENCE GREET LIST HOLD TESTING RESULTS ALWAYS THERE MORE SONG HELP POEM MEANINGLESS UNFOUND THOUGHT GENERATION HOURS SWING SQUARE SEAWATER BENEATH HIDDEN ROCK MURKINESS TIDE ARRIVE
 HUMAN ACTIVITIES VISUAL AUDITORY PERFORMING ARTIFACTS ARTWORKS EXPRESSING AUTHOR DIVERSE RANGE CREATING DOG LUNA""".split()
def controls():
    t = " ".join(open(f"analysis/widths-and-delock/public/{k}.txt", encoding="utf-8", errors="ignore").read() for k in ("1342-0", "43-0", "59", "75", "136", "93-0")); c = Counter(re.findall(r"(?<![\w’'])[a-z]{3,12}(?![\w’'])", t)); by = {}
    for w, n in c.most_common():
        if w.upper() not in KNOWN and n >= 2: by.setdefault(len(w), []).append(w.upper())
    return {L: v[:60] for L, v in by.items()}
KNOWN = list(dict.fromkeys(KNOWN)); CTRL = controls(); FONTS = ["/usr/share/fonts/TTF/DejaVuSansCondensed.ttf", "/usr/share/fonts/liberation/LiberationSerif-Regular.ttf"]; SIZES = (5, 6, 7.5, 9.5); WORDL = KNOWN + [w for L in sorted(CTRL) for w in CTRL[L]]
def groups():
    "all words of one length, drawn alike and laid in boxes of one size: (length, size, typeface, style, small) -> numbers of the words, words x h x w, each with mean 0 and length 1"
    G = {}; FO = [ImageFont.truetype(f, 48) for f in FONTS]
    for L in range(3, 13):
        ix = [i for i, w in enumerate(WORDL) if len(w) == L]
        if not ix: continue
        for cap in SIZES:
            for fi in range(len(FONTS)):
                for st in ("fill", "outline"):
                    for low in (0, 1):
                        t = [draw(WORDL[i].lower() if low else WORDL[i], FO[fi], cap, 1., 0, st) for i in ix]; h, w = max(x.shape[0] for x in t), max(x.shape[1] for x in t); c = np.zeros((len(t), h, w), np.float32)
                        for k, x in enumerate(t): o = (w - x.shape[1]) // 2; c[k, h - x.shape[0]:, o:o + x.shape[1]] = x
                        c -= c.mean((1, 2), keepdims=True); c /= np.sqrt((c ** 2).sum((1, 2), keepdims=True)); G[L, cap, fi, st, low] = (np.array(ix), torch.from_numpy(c).to(dev))
    return G
class Plane:
    "one plane, brought to a spread of 1 against its surroundings; its transform and running sums"
    def __init__(s, x, m, pad=130):
        s.h, s.w = x.shape; g = lambda y: F.avg_pool2d(F.pad(y[None, None], (12, 12, 12, 12)), 25, 1)[0, 0]; n = g(m) + 1e-4; mu = g(x * m) / n; sd = (g(x * x * m) / n - mu * mu).clamp(min=0).sqrt(); x = (x - mu) * m / (sd + .03 * float(x.max()) + 1e-6)
        s.S = (-(-(s.h + 40) // 64) * 64, -(-(s.w + pad) // 64) * 64); s.F = torch.fft.rfft2(x, s=s.S); s.x = x; c = lambda y: F.pad(y.double().cumsum(0).cumsum(1), (1, 0, 1, 0)); s.a, s.b, s.m = c(x), c(x * x), c(m); s.floor = float((x * x).mean()) * .1
    def box(s, c, h, w): return (c[h:, w:] - c[:-h, w:] - c[h:, :-w] + c[:-h, :-w])
    def like(s, t):
        "words x h x w -> for each word the highest likeness, sign ignored, and its place"
        n, h, w = t.shape
        if h > s.h or w > s.w: return None
        N = h * w; v = s.box(s.b, h, w) - s.box(s.a, h, w) ** 2 / N; ok = (v > s.floor * N) & (s.box(s.m, h, w) > .3 * N); q = torch.where(ok, 1 / v.clamp(min=1e-6).sqrt(), 0.).float(); V = []; A = []
        for b in t.split(max(4, int(4e7 / (s.S[0] * s.S[1])))):
            r = (torch.fft.irfft2(s.F * torch.fft.rfft2(b, s=s.S).conj(), s=s.S)[:, :s.h - h + 1, :s.w - w + 1] * q).abs().flatten(1); x, i = r.max(1); V.append(x); A.append(i)
        return torch.cat(V), torch.cat(A), s.w - w + 1
def planes(T, k, r):
    b = shrink(turn(T, r)[None], k)[0]; m = torch.isfinite(b[0]).float(); b = torch.nan_to_num(b); sat = [float((b[c] - b.mean(0)).abs().mean()) for c in range(3)]; out = [("brightness", Plane(b.mean(0), m))]
    if max(sat) > .02: c = int(np.argmax(sat)); out.append(("rgb"[c], Plane(b[c], m)))
    return out
def job():
    W = _argv[1]; part = _argv[2] if len(_argv) > 2 else ""; P = pictures(W); words = WORDL; print("known", len(KNOWN), "| others by length", {L: len(v) for L, v in sorted(CTRL.items())}, flush=True); G = groups()
    out = csv.writer(open(HERE + ("words.tsv" if not part else f"words-{part}.tsv"), "w"), delimiter="\t"); out.writerow("picture word case known likeness position reduced size typeface style plane row column".split())
    for n, (a, fam) in P.items():
        if part and part not in n or n.startswith(("LANYARD, tenth", "UPRIGHT, frame ", "Season", "DUAL, points")) or n in ("GOLDEN, video", "GOLDEN, 2022 copy", "HARVEST", "JALVINSACH, as posted", "JALVINSACH, rows moved back by content"): continue
        T = torch.from_numpy(a / 255).permute(2, 0, 1).to(dev); h, w = T.shape[1:]; big = h * w > 2e6; B = torch.zeros(2 * len(words), device=dev); A = [None] * (2 * len(words))
        for k in ((2, 4) if big else (1, 2, 4)):
            if min(h, w) // k < 12: continue
            for r in ((0, 4) if big else range(8)):
                for pn, pl in planes(T, k, r):
                    for (L, cap, fi, st, low), (ix, t) in G.items():
                        if k > 1 and cap == SIZES[0]: continue
                        z = pl.like(t)
                        if z is None: continue
                        j = torch.from_numpy(ix + low * len(words)).to(dev); up = z[0] > B[j]; B[j] = torch.maximum(B[j], z[0]); at = z[1].cpu().numpy()
                        for m in np.flatnonzero(up.cpu().numpy()): A[ix[m] + low * len(words)] = (r, k, cap, fi, st, pn, int(at[m]), z[2])
        A = {j: v for j, v in enumerate(A) if v}
        B = B.cpu().numpy(); res = []
        for j, (r, k, cap, fi, st, pn, at, wd) in A.items(): y, x = divmod(int(at), wd); wo = words[j % len(words)]; low = j >= len(words); kn = j % len(words) < len(KNOWN); out.writerow([n, wo, "small" if low else "capitals", int(kn), "%.3f" % B[j], r, k, cap, fi, st, pn, y, x])
        for low in (0, 1):
            for L in range(3, 13):
                c = np.array([B[words.index(x) + low * len(words)] for x in CTRL.get(L, [])]); c = c[c > 0]
                if len(c) < 20: continue
                be = c.std() * np.sqrt(6) / np.pi; mu = c.mean() - .5772 * be
                for x in KNOWN:
                    if len(x) == L and (v := B[words.index(x) + low * len(words)]) > c.max(): j = words.index(x) + low * len(words); p = 1 - np.exp(-np.exp(-(v - mu) / be)); res.append((p, x, low, v, c.max(), A[j]))
        res.sort(key=lambda t: t[0]); print(f"{n} | words above all others of their length: {len(res)} of {2 * len(KNOWN)}, expected {2 * len(KNOWN) / 61:.1f}"); [print("     p %.1e %-12s %s likeness %.3f, best other %.3f, %s" % (p, x, "small" if l else "capitals", v, m, str(t[:6]) + " row %d column %d" % divmod(int(t[6]), t[7]))) for p, x, l, v, m, t in res[:4]]; sys.stdout.flush()
if __name__ == "__main__": job()
