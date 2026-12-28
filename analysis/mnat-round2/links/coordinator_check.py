"""Second check: the symbols on the poem's page as signs of Windows-1252 moved three places up. Every symbol is compared with the UTF-8 bytes of ALL signs that a list moved by k can give; plain nearest distance, k = 0 to 8 and byte offset 0 to 6. Control: 123 signs drawn at random from the same range."""
import csv, numpy as np, collections
R = list(csv.DictReader(open("analysis/mnat-round2/links/cipher-signs.tsv"), delimiter="\t")); M = [tuple(map(float, r["measured"].split())) for r in R]
W = [bytes([b]).decode("cp1252") for b in range(128, 256) if b not in (0x81, 0x8d, 0x8f, 0x90, 0x9d)] + list("{|}~\x7f")
def miss(signs, off):
    U = collections.defaultdict(list)
    for s in signs:
        e = s.encode(); U[len(e)].append(np.array(list(e), float))
    U = {n: np.array(v) for n, v in U.items()}; return np.array([np.abs(U[len(m)] - (np.array(m) + off)).max(1).min() if len(m) in U else 9 for m in M])
print(len(M), "symbols. Share within 0.75 of a sign, by places moved (rows) and byte offset 0 to 6 (columns)")
for k in range(9): print(k, " ".join("%5.1f" % (100 * (miss([chr(ord(w) + k) for w in W], o) < .75).mean()) for o in range(7)))
rng = np.random.default_rng(1); pool = [chr(ord(w) + d) for w in W for d in range(-40, 41) if ord(w) + d > 127]; print("random lists of the same length, offset 3: best of 200: %.1f" % max(100 * (miss(list(rng.choice(pool, len(W), replace=False)), 3) < .75).mean() for _ in range(200)))
s = "".join(r["sign three places back"].split(" ", 1)[1][:1] if " " in r["sign three places back"] else "?" for r in R); print("\nin order of the page:\n" + s); c = collections.Counter(s); print("\n", c.most_common(20), len(c))
