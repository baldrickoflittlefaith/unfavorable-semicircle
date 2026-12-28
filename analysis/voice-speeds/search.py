"""The whole search, characters forward and backward in the same windows.  search.py DEVICE LIST.txt OUTFOLDER
LIST.txt: lines "id side" (side M, L or R) of sounds.tsv. One result file for each; those present are skipped.
Every window whose mark could reach 0.45 is examined; the others are only counted."""
import os
from voice import *

LOW = .45


def mark(chars, other):
    """`chars` best first. A place belongs to the character that fits it best; it counts if that character passes both rules and was not counted before.
    The mark is the second-best likeness that counts, times how far it lies above the second-best of the other direction."""
    taken, seen, got = [], set(), []
    for a, t, c, b, d in chars:
        if any(abs(t - u) <= .25 for u in taken): continue
        taken.append(t)
        if b < TURNED and d < OFF and c not in seen: got.append((a, t, c)); seen.add(c)
    return (got[1][0] ** 2 / max(other, .05) if len(got) > 1 else 0.), got


def second(v): return v.max(2).values.topk(2, 1).values[:, 1]


def main():
    device, names, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]); torch.set_num_threads(1); M = Matcher(device); out.mkdir(exist_ok=True)
    rows = {r[0]: r for r in (l.split("\t") for l in (ROOT / "analysis/voice-speeds/sounds.tsv").read_text().splitlines()[1:])}; size = 1 if device == "cpu" else 24
    for line in Path(names).read_text().split("\n"):
        if not line.strip(): continue
        i, side = line.split()[:2]; dst = out / f"{i}-{side}.jsonl"
        if dst.exists(): continue
        f = ROOT / rows[i][4]; x = decode(f, REAL, 1 if side == "M" else 2)
        if side != "M": x = x[: len(x) // 2 * 2].reshape(-1, 2)[:, "LR".index(side)]
        z = x[:len(x) // 800 * 800].reshape(-1, 800).astype(float); loud = np.r_[0, np.cumsum((z ** 2).sum(1))]       # loudness in steps of 0.1 s
        x = torch.tensor(x.copy(), device=device); looks = [0, 0]; tmp = open(f"{dst}.part", "w")
        for k, v in enumerate(SPEEDS):
            if v is None: continue
            hop, m = round(REAL * HOP / (RATE * v)), round(REAL * N / (RATE * v))
            sounds = lambda a: loud[min(len(loud) - 1, (a + m) // 800)] - loud[min(len(loud) - 1, a // 800)] > 1e-10 * m      # windows of digital silence are left out
            starts = [a for a in range(0, max(1, len(x) - 4 * REAL), hop) if sounds(a)]
            for j in range(0, len(starts), size):
                some = starts[j:j + size]; w, _ = M.windows(x, some, v); ev = M.even(w); P = M.peaks(ev, False), M.peaks(ev, True); s = second(P[0][0]), second(P[1][0]); looks[0] += len(some)
                for d in (0, 1):
                    for b in (s[d] ** 2 / s[1 - d].clamp(min=.05) >= LOW).nonzero()[:, 0].tolist():
                        if s[d][b] < .2: continue
                        looks[1] += 1; c = M.judge(x, some[b], v, bool(d), .15, (P[d][0][b], P[d][1][b]), raw=True); h, got = mark(c, float(s[1 - d][b]))
                        if h >= LOW: tmp.write(json.dumps([d, k, round(some[b] / REAL, 2), round(h, 3), round(float(s[1 - d][b]), 3), [(round(a, 3), round(some[b] / REAL + t / v, 2), n) for a, t, n in got[:8]]]) + "\n")
        tmp.write(json.dumps(dict(id=i, side=side, seconds=len(x) / REAL, looks=looks[0], examined=looks[1])) + "\n"); tmp.close(); os.rename(f"{dst}.part", dst); print(i, side, looks, flush=True)


if __name__ == "__main__": main()
