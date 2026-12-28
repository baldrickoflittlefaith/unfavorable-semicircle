"""What could be missed: a piece of one picture is pasted into an unrelated one, and search A is run on it. Marks in CHECKS.txt.
nice PY -B analysis/shared-sources/planted.py PHOTOFOLDERS... > analysis/shared-sources/planted.txt"""
import sys; sys.path.insert(0, "analysis/shared-sources")
from lib import *
from search_a import items, SIDE, TOP, N, RAT, SQ
def lay(a0, B):
    "best score of a picture's six windows on one picture, as in search_a.py"
    w = B; d, m = views(w); bh, bw = m.shape; size = math.sqrt(bh * bw); fb = torch.fft.rfft2(d, (N, N)).conj(); fb2 = torch.fft.rfft2(d * d, (N, N)).conj(); fm = torch.fft.rfft2(m, (N, N)).conj(); p = fb.abs() ** 2; p[..., 1:-1] *= 2; PB = p / p.sum((1, 2), keepdim=True); eb = float((d * d).sum() / m.sum() / 5); top = (0.,)
    for wn, (y, x, p, q) in windows(a0):
        t = a0[:, y:y + p, x:x + q]; base = math.sqrt(p * q); D, M, G = [], [], []
        for r in RAT:
            for z in SQ:
                h2, w2 = round(p * size * r / base * z ** .5), round(q * size * r / base / z ** .5)
                if min(h2, w2) < 6 or math.sqrt(h2 * w2) < 14 or max(h2, w2) > TOP: continue
                d, m = views(resize(t, h2, w2))
                if m.sum() < 60: continue
                for u in range(8): dd, mm = turn(d, u), turn(m, u); D.append(Fn.pad(dd, (0, N - dd.shape[-1], 0, N - dd.shape[-2]))); M.append(Fn.pad(mm, (0, N - mm.shape[-1], 0, N - mm.shape[-2]))); G.append((r, z, u, *mm.shape))
        D, M = torch.stack(D), torch.stack(M); FD = torch.fft.rfft2(D); FE = torch.fft.rfft2(D * D); FM = torch.fft.rfft2(M); P = FD.abs() ** 2; P[..., 1:-1] *= 2; P /= P.sum((2, 3), keepdim=True).clamp_min(1e-9); area = M.sum((1, 2)); en = (D * D).sum((2, 3)); cov = torch.fft.irfft2((FM * fm).conj(), (N, N)); ok = cov >= .6 * area[:, None, None]; cc = N * N * (P * PB).sum((2, 3))
        for c in range(5):
            num, e1, e2 = (torch.fft.irfft2(q.conj(), (N, N)) for q in (FD[:, c] * fb[c], FE[:, c] * fm, FM * fb2[c])); r = torch.where(ok & (e1 > .3 * en[:, c, None, None]) & (e2 > .1 * eb * cov), num / (e1 * e2).clamp_min(1e-6).sqrt(), 0.); S = torch.atanh(r.abs().clamp_max(.9995)) * (cov / cc[:, c].clamp_min(1)[:, None, None] - 3).clamp_min(0).sqrt(); s, at = S.flatten().max(0)
            if s > top[0]: g, l = divmod(int(at), N * N); y1, x1 = l // N, l % N; top = (float(s), y1 - N * (y1 > bh), x1 - N * (x1 > bw), *G[g], wn)
    return top
if __name__ == "__main__":
    bar, near = map(float, open(H + "bars.txt").read().split()[:2]); I = [i for i in items() if i[3] == "ours" and i[5] == (1, 1) and i[4].shape[1] * i[4].shape[2] >= 128 ** 2 and min(i[4].shape[1:]) > 90]; r = np.random.default_rng(31); print(len(I), "pictures used; best control", bar, "; best of the 99% control pairs", near)
    print("piece | share of the area covered | tries | above the best control | above 99% of the control pairs | middle score")
    for mode in ("whole picture, smaller", "random part, half as wide and high"):
        for f in (1 / 2, 1 / 4, 1 / 8, 1 / 16):
            S = []
            for _ in range(40):
                while True:
                    i, j = r.integers(0, len(I), 2)
                    if I[i][2] != I[j][2] and "BRILL" not in I[i][2] + I[j][2] and "BRINE" not in I[i][2] + I[j][2] and {I[i][2], I[j][2]} not in ({"LOCK", "RELOCK"}, {"HARVEST", "DEPTH"}): break
                A, B = I[i][4].to(dev), I[j][4].to(dev).clone(); h, w = A.shape[1:]; y = x = 0; p, q = h, w
                if mode[0] == "r": p, q = h // 2, w // 2; y, x = int(r.integers(0, h - p + 1)), int(r.integers(0, w - q + 1))
                t = turn(A[:, y:y + p, x:x + q], int(r.integers(0, 8))); z = r.uniform(.9, 1.1); s = math.sqrt(f * B.shape[1] * B.shape[2] / (t.shape[1] * t.shape[2])); hh, ww = min(B.shape[1], round(t.shape[1] * s * z ** .5)), min(B.shape[2], round(t.shape[2] * s / z ** .5)); t = resize(t, hh, ww); y, x = int(r.integers(0, B.shape[1] - hh + 1)), int(r.integers(0, B.shape[2] - ww + 1)); B[:, y:y + hh, x:x + ww] = t
                S.append(lay(A, work(B, (1, 1), SIDE, TOP))[0])
            S = np.array(S); print(f"{mode} | {f:.3f} | {len(S)} | {(S > bar).mean():.0%} | {(S > near).mean():.0%} | {np.median(S):.2f}", flush=True)
