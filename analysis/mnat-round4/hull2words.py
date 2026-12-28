"""hull2words.py HULL.wav WORDS.tsv NAMES.pkl... : words of public lists in HULL's second piece. Marks: CHECKS.txt, step 1b"""
import sys, re, pickle, collections; from box import *; from hull2 import T, R, S
x, r = load(sys.argv[1]); g, cut, t1 = 2.984, .975, 18.31859; a = int((t1 - 15.95) * R); M = int((20.3 - 15.95) * R); z = torch.tensor(grid(x, r, t1 - a / R, R, M), dtype=torch.float32, device=dev)[None]; B = Box(M, cut); bs = []
for lam in (.5, 1., 2.):
    b = None; p = .05
    for i in range(10): b, e, q = B.solve(z, g, 128., it=150, pull=p, b=b, switch=100 if i == 0 else 0); p = lam / (b + 12)
    bs.append(b[0].cpu().numpy()); print("weight %.1f misfit %.2f" % (lam, e.item()))
bs = np.array(bs); np.save("hull2b.npy", bs); print("the three readings differ by %.1f in the middle case where over 85" % np.median(bs.std(0)[bs[1] > 85]))
L = collections.defaultdict(set)
for l in open(sys.argv[2]):
    w = l.split("\t")[0]
    if w.isascii() and w.isalpha(): L[len(w)] |= {w.lower(), w.capitalize()}
for f in sys.argv[3:]:
    for w in open(f).read().split("\n"):
        for p in re.findall(r"[A-Z][a-z]+|[a-z]+", w): L[len(p)] |= {p, p.lower()}
L = {k: sorted(v) for k, v in L.items() if 5 <= k <= 20}; print("words by length", {k: len(v) for k, v in sorted(L.items())})
def scan(b):
    N = len(b); hits = []
    for n, c in sorted(L.items()):
        C = torch.tensor(np.array([list(w.encode()) for w in c]), dtype=torch.float32, device=dev); V = torch.tensor(b, dtype=torch.float32, device=dev).unfold(0, n, 1); alt = torch.tensor(np.where(np.arange(n) % 2, -1., 1.), dtype=torch.float32, device=dev)
        for i in range(0, len(V), 64):
            v = V[i:i + 64]; D = v[:, None] - C[None]; D = torch.where((C[None] < 86) & (v[:, None] < 86), 0 * D, D); k = ((D @ alt) / n).clamp(-6, 6); e = ((D - k[..., None] * alt) ** 2).mean(2).sqrt(); o = e.topk(min(12, e.shape[1]), 1, largest=False)
            for j in range(len(v)):
                w = c[o.indices[j, 0]]; e0 = o.values[j, 0].item()
                if e0 > 1.3: continue
                e1 = next((o.values[j, q].item() for q in range(1, o.indices.shape[1]) if sum(p != s for p, s in zip(c[o.indices[j, q]].lower(), w.lower())) >= 2), 9.)
                p = i + j; before = b[p - 1] if p else 0; behind = b[p + n] if p + n < N else 0
                if e0 < .6 * e1 and not (96 < behind < 123) and (w[0].isupper() or not 96 < before < 123): hits.append((p, w, e0, e1))
    return hits
b = bs[1]; H = scan(b); Hr = scan(b[::-1].copy()); print("HITS forwards %d, backwards %d" % (len(H), len(Hr))); L0 = len(T); known = [(a + d, a + d + L0) for d in (0, 387)]
H.sort(); 
for p, w, e0, e1 in H: print("%6d %7.3f s  %-18s %.2f  next %.2f %s" % (p, t1 + (p - a) / R, w, e0, e1, "(known sentence)" if any(u <= p < v for u, v in known) else ""))
print("backwards:", [(w, round(e, 2)) for _, w, e, _ in Hr])
runs = [m.span() for m in re.finditer("1{6,}", "".join("1" if 90 < q < 126 else "0" for q in b))]; cov = sum(any(p < v and p + len(w) > u for p, w, _, _ in H) for u, v in runs); print("runs of six or more small letters: %d, with a word %d" % (len(runs), cov))
