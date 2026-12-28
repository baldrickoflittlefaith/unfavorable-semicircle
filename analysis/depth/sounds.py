"""Check E: group the clips' sounds. python3 -I sounds.py VIDEO CLIPS.npz OUT.npz   (11,025 Hz mono; needs ffmpeg)"""
import sys, subprocess, numpy as np
R = 11025; A = int(.16*R); M = int(.15*R); T = int(1.8*R); W = T + 2*M   # window: from 0.16 s after the picture start, 2.1 s long; template: its middle
raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", sys.argv[1], "-vn", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32); z = np.load(sys.argv[2]); st = (z["start"] * R / 30).astype(int); n = len(st)
a = np.r_[a, np.zeros(W, np.float32)]
X = np.stack([a[s + A:s + A + W] for s in st]); mid = X[:, M:M+T]
rms = np.sqrt((X[:, int(.14*R):int(1.74*R)]**2).mean(1)); quiet = rms < 30
print("clips", n, "| silent sound:", int(quiet.sum()), "| short pictures:", int(z["silent"].sum()), "| both", int((quiet & (z["silent"] == 1)).sum()), "| loudest silent %.1f, quietest other %.0f" % (rms[quiet].max(initial=0), rms[~quiet].min()))
print("silent but not short:", np.flatnonzero(quiet & (z["silent"] == 0)).tolist(), "| short but not silent:", np.flatnonzero(~quiet & (z["silent"] == 1)).tolist())
nf = 1 << int(np.ceil(np.log2(W + T)))
def energy(x):
    e = np.cumsum(np.c_[np.zeros(len(x)), x.astype(np.float64)**2], 1); return np.sqrt(np.maximum(e[:, T:T+2*M+1] - e[:, :2*M+1], 1)).astype(np.float32)
E2 = np.concatenate([energy(X[k:k+256]) for k in range(0, n, 256)])
def best(i, ys):
    F = np.conj(np.fft.rfft(mid[i], nf)); nt = np.linalg.norm(mid[i]); out = np.empty(len(ys)); lag = np.empty(len(ys), int)
    for k in range(0, len(ys), 256):
        y = ys[k:k+256]; c = np.fft.irfft(np.fft.rfft(X[y], nf, axis=1) * F, nf, axis=1)[:, :2*M+1] / (nt * E2[y])
        lag[k:k+256] = c.argmax(1) - M; out[k:k+256] = c.max(1)
    return out, lag
def group(limit):
    lab = np.full(n, -1); val = np.zeros(n); ref = []; left = np.flatnonzero(~quiet); near = []
    while len(left):
        r, l = best(left[0], left); hit = r >= limit; near += r[(r > .4) & (r < .97)].tolist()
        lab[left[hit]] = len(ref); val[left[hit]] = r[hit]; ref.append(left[0]); left = left[~hit]
    return lab, val, ref, near
for lim in (.8, .95, .9):
    lab, val, ref, near = group(lim); k = np.bincount(lab[lab >= 0])
    print(f"limit {lim}: different sounds", len(ref), "| used once:", int((k == 1).sum()), "| loosest member %.3f" % val[lab >= 0].min(), "| correlations between 0.4 and 0.97:", len(near), np.round(sorted(near)[:3] + sorted(near)[-3:], 2).tolist())
print("uses at 0.9, most to least:", sorted(k.tolist(), reverse=True)); print("first heard in clip:", [int(v) for v in ref])
C = np.array([best(i, np.array(ref))[0] for i in ref]); np.fill_diagonal(C, 0); print("most alike two different sounds: %.2f" % C.max())
np.savez_compressed(sys.argv[3], label=lab, ref=np.array(ref), corr=val, alike=C, quiet=quiet)
