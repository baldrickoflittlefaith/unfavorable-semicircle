"""Scans every picture for text-like places, and copies without text.   nice PY -B analysis/drawn-letters/scan.py WORK > analysis/drawn-letters/scan.txt      (writes scan.tsv, surrogates.tsv)"""
import csv, sys; sys.path.insert(0, "analysis/drawn-letters")
from net import *
W = sys.argv[1]; HERE = "analysis/drawn-letters/"; torch.set_grad_enabled(False); torch.cuda.set_per_process_memory_fraction(.45)
NETS = {}
def nets(f):
    if f not in NETS:
        NETS[f] = []
        for s in (1, 2): n = Net(); n.load_state_dict(torch.load(f"{W}/net-{s}-{f}.pt", map_location="cpu")); NETS[f].append(n.to(dev).eval())
    return NETS[f]
def turn(a, r): a = torch.rot90(a, r % 4, (-2, -1)); return a.flip(-1) if r > 3 else a           # r: quarter turns, then mirrored
def shrink(a, k):
    if k == 1: return a
    h, w = a.shape[-2] // k * k, a.shape[-1] // k * k; a = a[..., :h, :w]; m = torch.isfinite(a).float(); n = F.avg_pool2d(m, k); b = F.avg_pool2d(torch.nan_to_num(a), k) / n.clamp(min=1e-6); b[n < .1] = float("nan"); return b
def maps(a, f, wins=(8, 24)):
    "a: batch x 3 x h x w -> for each window (32 x 8 and 96 x 8 pixels) the means of the two networks, 2 x batch x rows x columns, one place every 4 pixels; the long window is left out in narrow pictures"
    h, w = a.shape[-2:]; H, V = max(48, -(-h // 8) * 8), max(48, -(-w // 8) * 8); a = F.pad(a, (0, V - w, 0, H - h), value=float("nan")); out = []
    for net in nets(f):
        z = []
        for y in range(0, H, 768):
            y0, y1 = max(0, y - 64), min(H, y + 768 + 64)
            with torch.autocast(dev, dtype=torch.bfloat16): q = net(inputs(a[:, :, y0:y1]))
            z.append(q[:, (y - y0) // 4:(min(H, y + 768) - y0) // 4].float())
        out.append(torch.cat(z, 1)[:, None])
    return {n: torch.stack([F.avg_pool2d(z, (2, n), 1)[:, 0] for z in out]) for n in wins if n == 8 or w >= 128}
def both(a, f):
    "the higher of the scans from two starting pixels, change 6: window -> (higher minimum of the two networks, its place in pixels, each network)"
    out = {}
    for d in (0, 2):
        for wn, z in maps(a[..., d:, d:], f).items(): out.setdefault(wn, []).append((d, z))
    return out
def scramble(a, rng, n, B=32):
    "copies with the phases of every 32 x 32 block replaced by random ones (the same for the three colours) and the block's own values put back by rank"
    m = torch.isfinite(a); x = torch.nan_to_num(a); h, w = x.shape[-2:]; H, V = -(-h // B) * B, -(-w // B) * B; x = F.pad(x[None], (0, V - w, 0, H - h), mode="replicate" if min(h, w) >= B else "constant")[0]; b = x.reshape(3, H // B, B, V // B, B).permute(1, 3, 0, 2, 4); S = torch.fft.rfft2(b); v = b.flatten(3).sort(-1)[0]; out = []
    for _ in range(n):
        N = torch.fft.rfft2(torch.randn((*b.shape[:2], 1, B, B), device=a.device, generator=rng)); y = torch.fft.irfft2(S.abs() * N / N.abs().clamp(min=1e-9), s=(B, B)); k = y.flatten(3).argsort(-1).argsort(-1); y = v.gather(-1, k).reshape(b.shape).permute(2, 0, 3, 1, 4).reshape(3, H, V)[:, :h, :w].clone(); y[~m] = float("nan"); out.append(y)
    return torch.stack(out)
def back(r, k, y, x, h, w, bh=8, bw=32):
    "corners (row, column) in the picture as it stands of the box found at y, x (in pixels of the turned, reduced picture)"
    y0, x0, y1, x1 = y * k, x * k, (y + bh) * k, (x + bw) * k; H, V = (h, w) if r % 2 == 0 else (w, h)
    if r > 3: x0, x1 = V - x1, V - x0
    for _ in range(r % 4): y0, x0, y1, x1, H, V = x0, H - y1, x1, H - y0, V, H        # undo one quarter turn
    return int(y0), int(x0), int(y1), int(x1)
def main():
    P = pictures(W); rng = torch.Generator(dev); rng.manual_seed(7); out = csv.writer(open(HERE + "scan.tsv", "w"), delimiter="\t"); out.writerow("picture reduced window position both net1 net2 row0 column0 row1 column1".split()); sg = csv.writer(open(HERE + "surrogates.tsv", "w"), delimiter="\t"); sg.writerow("picture reduced window copy net1 net2 both".split())
    for n, (a, fam) in P.items():
        f = fold(fam); T = torch.from_numpy(a / 255).permute(2, 0, 1).to(dev); h, w = T.shape[1:]; best = []
        for k in (1, 2, 4, 8):
            if min(h, w) // k < 24 and k > 1: continue
            for r in range(8):
                for wn, d, z in [(wn, d, z) for wn, v in both(shrink(turn(T, r)[None], k), f).items() for d, z in v]:
                    z = z[:, 0]; q = z.min(0)[0].clone()
                    for _ in range(5):
                        i = int(q.argmax()); y, x = divmod(i, q.shape[1])
                        if q[y, x] < -19: break
                        best.append((k, 4 * wn, r, float(q[y, x]), float(z[0, y, x]), float(z[1, y, x]), *back(r, k, y * 4 + d, x * 4 + d, h, w, 8, 4 * wn))); out.writerow([n, *["%.3f" % v if isinstance(v, float) else v for v in best[-1]]]); q[max(0, y - 2):y + 3, max(0, x - wn):x + wn + 1] = -20
            for j in range(20 if h * w < 1e5 else 10 if h * w < 4e5 else 5 if h * w < 2e6 else 1):
                s = scramble(T, rng, 1); m = {}
                for r in range(8):
                    for wn, z in [(wn, z) for wn, v in both(shrink(turn(s, r), k), f).items() for d, z in v]: m.setdefault(wn, []).append((float(z[0].max()), float(z[1].max()), float(z.min(0)[0].max())))
                for wn, v in m.items(): sg.writerow([n, k, 4 * wn, j, *["%.3f" % x for x in np.array(v).max(0)]])
            for wn in (32, 96):
                c = [v for v in best if v[0] == k and v[1] == wn]
                if c: t = max(c, key=lambda v: v[3]); print(f"{n:42s} 1/{k} window {wn} best {t[3]:6.2f} position {t[2]} rows {t[6]}-{t[8]} columns {t[7]}-{t[9]} | best of each position " + " ".join("%.1f" % max([v[3] for v in c if v[2] == r] or [-20]) for r in range(8)), flush=True)
if __name__ == "__main__": main()
