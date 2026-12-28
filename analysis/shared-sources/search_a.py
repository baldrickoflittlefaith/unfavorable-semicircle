"""Search A: every picture and five windows of it on every other picture. Marks in CHECKS.txt.
nice PY -B analysis/shared-sources/search_a.py PHOTOFOLDERS... > analysis/shared-sources/search_a.txt   (PY needs PyTorch with a graphics card)   Writes search_a.tsv"""
import sys, time, os; sys.path.insert(0, "analysis/shared-sources")
from lib import *
SAME = bool(os.environ.get("SAME"))   # only parts of one video with each other
SIDE, TOP, N = 64, 110, 160; RAT = [.25 * 1.07 ** k for k in range(21)]; RAT[-1] = 1.; SQ = (.9, .95, 1., 1.05, 1.1)
def items():
    I = []
    for k, (a, v, st) in load().items():
        for tag, s in ([("closed up", (1, 1)), ("gaps open", st)] if st[0] != st[1] else [("", (1, 1))]): I.append((k, tag, v, "ours", a, s))
    for k, a in {**photos(sys.argv[1:]), **textures()}.items(): I.append((k, "", k, "control", wrap(a), (1, 1)))
    b = np.fromfile("viewer/composites/one-offs/bering.rgb", np.uint8).reshape(58, 277, 3); I.append(("BERING (tribute)", "", "BERING", "control", wrap(b), (1, 1))); return I
if __name__ == "__main__":
    I = items(); t0 = time.time(); TG = []
    for n, (k, tag, v, kind, a, s) in enumerate(I):
        w = work(a, s, SIDE, TOP); TG.append((n, "", w))
        if kind == "ours": TG.append((n, "shuffled", shuffled(w, n)))
    print(len(I), "things laid,", len(TG), "things laid upon", flush=True)
    B = []
    for n, sh, w in TG:
        d, m = views(w); hh, ww = m.shape; f = torch.fft.rfft2(d, (N, N)); p = f.abs() ** 2; p[..., 1:-1] *= 2; B.append((f.conj(), torch.fft.rfft2(d * d, (N, N)).conj(), torch.fft.rfft2(m, (N, N)).conj(), hh, ww, math.sqrt(hh * ww), p / p.sum((1, 2), keepdim=True), float((d * d).sum() / m.sum() / 5)))
    out = open(os.environ.get("OUT", H + ("search_a_same.tsv" if SAME else "search_a.tsv")), "w"); print("score likeness laid shape window upon shape2 kind view turn ratio squeeze row column height width covered upon_height upon_width".replace(" ", "\t"), file=out); maps = places = 0; full = I
    for ii, (k, tag, v, kind, a, s) in enumerate(I):
        if os.environ.get("ONLY") and k not in os.environ["ONLY"].split(","): continue   # trials
        a = a.to(dev); hh, ww = a.shape[1] * s[0], a.shape[2] * s[1]; big = min(1, 200 / math.sqrt(hh * ww)); a0 = resize(a, max(4, round(hh * big)), max(4, round(ww * big)))
        for wn, (y, x, p, q) in windows(a0):
            if wn != "whole" and math.sqrt(a.shape[1] * a.shape[2]) < 40: continue
            t = a0[:, y:y + p, x:x + q];
            for size in sorted({round(b[5], 2) for b in B}):
                L = [j for j, b in enumerate(B) if round(b[5], 2) == size and (SAME and kind == "ours" and TG[j][1] == "" and I[TG[j][0]][2] == v and I[TG[j][0]][0] != k and not {k, I[TG[j][0]][0]} & {"GOLDEN", "HARVEST"} or not SAME and I[TG[j][0]][2] != v and (kind == "ours" or (I[TG[j][0]][3] == "ours" and TG[j][1] == "")))]
                if not L: continue
                # the laid piece at every size and squeeze
                base = math.sqrt(p * q); D, M, G, SH = [], [], [], []
                for r in RAT:
                    for z in SQ:
                        h2, w2 = round(p * size * r / base * z ** .5), round(q * size * r / base / z ** .5)
                        if min(h2, w2) < 6 or math.sqrt(h2 * w2) < 14 or max(h2, w2) > TOP: continue
                        d, m = views(resize(t, h2, w2))
                        if m.sum() < 60: continue
                        for u in range(8):
                            dd, mm = turn(d, u), turn(m, u); D.append(Fn.pad(dd, (0, N - dd.shape[-1], 0, N - dd.shape[-2]))); M.append(Fn.pad(mm, (0, N - mm.shape[-1], 0, N - mm.shape[-2]))); G.append((r, z, u)); SH.append(mm.shape)
                if not G: continue
                D, M = torch.stack(D), torch.stack(M); FD = torch.fft.rfft2(D); FE = torch.fft.rfft2(D * D); FM = torch.fft.rfft2(M); P = FD.abs() ** 2; P[..., 1:-1] *= 2; P /= P.sum((2, 3), keepdim=True).clamp_min(1e-9); area = M.sum((1, 2)); en = (D * D).sum((2, 3)); del D
                for j in L:
                    fb, fb2, fm, bh, bw, _, PB, eb = B[j]; cov = torch.fft.irfft2((FM * fm).conj(), (N, N)); ok = cov >= .6 * area[:, None, None]; cc = N * N * (P * PB).sum((2, 3)); best = None
                    for c in range(5):
                        num = torch.fft.irfft2((FD[:, c] * fb[c]).conj(), (N, N)); e1 = torch.fft.irfft2((FE[:, c] * fm).conj(), (N, N)); e2 = torch.fft.irfft2((FM * fb2[c]).conj(), (N, N))
                        good = ok & (e1 > .3 * en[:, c, None, None]) & (e2 > .1 * eb * cov); r = torch.where(good, num / (e1 * e2).clamp_min(1e-6).sqrt(), 0.); S = torch.atanh(r.abs().clamp_max(.9995)) * (cov / cc[:, c].clamp_min(1)[:, None, None] - 3).clamp_min(0).sqrt()
                        w, at = S.flatten().max(0); maps += len(G); places += int(good.sum())
                        if best is None or w > best[0]: g, l = divmod(int(at), N * N); best = (float(w), float(r.flatten()[at]), c, g, l // N, l % N, float(cov.flatten()[at] / area[g]))
                    w, r, c, g, y1, x1, cv = best; y1 -= N * (y1 > bh); x1 -= N * (x1 > bw); n2, sh, _ = TG[j]; J = I[n2]
                    kk = "control" if kind == "control" or J[3] == "control" else sh or "real"
                    print("%.2f\t%.3f" % (w, r), k, tag, wn, J[0], J[1], kk, VIEW[c], TURN[G[g][2]], "%.3f" % G[g][0], G[g][1], y1, x1, *SH[g], "%.2f" % cv, bh, bw, sep="\t", file=out)
                del FD, FE, FM, P, M
        out.flush(); print(ii, k, tag, "%.0f s, %.3g maps, %.3g places" % (time.time() - t0, maps, places), "card %.1f GB" % (torch.cuda.max_memory_allocated() / 1e9), flush=True)
