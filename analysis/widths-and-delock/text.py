"""NEO, AZO and DIFF as text: red / 16 is the first half of each letter's byte, blue / 16 (NEO: green / 16) the second half.
Writes texts/*.txt. Usage: python3 -I analysis/widths-and-delock/text.py > analysis/widths-and-delock/text.txt"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
import re
WORDS = {w.strip().lower() for w in open(P + "/analysis/ramps/data/english-words.txt", encoding="utf-8", errors="ignore")} if os.path.exists(P + "/analysis/ramps/data/english-words.txt") else None
os.makedirs(HERE + "/texts", exist_ok=True)
sets = [("neo", rgb("neo"), 1, None)] + [("azo-0", raw601(LIVE, "azo-0-live"), 2, 25)] + [(f"azo-{i}", rgb(f"azo-{i}"), 2, 25) for i in (1, 2, 3, 4)] + [("diff", raw601(ARCH + "♐DIFF.webm", "diff"), 2, 25)]
for n, a, lo, f in sets:
    N = len(a)
    if f: a, w, o = undo_rate(a, f); print(f"\n{n}: {N} saved frames -> {len(a)} at {f} a second; {w:.2%} of the supposed repeats change, against {o:.1%} of other steps")
    else: print(f"\n{n}: {N} frames, no change of speed")
    q = np.rint(a[:, [0, lo]] / 16); off = np.abs(a[:, [0, lo]] - 16 * q).max(1)
    b = (q[:, 0] * 16 + q[:, 1]).clip(0, 255).astype(np.uint8); s = b.tobytes(); t = s.decode("utf-8", "replace")
    third = 3 - lo; print(f"  distance from a multiple of 16: middle {np.median(off):.2f}, 99% below {np.percentile(off, 99):.2f} (evenly spread colours: middle 5.66); unused channel {'BG'[lo == 2]}: mean {a[:, third].mean():.1f}, spread {a[:, third].std():.1f}")
    ctl = int(((b < 32) & (b != 10) & (b != 13)).sum()); print(f"  bytes that are not text (control codes, 127): {ctl + int((b == 127).sum())}; above 127: {int((b > 127).sum())}; not valid UTF-8: {t.count(chr(0xfffd))}")
    ws = re.findall(r"[A-Za-z]{4,}", t)
    if WORDS: 
        sh = np.random.default_rng(0).permutation(b).tobytes().decode("latin1"); w2 = re.findall(r"[A-Za-z]{4,}", sh); print(f"  words of 4+ letters found in our word list: {np.mean([w.lower() in WORDS for w in ws]):.1%} of {len(ws)}; the same letters shuffled: {np.mean([w.lower() in WORDS for w in w2]):.1%} of {len(w2)}")
    m = re.search(r"Title: ([^\r\n]+)", t); print("  title line:", m and m[1], "| starts:", repr(t[:90]), "| ends:", repr(t[-60:]))
    open(f"{HERE}/texts/{n}.txt", "wb").write(s)
