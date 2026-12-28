"What search B could miss: pieces copied into an unrelated picture. Marks in CHECKS.txt.   nice PY -B analysis/shared-sources/planted_b.py > analysis/shared-sources/planted_b.txt"
import sys; sys.path.insert(0, "analysis/shared-sources")
from search_b import *
P = {}
for r in csv.DictReader(open(H + "search_b.tsv"), delimiter="\t"):
    if r["kind"] != "real": k = (r["kind"], *(sorted((r["laid"], r["upon"])) if r["kind"] == "control" else (r["laid"], r["upon"]))); P[k] = max(P.get(k, 0), float(r["score"]))
v = sorted(P.values()); bar, near = v[-1], v[int(.99 * len(v))]; D = load(); K = [k for k in D if D[k][2] == (1, 1) and min(D[k][0].shape[1:]) >= 200 and k not in ("BRINE", "GOLDEN", "HARVEST", "RELOCK")]; rng = np.random.default_rng(41)
print(len(K), "pictures used; best control %.2f, 99%% of control pairs under %.2f" % (bar, near)); print("copied at | side of the piece | tries | above the best control | above 99% of controls | right place | middle score")
for ratio in (1., .5):
    for side in (200, 100, 50, 25):
        R = []
        for _ in range(40):
            while True:
                a, b = rng.choice(K, 2, replace=False)
                if D[a][1] != D[b][1] and {D[a][1], D[b][1]} != {"HARVEST", "DEPTH"} and min(D[a][0].shape[1:]) * ratio >= side and min(D[b][0].shape[1:]) >= side: break
            A, B = D[a][0].to(dev), D[b][0].to(dev).clone(); A = A if ratio == 1 else resize(A, round(A.shape[1] * ratio), round(A.shape[2] * ratio)); h, w = A.shape[1:]; bh, bw = B.shape[1:]
            # the piece lies where half of the smaller picture can cover the other
            y, x = int(rng.integers(0, h - side + 1)), int(rng.integers(0, w - side + 1)); Y, X = [int(np.clip(rng.integers(0, n - side + 1), 0, n - side)) for n in (bh, bw)]; B[:, Y:Y + side, X:X + side] = A[:, y:y + side, x:x + side]
            n = next(g for g in GOOD if g >= max(bh, bw) + max(h, w) + 1) if max(bh, bw) + max(h, w) < 2559 else 2560; f = white(plain(filled(A)), n) * white(plain(filled(B)), n).conj(); ov = lap(h, bh, n)[:, None] * lap(w, bw, n)[None]; ok = ov >= .5 * min(h * w, bh * bw); c = torch.fft.irfft2(f.conj(), (n, n)); c = torch.where(ok, c / ov.clamp_min(1).sqrt(), 0.); sd = ((c * c).sum((1, 2)) / ok.sum().clamp_min(1)).sqrt().clamp_min(1e-9); z = c.abs().amax((1, 2)) / sd; i = int(z.argmax()); j = int(c[i].abs().argmax()); R.append((float(z[i]), abs((j // n - (Y - y) + 5) % n - 5) <= 2 and abs((j % n - (X - x) + 5) % n - 5) <= 2))
        s = np.array([r[0] for r in R]); print(f"{ratio:g} | {side} | 40 | {(s > bar).mean():.0%} | {(s > near).mean():.0%} | {np.mean([r[1] for r in R]):.0%} | {np.median(s):.1f}", flush=True)
