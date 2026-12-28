"""POINT's letters: the counts, and the chance of LOVE and JALVIN after a shift of the alphabet.   python3 -B analysis/point-page/letters_odds.py > analysis/point-page/letters_odds.txt
The find is ShadowMorphyn's (sources/community-wiki/docs/POINT.md). The picture of it shows letters only, digits left out, and 250 letters for each shift. No new decoding is tried here."""
from collections import Counter
raw = "".join(open("transcripts/point.txt").read().split()); A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; read = raw.replace("-", ""); c = Counter(read); m = len(read) / 36
print("numbers", len(raw), "; characters", len(read), "; blanks", raw.count("-"), "; average", round(m, 1), "; commonest and rarest", c.most_common(1), c.most_common()[-1:], "; chi-squared %.1f, random about 35" % sum((v - m) ** 2 / m for v in c.values()))
print("a character follows itself", sum(a == b != "-" for a, b in zip(raw, raw[1:])), "times; expected %.0f" % (sum(a != "-" != b for a, b in zip(raw, raw[1:])) / 36))
L = [(i, x) for i, x in enumerate(raw) if x in A]; shift = lambda s: "".join(A[(A.index(x) + s) % 26] for i, x in L); print("letters without the digits", len(L))
for s in range(26):
    for w in ("LOVE", "JALVIN"):
        k = shift(s).find(w)
        if k >= 0: print(f"   {w}: {s} places forward = {(26 - s) % 26} back, letters {k + 1} to {k + len(w)}, clips", [L[j][0] for j in range(k, k + len(w))])
n = shift(4).index("PVRKLSDQNHIZYQHWXKE") + 19; print("letters in the picture of the find", n, ", the last from clip", L[n - 1][0])
for N in (n, len(L)): print(f"   in {N} random letters, expected number at any of 25 shifts: LOVE {(N - 3) * 25 / 26 ** 4:.4f} ; JALVIN {(N - 5) * 25 / 26 ** 6:.2e} = 1 in {26 ** 6 / 25 / (N - 5):,.0f} ; both at one shift 1 in {26 ** 10 / 25 / (N - 3) / (N - 5):,.0f}")
print("   the same in %d letters if any of 1,000 words of four letters and any of 100 titles of six or more had counted (numbers assumed, for scale only): 1 in %.0f" % (n, 26 ** 10 / 25 / (n - 3) / (n - 5) / 1e5))
