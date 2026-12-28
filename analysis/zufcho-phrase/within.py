"""Part 3 of CHECKS.txt: does any piece of the phrase return within the phrase, at 1/2 to 2 times the speed, forwards or backwards?   python -B within.py FOLDER [control] > within.txt   (with the word control: only the control at the end)
The same is done with the two decoys (which hold no repeats). A place that overlaps the piece itself is not compared."""
from lib import *
S, clean = sources(); R = 22050; N = 1 << 16; SP = 2 ** np.arange(-1, 1 + 1e-9, .0022); f = torch.fft.rfftfreq(N, 1 / R, device=DEV); m = (f > LO) & (f < HI)
def wave(x, d):                                 # best normalised correlation of every piece of d seconds with the rest
    y = ss.resample(x, int(len(x) * R / SR)).astype("f4"); Y = torch.fft.rfft(torch.tensor(np.pad(y, (0, N - len(y))), device=DEV)); Y = whiten(Y, 200) * m; w = torch.fft.irfft(Y, N)[:len(y)]; Y = torch.fft.rfft(w, N); e = torch.nn.functional.pad((w.double() ** 2).cumsum(0), (1, 0)); W = w.cpu().numpy(); o = []
    for t in np.arange(0, len(y) / R - d, .05):
        p = W[int(t * R):int((t + d) * R)]
        if p.std() < .3 * W.std(): continue
        for rev in (0, 1):
            for i in range(0, len(SP), 128):
                q = [ss.resample(p[::-1] if rev else p, int(len(p) / s)) for s in SP[i:i + 128]]; L = torch.tensor([len(a) for a in q], device=DEV); T = torch.tensor(np.array([np.pad(a, (0, N - len(a))) for a in q]), device=DEV, dtype=torch.float32)
                r = torch.fft.irfft(Y * torch.fft.rfft(T).conj(), N)[:, :len(y)]; k = torch.arange(len(y), device=DEV)[None]; en = (e[(k + L[:, None]).clamp(max=len(y))] - e[:-1][None]).float(); r = r / en.clamp(min=1e-9).sqrt() / T.norm(dim=1, keepdim=True)
                bad = (k + L[:, None] > len(y)) | (en < .1 * L[:, None] * w.var()) | ((k + L[:, None] > t * R) & (k < (t + d) * R)); r[bad] = 0; v = r.abs().max(); j = int(r.abs().argmax()); o.append((float(v), round(t, 2), round(j % len(y) / R, 2), round(float(SP[i + j // len(y)]), 3), rev))
    return sorted(o, reverse=True)
def shape(x, d):
    F = Front(1.); X = torch.tensor(np.pad(x, (4410, 4410)), device=DEV); p = F.power(X); l = torch.log(p + 1e-5 * p.mean(1).max() + 1e-14); l = flat(l - l.mean(1, keepdim=True)); i0 = 4; i1 = int(np.log2(HI / F.f0) * PER); l = l[i0:i1]; n = l.shape[1]; h = F.h / SR; o = []; k = int(round(d / h))
    for a in range(4, n - k - 4, 2):
        T0 = l[:, a:a + k]
        if T0.norm() < .5 * l.norm() * (k / n) ** .5: continue
        for j in range(-18, 19):
            s = 2 ** (j / 18); m2 = max(3, int(round(k / s))); T = torch.nn.functional.interpolate(T0[None], size=m2, mode="linear", align_corners=False)[0]; z = torch.arange(len(T), device=DEV) - np.log2(s) * PER; g = z.floor().long(); c = (z - g)[:, None]; ok = (g >= 0) & (g + 1 < len(T)); T = (T[g.clamp(0, len(T) - 1)] * (1 - c) + T[(g + 1).clamp(0, len(T) - 1)] * c)[ok]; U = l[ok].unfold(1, m2, 1)
            for rev in (0, 1):
                t = T.flip(1) if rev else T; r = torch.einsum("bnk,bk->n", U, t) / U.pow(2).sum((0, 2)).sqrt() / t.norm(); q = torch.arange(len(r), device=DEV); r[(q + m2 > a) & (q < a + k)] = 0; v = float(r.max()); i = int(r.argmax()); o.append((v, round((a * h) - .1, 2), round(i * h - .1, 2), round(s, 3), rev))
    return sorted(o, reverse=True)
import sys
for d in (() if "control" in sys.argv else (.25, .5, .8)):
    for n, x in {**S, "undistorted sentence": clean}.items():
        w = wave(x, d); s = shape(x, d); print("piece %.2f s, %s: wave %.3f (piece at %.2f, place %.2f, speed %.3f, backwards %d) | shape %.3f (piece at %.2f, place %.2f, speed %.3f, backwards %d); times from the start of the phrase, %.2f s of the video" % (d, n, *w[0], *s[0], T0), flush=True)
# control: known sentences in which half a second was copied to another place BEFORE rumble, hiss, limit and Vorbis (clear.py), at normal speed and 1.1 times
import clear as C, subprocess as sp_; run = sp_.run; z = C.zufcho(); C.W = Path(sys.argv[1])
for text, v in C.CHOOSE:
    for s in (1., 1.1):
        w = run(["espeak-ng", "-v", v, "-s", "150", "-p", "20", "--stdout", text], capture_output=True).stdout; q = ff(["-i", "-", "-ar", str(SR)], 1, w)[0]; i = np.flatnonzero(np.abs(q) > .02 * np.abs(q).max()); q = ss.resample(q[i[0]:i[-1]], int(2.2 * SR)).astype("f4"); a = int(.1 * SR); p = fade(q[a:a + SR // 2]); p = speed(p, s) if s != 1 else p; b = int(1.5 * SR); q[b:b + len(p)] = p
        class O: stdout = run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-f", "wav", "-"], input=q.astype("<f4").tobytes(), capture_output=True).stdout
        C.subprocess.run = lambda a_, **k: O if a_[0] == "espeak-ng" else run(a_, **k); y = C.simulate("", "", z)[1].astype("f4"); C.subprocess.run = run
        y = fade(band(y, LO, HI)[int(T0 * SR):int(2.66 * SR)]); w_, w5 = wave(y, .25)[0], wave(y, .5)[0]; print("control, half a second copied, second time at %.1f times the speed: 0.25 s wave %.3f (%.2f, %.2f, x%.3f) | 0.50 s wave %.3f (%.2f, %.2f, x%.3f)" % (s, *w_[:4], *w5[:4]), flush=True)
