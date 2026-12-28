"""Test W on the cleaned BRINE soundtracks, the separate events, and the neighbours 2.3022 s away.  python -B brine_find.py DIR"""
import sys; from lib import *; from scipy.signal import resample_poly
STEP = 101529/44100
S = torch.tensor(sounds(), device=D); pad = R//2; w4 = lambda x: band4k(torch.nn.functional.pad(x, (pad, pad)))[..., pad//2:-pad//2]
A = w4(S - S.mean(1, keepdim=True)); T = unit(torch.cat([A, A.flip(-1)])); L = A.shape[-1]; tops = []; bk = []
print("file | where the hum of the recording is heard, s | sounds at 0.8 or more (sound, start of its 2.08 s, score) | next best sound | best backwards")
for f in sorted(pathlib.Path(sys.argv[1]).glob("*.npy"), key=lambda p: int(p.name.split()[1].split("-")[0])):
    y = resample_poly(np.load(f), 160, 441).astype(np.float32); y = y[:len(y)//4*4]; x = torch.tensor(y, device=D); n = len(x); x = torch.nn.functional.pad(x, (0, (-n) % 8 ))[None]; z = band4k(x)
    v, i = wave_scores(T, z); v, i = v[:, 0].cpu().numpy(), i[:, 0].cpu().numpy()/4000; o = np.argsort(-v[:100]); bk.append(v[100:].max())
    # the hum: 130 to 150 Hz over the hiss next to it, per 0.1 s
    s = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, 1600)[::800] * np.hanning(1600), 4000, axis=1))**2; h = 10*np.log10(s[:, 62:78].mean(1)/np.median(s[:, 62:78].mean(1))); h = np.convolve(h, np.ones(5)/5, "same") > 6
    e = np.flatnonzero(np.diff(np.r_[0, h, 0])); runs = [(round(a/10, 1), round(b/10, 1)) for a, b in zip(e[::2], e[1::2]) if b-a >= 5]
    good = [(int(k)+1, round(float(i[k]), 3), round(float(v[k]), 3)) for k in o if v[k] >= .8]; k = o[len(good)]
    print(f.stem.split("-")[0], "|", runs, "|", good, "|", (int(k)+1, round(float(i[k]), 2), round(float(v[k]), 3)), "| %.3f" % v[100:].max())
    for s0, t0, sc in good:
        a = A[s0-1].cpu().numpy(); q = z[0].cpu().numpy(); b = int(round(t0*4000)); en = np.convolve(a**2, np.ones(400), "same"); k = en > .02*en.max(); ed = np.flatnonzero(np.diff(np.r_[0, k, 0])); r = []
        for p, u in zip(ed[::2], ed[1::2]):
            if u-p < 400: continue
            c = a[p:u]; lo = max(0, b+p-400); seg = q[lo:b+u+400]; g = np.correlate(seg, c, "valid") / np.linalg.norm(c) / np.sqrt(np.convolve(seg**2, np.ones(len(c)), "valid")+1e-12); m = g.argmax(); r.append(f"{p/4000:.2f}-{u/4000:.2f} s: {g[m]:.2f} at {(lo+m-b-p)/4:+.2f} ms")
        print("     sound", s0, "event by event:", "; ".join(r))
        for sgn in (-1, 1):
            c = []
            for d in range(-40, 41):
                p = b + int(round(sgn*STEP*4000)) + d
                if p < 0 or p + L > z.shape[1]: continue
                w = z[0, p:p+L]; c.append(((A @ w) / (A.norm(dim=1) * w.norm() + 1e-9)).cpu().numpy())
            if c: c = np.array(c).max(0); oo = np.argsort(-c)[:3]; print("       ", "before" if sgn < 0 else "after ", [(int(k)+1, round(float(c[k]), 2)) for k in oo])
print("best backwards in any file: %.3f" % max(bk))
