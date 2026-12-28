"""Compare every pair of pictures: normalised cross-correlation of brightness and of edge energy (absolute score, so inversions count)
over scale, position, mirror and quarter turns. Usage: share.py GALLERY.npz OUT.tsv [NAME...]  (names limit one side)"""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
N = 192  # FFT side; the larger picture is reduced to at most 96 px


def resize(a, w, h): return np.stack([np.asarray(Image.fromarray(a[..., c]).resize((w, h), Image.BOX)) for c in range(a.shape[2])], -1)


def feats(im):
    im = im.astype(np.float32); y = im.mean(-1)
    e = np.zeros_like(y); e[:, 1:] += np.abs(np.diff(y, axis=1)); e[1:] += np.abs(np.diff(y, axis=0))
    return np.stack([y, np.sqrt(e), im[..., 0] - im[..., 1], im[..., 2] - y], -1).astype(np.float32)


def scaled(f, side):
    h, w = f.shape[:2]; s = side / max(h, w); return resize(f, max(6, round(w * s)), max(6, round(h * s)))


def flat(a):  # remove broad brightness trends so that only shapes count
    return np.stack([a[..., c] - blur(a[..., c], 8) for c in range(a.shape[2])], -1)


def orient(a):
    for k in range(4):
        r = np.rot90(a, k); yield (k, 0), r; yield (k, 1), r[:, ::-1]


if __name__ == "__main__":
    g = np.load(sys.argv[1]); names = list(g.files); only = sys.argv[3:]
    F = {n: feats(g[n]) for n in names}; big = {}
    for n in names:
        a = flat(scaled(F[n], 96)); pad = np.zeros((N, N, 4), np.float32); one = np.zeros((N, N), np.float32); pad[:a.shape[0], :a.shape[1]] = a; one[:a.shape[0], :a.shape[1]] = 1
        big[n] = np.fft.rfft2(pad, axes=(0, 1)), np.fft.rfft2(pad ** 2, axes=(0, 1)), np.fft.rfft2(one), a.shape
    rows = []; t0 = time.time()
    for n in names:  # template
        for side in (96, 82, 70, 60, 51, 43, 36):
            base = flat(scaled(F[n], side))
            if min(base.shape[:2]) < 12: continue
            for o, t in orient(base):
                m = np.zeros((N, N), np.float32); m[:t.shape[0], :t.shape[1]] = 1; tp = np.zeros((N, N, 4), np.float32); tp[:t.shape[0], :t.shape[1]] = t
                Mt, Tt, T2 = np.fft.rfft2(m).conj(), np.fft.rfft2(tp, axes=(0, 1)).conj(), np.fft.rfft2(tp ** 2, axes=(0, 1)).conj()
                for b in names:
                    if b == n or (only and n not in only and b not in only): continue
                    P, P2, M, sh = big[b]
                    # overlap may be partial: means are ~0 after detrending, so plain masked correlation is enough
                    num = np.fft.irfft2(P * Tt, (N, N), axes=(0, 1)); cnt = np.maximum(np.fft.irfft2(M * Mt, (N, N)).round(), 0)
                    den = np.sqrt(np.maximum(np.fft.irfft2(P2 * Mt[..., None], (N, N), axes=(0, 1)) * np.fft.irfft2(M[..., None] * T2, (N, N), axes=(0, 1)), 1e-3))
                    ok = cnt >= max(500, .6 * min(t.shape[0] * t.shape[1], sh[0] * sh[1]))
                    if not ok.any(): continue
                    r = np.abs(num / den) * ok[..., None]; z = np.arctanh(np.minimum(r, .999)) * np.sqrt(cnt)[..., None]
                    i = z.argmax(); y, x, c = np.unravel_index(i, z.shape)
                    rows.append((z.flat[i], r.flat[i], cnt[y, x], n, b, side, o, (y + 96) % N - 96, (x + 96) % N - 96, "grey edges r-g blue".split()[c]))
        print(n, round(time.time() - t0), flush=True)
    best = {}
    for r in rows:
        k = tuple(sorted(r[3:5]))
        if k not in best or r[0] > best[k][0]: best[k] = r
    v = sorted(best.values(), key=lambda r: -r[0]); z = np.array([r[0] for r in v]); med = np.median(z); sd = 1.48 * np.median(np.abs(z - med))
    with open(sys.argv[2], "w") as f:
        print(f"# {len(v)} pairs, {len(rows)} best-of-position comparisons; pair scores: median {med:.2f} spread {sd:.2f} max {z[0]:.2f}", file=f)
        print("score\tspreads_above_median\tr\tpixels\ttemplate\tpicture\ttemplate_side\trot90,mirror\ty\tx\tfeature", file=f)
        for r in v: print(f"{r[0]:.1f}\t{(r[0]-med)/sd:.1f}\t{r[1]:.3f}\t{r[2]:.0f}\t" + "\t".join(map(str, r[3:])), file=f)
