"""Leaning lines: every larger picture turned by 15 to 75 degrees, then scanned as in scan.py.   nice PY -B analysis/drawn-letters/tilt.py WORK > analysis/drawn-letters/tilt.txt   Letters under 8 pixels suffer from the turning."""
import sys; sys.path.insert(0, "analysis/drawn-letters")
from scan import *
lim = {}
for r in csv.DictReader(open(HERE + "surrogates.tsv"), delimiter="\t"): k = (r["picture"], int(r["reduced"]), int(r["window"])); lim[k] = max(lim.get(k, -99), float(r["both"]))
def tilt(T, deg):
    h, w = T.shape[1:]; t = np.deg2rad(deg); c, s = np.cos(t), np.sin(t); H, V = int(h * c + w * s) + 1, int(w * c + h * s) + 1; y, x = torch.meshgrid(torch.arange(H, device=dev) - H / 2, torch.arange(V, device=dev) - V / 2, indexing="ij"); a = (c * x - s * y + w / 2).round().long(); b = (s * x + c * y + h / 2).round().long(); m = (a >= 0) & (a < w) & (b >= 0) & (b < h); o = T[:, b.clamp(0, h - 1), a.clamp(0, w - 1)].clone(); o[:, ~m] = float("nan"); return o
def main():
    rng = torch.Generator(dev); rng.manual_seed(3); g = np.random.default_rng(6); FO = [ImageFont.truetype(p, 48) for p in fonts()]
    for n, (a, fam) in pictures(W).items():
        if min(a.shape[:2]) < 140 or n in ("GOLDEN, video", "HARVEST", "JALVINSACH, as posted", "GOLDEN, 2022 copy") or n.startswith("DUAL, p"): continue
        T = torch.from_numpy(a / 255).permute(2, 0, 1).to(dev); T = shrink(T[None], 2)[0] if a.size > 6e6 else T; f = fold(fam); res = []; hit = {8: 0, 14: 0}
        S = [scramble(T, rng, 1)[0] for _ in range(3)]
        for k in (1, 2, 4):
            L = {}; B = []
            for deg in (15, 30, 45, 60, 75, 105, 120, 135, 150, 165, 195, 210, 225, 240, 255, 285, 300, 315, 330, 345):
                q = lambda X: shrink(torch.rot90(tilt(X, deg % 90), deg // 90, (1, 2))[None], k)
                for X in S:
                    for wn, z in maps(q(X), f).items(): L[wn] = max(L.get(wn, -99), float(z[:, 0].min(0)[0].max()))
                for wn, z in maps(q(T), f).items(): z = z[:, 0].min(0)[0]; i = int(z.argmax()); B.append((float(z.max()), wn, deg, *[4 * k * v for v in divmod(i, z.shape[1])]))
            for wn in L:
                l = max(L[wn], lim.get((n, k, 4 * wn), -99)); b = max((v for v in B if v[1] == wn)); res.append((b[0] - l, k, 4 * wn, b[0], b[2], b[3], b[4])); L[wn] = l
            if k == 1:
                for cap in hit:
                    for _ in range(10):
                        t = draw(phrase(g)[:12], FO[g.integers(len(FO))], cap, 1.); D = int(np.hypot(*t.shape)) + 40; h, w = T.shape[1:]
                        if min(h, w) <= D: hit[cap] = -1; break
                        deg = int(g.choice([20, 40, 65])); y, x = int(g.integers(0, h - D)), int(g.integers(0, w - D)); im = np.asarray(Image.fromarray(np.pad(t, (((D - t.shape[0]) // 2,) * 2, ((D - t.shape[1]) // 2,) * 2))).rotate(-deg, Image.BILINEAR), np.float32); o = T[:, y:y + D, x:x + D].permute(1, 2, 0).cpu().numpy().copy(); blend(o, im[:D, :D], 0, 0, g, "replace", 1., (1, 1, 1), False, 1 if np.nanmean(o) < .5 else -1); O_ = torch.from_numpy(o).permute(2, 0, 1).to(dev)
                        hit[cap] += any(float(z[:, 0].min(0)[0].max()) > L[wn] for d in (15, 30, 45, 60, 75) for wn, z in maps(tilt(O_, d)[None], f).items() if wn in L)
        res.sort(reverse=True); print(f"{n:42s} above the copies: {sum(r[0] > 0 for r in res)} of {len(res)} | planted, leaning, found of 10 at 8 and 14 pixels: {hit[8]}, {hit[14]} | " + " | ".join("by %.2f: 1/%d window %d score %.2f turned %d, row %d column %d of the turned picture" % r for r in res[:2]), flush=True)
if __name__ == "__main__": main()
