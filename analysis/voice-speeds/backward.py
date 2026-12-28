"""Chance windows of the real soundtracks, only with the characters played BACKWARD.  backward.py few|rest SEED LOOKS OUT.jsonl
Windows are drawn in proportion to the looks of the whole search, from LOCUS and ROOT (few) or from all others (rest).
A window whose mark reaches 0.2 is also looked at one step of speed higher and lower: like a hit, it counts with what two neighboring steps reach."""
from plant import *
from search import mark


def main():
    few, seed, looks, out = sys.argv[1] == "few", int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; M = Matcher(); r = np.random.default_rng([seed, 99]); done = 0
    L = [l for l in LIST if Path(l[3]).name.startswith(FEW) == few]; w = np.array([l[1] for l in L]); p = np.array(SPEEDS) / sum(SPEEDS)
    while done < looks:
        f = L[int(r.choice(len(L), p=w / w.sum()))]; s = r.uniform(0, max(0, f[1] - 150)); x = decode(ROOT / f[3], REAL, 1, s, 160)
        if len(x) < 18 * REAL or x.std() < 1e-4: open(out, "a").write(json.dumps(dict(file=f[3], quiet=1)) + "\n"); continue
        x = torch.tensor(x.copy()); rows = []
        for k in r.choice(len(SPEEDS), 40, replace=False, p=p).tolist():
            a = int(r.integers(max(1, len(x) - round(REAL * N / (RATE * SPEEDS[k]))))); done += 1
            def one(k):
                if not 0 <= k < len(SPEEDS): return 0.
                raw, own, other = both(M, x, a, SPEEDS[k], True); return mark(raw, other[1])[0]
            h = one(k); rows.append([k, round(SPEEDS[k], 4), a, round(h, 3), round(min(h, max(one(k - 1), one(k + 1))), 3) if h >= .2 else 0.])
        open(out, "a").write(json.dumps(dict(file=f[3], start=s, rows=rows)) + "\n")


if __name__ == "__main__": main()
