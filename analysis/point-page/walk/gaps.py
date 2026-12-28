"""The missing numbers of POINT.   nice PYTHON -B analysis/point-page/walk/gaps.py > analysis/point-page/walk/gaps.txt
Which numbers have no colours in the community's picture, no character in the community's transcript and no saved clip; the small and larger faces they touch; and the pause between the saved clips on either side, from their file names."""
import csv, sys, datetime as D, numpy as np; sys.path[:0] = ["analysis/point-source"]; from faces import load
known = np.isfinite(load()[:, 0]); miss = np.flatnonzero(~known.reshape(-1, 44).all(1)).tolist(); text = "".join(open("transcripts/point.txt").read().split()); rows = list(csv.DictReader(open("transcripts/twitter/point-positions.csv"))); saved = {int(r["position"]) for r in rows}
print("without colours in the picture", miss); print("without a character", [i for i, c in enumerate(text) if c == "-"]); print("from 2562 on without a saved clip", [n for n in range(2562, 5819) if n not in saved])
six, big = known[:256032].reshape(-1, 6).all(1), known[:256032].reshape(-1, 96).all(1); print("small faces with a lost colour", (~six).sum(), "; larger faces", (~big).sum())
for m in miss: a, b = m * 44, m * 44 + 43; print(f"   number {m}: small faces {a // 6 + 1} to {b // 6 + 1} ({b // 6 - a // 6 + 1}), larger faces {a // 96 + 1} to {b // 96 + 1}")
t = [(int(r["position"]), D.datetime.strptime("20" + r["file"][:12], "%Y%m%d%H%M%S")) for r in rows]; pair = [(a, b, (v - u).total_seconds()) for (a, u), (b, v) in zip(t, t[1:])]
print("pause between neighbours, seconds: 5, 50, 95%", np.percentile([s for a, b, s in pair if b - a == 1], [5, 50, 95]).tolist()); print("across the gaps:", [(a, b, s) for a, b, s in pair if b - a > 1])
print("clips whose first colour begins a small face: 1 in 3 (44 n is a multiple of 6 when n is one of 3); a larger face: 1 in 24")
X = load(); rng = [0] + [m + 1 for m in miss] + [5819]; print("how many colours are lost before each stretch, modulo 96, judged from the stretch alone: the start of the larger faces with 1 2 3 3 4 1 in every six and the largest step after every 16th small face")
for a, b in zip([0] + [m + 1 for m in miss], miss + [5819]):
    P = X[a * 44:b * 44]
    if len(P) < 96 * 8: continue
    best = []
    for s in range(96):
        Q = P[s:s + (len(P) - s) // 96 * 96].reshape(-1, 16, 6, 3); six = ((np.abs(Q[:, :, 2] - Q[:, :, 3]).max(2) <= 1) & (np.abs(Q[:, :, 0] - Q[:, :, 5]).max(2) <= 1)).mean(); m = Q[:, :, [0, 1, 2, 4]].mean(2); d = np.linalg.norm(np.diff(m.reshape(-1, 3), axis=0), axis=1); jump = np.median(d[15::16]) / np.median(np.r_[d[3::16], d[7::16], d[11::16]]); best.append(six * jump)
    k = int(np.argmax(best)); print(f"   numbers {a} to {b - 1}: larger faces begin at colour {k}; expected with 44 colours for every missing number {-a * 44 % 96}; score {best[k]:.2f}, the next {np.sort(best)[-2]:.2f}")
