"""Search B: fine detail at full size, simple pixel ratios. Marks in CHECKS.txt.
nice PY -B analysis/shared-sources/search_b.py PHOTOFOLDERS... > analysis/shared-sources/search_b.txt   Writes search_b.tsv. SAME=1: only parts of one video with each other (search_b_same.tsv)."""
import sys, time, os; sys.path.insert(0, "analysis/shared-sources")
from lib import *
from search_a import items
RAT = (1 / 4, 1 / 3, 1 / 2, 2 / 3, 3 / 4, 1.); SAME = bool(os.environ.get("SAME")); GOOD = [96, 128, 160, 192, 256, 320, 384, 480, 512, 640, 768, 960, 1024, 1280, 1536, 1920, 2048, 2560]
def filled(a):
    m = a[3:]; n = blur(m, 1.); f = torch.where(m > 0, a[:3], blur(a[:3] * m, 1.) / n.clamp_min(1e-3) * (n > .05)); return torch.cat([f, torch.maximum(m, (n > .05).float())])
def plain(a):
    c = a[:3]; m = a[3]; y = (c * torch.tensor([.299, .587, .114], device=dev)[:, None, None]).sum(0); e = torch.zeros_like(y); e[:, 1:] += (y[:, 1:] - y[:, :-1]).abs(); e[1:] += (y[1:] - y[:-1]).abs()
    v = torch.stack([y, c[0], c[1], c[2], e.sqrt()]); return (v - (v * m).sum((1, 2), keepdim=True) / m.sum().clamp_min(1)) * m
_r = {}
def white(v, n):
    "soft edges, every fineness counted equally, rolled off near the finest"
    if n not in _r:
        y = torch.fft.fftfreq(n, device=dev)[:, None]; x = torch.fft.rfftfreq(n, device=dev)[None]; r = torch.hypot(y, x); _r[n] = torch.exp(-(r / .18) ** 2) * (r > .01)
    h, w = v.shape[-2:]; e = lambda k: (torch.minimum(torch.arange(1., k + 1), torch.arange(float(k), 0, -1)) / max(2, k * .06)).clamp_max(1).to(dev)
    f = torch.fft.rfft2(v * e(h)[:, None] * e(w), (n, n)); p = f.abs() ** 2; k = 13 if n >= 256 else 5; s = Fn.avg_pool2d(Fn.pad(torch.cat([p[..., -(k // 2):, :], p, p[..., :k // 2, :]], -2)[None], (k // 2, k // 2, 0, 0), mode="reflect"), k, 1)[0].sqrt()
    return f / torch.maximum(s, 1e-3 * s.amax((1, 2), keepdim=True)).clamp_min(1e-9) * _r[n]
def lap(p, q, n): d = torch.arange(n, device=dev); d = torch.where(d >= q, d - n, d); return (torch.minimum(torch.tensor(q, device=dev), d + p) - d.clamp_min(0)).clamp_min(0).float()
if __name__ == "__main__":
    torch.cuda.set_per_process_memory_fraction(3.8e9 / torch.cuda.get_device_properties(0).total_memory)
    I = items(); t0 = time.time(); TG = []
    for n, (k, tag, v, kind, a, s) in enumerate(I):
        q = filled(a.to(dev)); q = q.repeat_interleave(s[0], 1).repeat_interleave(s[1], 2)
        TG.append((n, "", q.cpu()))
        if kind == "ours" and not SAME: TG.append((n, "shuffled", shuffled(q, n).cpu()))
    whole = {i[2] for i in I if i[0] in ("GOLDEN", "HARVEST")}; out = open(H + ("search_b_same.tsv" if SAME else "search_b.tsv"), "w"); print("score laid shape upon shape2 kind view turn ratio row column height width upon_height upon_width sign".replace(" ", "\t"), file=out); maps = places = 0
    for ii, (k, tag, v, kind, a, s) in enumerate(I):
        a = next(t for n, sh, t in TG if n == ii and sh == "").to(dev)
        for ratio in RAT:
            h2, w2 = round(a.shape[1] * ratio), round(a.shape[2] * ratio)
            if min(h2, w2) < 14 or h2 * w2 < 400: continue
            t = plain(a if ratio == 1 else resize(a, h2, w2)); C = {}
            for n2, sh, b in TG:
                J = I[n2]
                if SAME:
                    if J[2] != v or k in ("GOLDEN", "HARVEST") or J[0] in ("GOLDEN", "HARVEST") or J[0] == k or kind != "ours": continue
                elif J[2] == v or (kind == "control" and (J[3] == "control" or sh)): continue
                bh, bw = b.shape[1:]
                if min(bh, bw) < 14: continue
                n = next(g for g in GOOD if g >= max(bh, bw) + max(h2, w2) * .5 + 1) if max(bh, bw) + max(h2, w2) * .5 < 2559 else 2560
                make = lambda us: torch.cat([white(turn(t, u), n) for u in us])
                if n <= 768 and n not in C: C[n] = [make(range(4)), make(range(4, 8))]
                fb = white(plain(b.to(dev)), n).conj(); best = None
                for part in (0, 1):
                    FA = C[n][part] if n in C else make(range(4 * part, 4 * part + 4))
                    for g in range(4):
                        ha, wa = (h2, w2) if g % 2 == 0 else (w2, h2); ov = lap(ha, bh, n)[:, None] * lap(wa, bw, n)[None]; ok = ov >= .5 * min(ha * wa, bh * bw)
                        c = torch.fft.irfft2((FA[g * 5:g * 5 + 5] * fb).conj(), (n, n)); c = torch.where(ok, c / ov.clamp_min(1).sqrt(), 0.); sd = ((c * c).sum((1, 2)) / ok.sum().clamp_min(1)).sqrt(); z = c.abs().amax((1, 2)) / sd.clamp_min(1e-9); maps += 5; places += 5 * int(ok.sum()); w, i = z.max(0)
                        if best is None or w > best[0]: j = int(c[i].abs().argmax()); best = (float(w), int(i), part * 4 + g, j // n, j % n, ha, wa, float(c[i].flatten()[j]))
                w, c, u, y, x, ha, wa, sg = best; y -= n * (y >= bh); x -= n * (x >= bw); kk = "control" if kind == "control" or J[3] == "control" else sh or "real"
                print("%.2f" % w, k, tag, J[0], J[1], kk, VIEW[c], TURN[u], "%.3f" % ratio, y, x, ha, wa, bh, bw, "+" if sg > 0 else "-", sep="\t", file=out)
        out.flush(); print(ii, k, tag, "%.0f s, %.3g maps, %.3g places" % (time.time() - t0, maps, places), "card %.1f GB" % (torch.cuda.max_memory_allocated() / 1e9), flush=True)
