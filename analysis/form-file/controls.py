"""Our own examples, NOT evidence: a smooth lopsided egg stored in different ways, opened as 8-bit sound, coloured by the same equalizer, steady part removed (under 30 Hz), clipped, sent through AAC and cut at 15,300 Hz like FORM. Not stretched and put back.   python3 -B controls.py FORM2.npy EMPTYFOLDER OUT.png"""
import sys, subprocess, numpy as np
A = sys.argv; W, OUT = A[2], A[3]; sys.argv = [A[0], A[1], W]
from means import x, INV, r; from PIL import Image, ImageDraw
from numpy.fft import fft, ifft; import scipy.signal as ss
EQ = ifft(1 / fft(INV, 1 << 15)).real[:2048]; EQ /= EQ[0]
w = 512; Y, X = np.mgrid[0:w, 0:w].astype(float); d = np.hypot((X - 300) / (190 + 40 * (Y > 256)), (Y - 256) / 150); V = np.where(d < 1, np.sqrt(np.maximum(1 - d * d, 0)), 0); v = V[2::4, 2::4]     # 0 to 1; one dot = 4 x 4 points
def dxt1(P):
    c = np.stack([P * .9, P, P * .7], -1); q = np.stack([np.round(c[..., 0] * 31), np.round(c[..., 1] * 63), np.round(c[..., 2] * 31)], -1).astype(int); o = np.zeros((128, 128, 8), np.uint8)
    for i in range(128):
        for j in range(128):
            b = P[i * 4:i * 4 + 4, j * 4:j * 4 + 4]
            if b.max() == 0: o[i, j, 4:] = 255; continue
            hi, lo = (q[i * 4:i * 4 + 4, j * 4:j * 4 + 4].reshape(16, 3)[k] for k in (b.argmax(), b.argmin())); C = [int(h[0]) << 11 | int(h[1]) << 5 | int(h[2]) for h in (hi, lo)]; t = (b - b.min()) / max(b.max() - b.min(), 1e-9)
            ix = np.array([1, 3, 2, 0])[np.round(t * 3).astype(int)].ravel() if C[0] > C[1] else np.zeros(16, int); o[i, j] = np.frombuffer(np.array(C, "<u2").tobytes() + bytes(int(sum(int(ix[4 * a + k]) << 2 * k for k in range(4))) for a in range(4)), np.uint8)
    return o
B = lambda a: np.ascontiguousarray(a).view(np.uint8).reshape(128, 128, 8); one = np.ones_like(v)
types = {"DXT1 blocks": dxt1(V), "four half-floats (r, g, b, 1)": B(np.stack([v * .9, v, v * .7, one], -1).astype("<f2")), "one double": B(v.astype("<f8")[..., None]), "two floats (value, 1)": B(np.stack([v, one], -1).astype("<f4")), "8 plain bytes": np.repeat((v * 255).astype(np.uint8)[..., None], 8, 2)}
e = 27759405; ref = np.median(np.asarray(x[e - 131072 * 20 + 1024 * 110:e - 131072 * 20 + 1024 * 126], float).reshape(-1, 8), 0); rows = []
def show(Q): return np.hstack([np.pad(np.clip(Q.mean(2) * 127 + 128, 0, 255), 3, constant_values=255)] + [np.pad(np.clip(Q[:, :, k] * 90 + 128, 0, 255), 3, constant_values=255) for k in range(8)])
for n, b in types.items():
    s = np.tile(b.ravel(), 3).astype(float) - b.mean(); y = ss.lfilter(*ss.butter(2, 30, 'high', fs=44100), np.convolve(s, EQ)[:len(s)]); y = np.clip(y / y.std() * 20, -1, 1) if y.std() else y
    (y * .7 * 32767).astype("<i2").tofile(W + "/c.raw"); subprocess.run("ffmpeg -v error -y -f s16le -ar 44100 -ac 1 -i %s/c.raw -b:a 128k %s/c.m4a && ffmpeg -v error -y -i %s/c.m4a -f f32le -ac 1 -ar 44100 %s/d.raw" % (W, W, W, W), shell=True, check=True)
    z = np.fromfile(W + "/d.raw", "<f4") / .7; z = np.convolve(z, ss.firwin(201, 15300, fs=44100), "same"); k = max(range(-3000, 3000), key=lambda k: float(z[200000 + k:204000 + k] @ y[200000:204000])); Q = z[131072 + k:262144 + k].reshape(128, 128, 8); m = np.median(Q[:20].reshape(-1, 8), 0)
    rows.append(show(Q)); best = max((r(np.roll(m, j), ref), j) for j in range(8)) if m.std() > .01 else (0, 0); print("%-30s empty space: likeness to FORM 2's empty space %.3f (turned by %d)" % (n, *best), np.round(m, 2))
Q = np.asarray(x[e - 131072 * 34:e - 131072 * 33], float).reshape(128, 128, 8); rows.append(show(np.roll(Q.reshape(-1), 0).reshape(128, 128, 8)))
im = Image.new("L", (rows[0].shape[1], sum(q.shape[0] + 18 for q in rows)), 255); d = ImageDraw.Draw(im); yy = 0
for n, q in zip([t + "  (our example): mean of 8 samples, then each sample" for t in types] + ["FORM 2, picture 13 of 46"], rows): d.text((4, yy + 3), n, fill=0); im.paste(Image.fromarray(q.astype(np.uint8)), (0, yy + 18)); yy += q.shape[0] + 18
im.save(OUT)
