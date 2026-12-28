"""GOLDEN's text, word by word, then letter by letter. Dark gaps in the 51-pixel pattern split it into four words. For each word, every
candidate is drawn capital in 15 fonts, squeezed into the gap-to-gap space (ends free by half a pixel) and correlated with the
three rows. Candidates: real English words. Then each letter is swapped for all 26. Run with python3 -I. Arg 1: words per slot."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
import golden_text as g; from golden_text import *
B = OUT + "/data/fonts/"
F2 = fonts("DejaVuSans.ttf DejaVuSans-Bold.ttf DejaVuSansCondensed-Bold.ttf LiberationSans-Regular.ttf LiberationSans-Bold.ttf NimbusSansNarrow-Bold.otf DroidSans-Bold.ttf NotoSans-Bold.ttf NotoSans-Black.ttf SourceSansPro-Black.otf SourceSansPro-Bold.otf LiberationSerif-Bold.ttf Hack-Bold.ttf LiberationMono-Bold.ttf DejaVuSerif-Bold.ttf".split())
FT2 = [ImageFont.truetype(p, 40) for p in F2]
MM = np.concatenate([M, M], 1)
SLOT = {"THERE": (3.0, 16.6), "IS": (18.0, 23.0), "ALWAYS": (24.0, 41.0), "MORE": (42.0, 53.0)}          # ink runs from..to, in columns; 53 wraps to 2


def score(word, a, b):
    lo, hi = int(a) - 1, int(np.ceil(b)) + 1; o = MM[:, lo:hi] if lo >= 0 else MM[:, lo + 51:hi + 51]; W = hi - lo; o = o - o.mean(); on = np.sqrt((o ** 2).sum()); best = (-1,)
    for k, f in enumerate(FT2):
        w = round(f.getlength(word)); bb = f.getbbox(word); H = f.getbbox("H"); w = bb[2] - bb[0]; im = Image.new("L", (w, 60), 0); ImageDraw.Draw(im).text((-bb[0], 0), word, 255, f); t, h = H[1], H[3] - H[1]
        for da in (-.5, 0, .5):
            for db in (-.5, 0, .5):
                s = w / (b + db - a - da); x0 = (lo - a - da) * s; big = Image.new("L", (round(W * s) + 2, 60), 0); big.paste(im, (round(-x0), 0))
                for cap, d in ((3, 0), (3.6, .3), (4, .5)):
                    px = h / cap; T = np.asarray(big.resize((W, 3), Image.BOX, box=(0, t + d * px, min(W * s, big.width), t + (d + 3) * px)), float); T = T - T.mean(); c = (T * o).sum() / (np.sqrt((T ** 2).sum()) * on + 1e-9)
                    if c > best[0]: best = (float(c), os.path.basename(F2[k]), cap, da, db)
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]); raw = open(OUT + "/results/golden-words.tsv", "w"); raw.write("slot\tkind\tcandidate\tscore\n")
    words = open(OUT + "/data/english-words.txt").read().upper().split(); r = np.random.default_rng(3)
    for w, (a, b) in SLOT.items():
        t = score(w, a, b); pool = [x for x in words if len(x) in ((len(w),) if len(w) < 3 else (len(w) - 1, len(w), len(w) + 1)) and x != w]; pick = r.permutation(pool)[:n]
        S = sorted(((score(x, a, b)[0], str(x)) for x in pick), reverse=True); v = np.array([s for s, _ in S]); raw.writelines(f"{w}\tword\t{x}\t{s:.4f}\n" for s, x in [(t[0], w)] + S); print(f"{w}: {t[0]:.3f} {t[1:]} rank {(v >= t[0]).sum() + 1} of {len(v) + 1}; others mean {v.mean():.3f} sd {v.std():.3f}; top", [(round(s, 3), x) for s, x in S[:8]], flush=True)
        for i, ch in enumerate(w):
            L = sorted(((score(w[:i] + c + w[i + 1:], a, b)[0], c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"), reverse=True); raw.writelines(f"{w}\tletter {i + 1}\t{c}\t{s:.4f}\n" for s, c in L); print("    letter", i + 1, ch, "rank", [c for _, c in L].index(ch) + 1, " ".join(f"{c}{s:.2f}" for s, c in L[:6]), flush=True)
