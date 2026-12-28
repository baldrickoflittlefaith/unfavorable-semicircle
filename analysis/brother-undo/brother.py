"""BROTHER itself, after the gate.   python -B analysis/brother-undo/brother.py > analysis/brother-undo/brother.txt"""
import sys; sys.path[:0] = ["analysis/brother-undo", "analysis/brother-corner"]
from undo import *
P = np.asarray(Image.open("analysis/brother-page/BROTHER-picture.png").convert("RGB")).astype(float); G = np.median(P, 2); NEW, OLD = G, np.roll(G, (256, 256), (0, 1))
show = lambda v: "%.3f (%.3f, %.3f)" % (np.mean(v), *v)


def over(new, old, a, b, seed=0):
    "forward network: share of the spread of NEW left over"
    q = Net(patches(old, a, 2), new[a], seed, states=False)(patches(old, b, 2))[:, 0] * 128; return float(((q - new[b]) ** 2).mean() / new[b].var())


if __name__ == "__main__":
    print(f"pairs {PAIRS.sum()}, in the two halves used {ONE.sum()} and {TWO.sum()} | lit: corners {np.mean(OLD[PAIRS] > 30):.3f}, middle {np.mean(NEW[PAIRS] > 30):.3f}, both {((OLD > 30) & (NEW > 30))[PAIRS].sum()} | likeness {np.corrcoef(OLD[PAIRS], NEW[PAIRS])[0, 1]:.3f}")
    main = both(NEW, OLD); own = both(NEW, OLD, 0); a, b = lit_right(main), lit_right(own)
    print("lit right, 5 x 5 pixels: ", show([right(c, t) for c, _, t in main])); print("lit right, own brightness:", show([right(c, t) for c, _, t in own])); print("called lit / lit:", show([(c > 0).sum() / (t > 0).sum() for c, _, t in main]))
    c, t = np.concatenate([m[0] for m in main]), np.concatenate([m[2] for m in main]); table = np.array([[((t == i) & (c == j)).sum() for j in range(4)] for i in range(4)]); print("rows: true state black, 64, 124, 218; columns: called\n", table)
    print("unchanged middle taken as it stands, lit right:", round(float((state(NEW) == state(OLD))[CLEAR & (OLD > 30)].mean()), 3))
    w3 = lit_right(both(NEW, np.roll(OLD, 3, 1))); far = np.roll(OLD, (40, 40), (0, 1)); ok = PAIRS & np.roll(PAIRS, (40, 40), (0, 1)); w40 = lit_right(both(NEW, far, reg=(ONE & ok, TWO & ok))); print(f"wrong pairs: moved by 3 columns {w3:.3f}, moved by 40 and 40 {w40:.3f}")
    print(f"MARK 1 (75%): {'met' if a >= .75 else 'NOT MET'} | MARK 2 (15 points over own brightness): {'met' if a - b >= .15 else 'NOT MET'}, {100 * (a - b):.1f} | MARK 3 (wrong pairs under 75%): {'met' if max(w3, w40) < .75 else 'NOT MET'}")
    print("\nSecondary\n(a) 9 x 9 surroundings:", show([right(c, t) for c, _, t in both(NEW, OLD, 4)]))
    for part in (.25, .5): print(f"(b) learned from {part:.0%} of the pairs:", show([right(c, t) for c, _, t in both(NEW, OLD, part=part)]))
    dark = np.concatenate([NEW[r] < 10 for r in (TWO, ONE)]); li = t > 0; print(f"(c) hidden lit pixels: {li.sum()}, under 10 in the middle {dark[li].mean():.3f}; lit right there {np.mean((c == t)[li & dark]):.3f}, elsewhere {np.mean((c == t)[li & ~dark]):.3f}")
    y, x = [np.concatenate([np.nonzero(r)[k] for r in (TWO, ONE)]) for k in (0, 1)]; bl = (y // 16) * 32 + x // 16; g = np.random.default_rng(3); n, k = [np.bincount(bl[li], w, 1024) for w in (None, (c == t)[li])]; u = np.flatnonzero(n); d = [k[j].sum() / n[j].sum() for j in (g.choice(u, len(u)) for _ in range(200))]; print("(d) 200 redraws of blocks, 2.5 and 97.5 of 100:", np.percentile(d, (2.5, 97.5)).round(3))
    print("(e) forward network, spread left over:", show([over(NEW, OLD, *r) for r in ((ONE, TWO), (TWO, ONE))]))
    from plant import made
    for seed in range(1, 6): o, w, kind, how = made(seed); print("    made picture,", kind, how, show([over(w, o, *r) for r in ((ONE, TWO), (TWO, ONE))]))
    name, left, best, near = forward(NEW, OLD); print("\nforward families, spread left over:", {k: round(v, 3) for k, v in left.items()}, best, f"| neighboring leftovers alike {near:.3f} | named: {name}")
