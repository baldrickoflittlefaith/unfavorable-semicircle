"""Shared tools. FORM2.npy is argv[1]. white(a, b): the sound from sample a to b with the equalizer undone (size from a noisy stretch, 200-220 s, least delay), cut at 14,900 Hz."""
import sys, numpy as np, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
x = np.load(sys.argv[1], mmap_mode="r")[0]; N = 8192; r = lambda u, v: float(np.corrcoef(np.ravel(u), np.ravel(v))[0, 1])
def inverse(a):
    f, p = ss.welch(a, 44100, nperseg=1024, nfft=N); lp = np.log(p); lp[f > 15000] = lp[np.flatnonzero(f <= 15000)[-1]]
    c = np.fft.ifft(np.concatenate([lp, lp[-2:0:-1]]) / 2).real; w = np.zeros(N); w[0] = 1; w[1:N // 2] = 2; w[N // 2] = 1; return np.fft.ifft(np.exp(-np.fft.fft(c * w))).real[:2048]
INV = inverse(np.asarray(x[200 * 44100:220 * 44100], float)); LP = ss.firwin(101, 14900, fs=44100)
def white(a, b, s=None): s = np.asarray(x[a - 4096:b + 200], float) if s is None else s; return ss.fftconvolve(ss.fftconvolve(s, INV)[:len(s)], LP, "same")[4096:4096 + b - a]
EC = 35977216; EB = 27759600; ED = int(880.51 * 44100) // 16 * 16
F = ImageFont.load_default(15); g = lambda P, z, lo=2, hi=98: np.kron(np.clip((P - np.percentile(P, lo)) / (np.percentile(P, hi) - np.percentile(P, lo)) * 255, 0, 255), np.ones(z)).astype(np.uint8)
def sheet(items, cols, fn, gap=24):
    h, w = items[0][1].shape[:2]; R = -(-len(items) // cols); im = Image.new("RGB", (cols * (w + 8) + 8, R * (h + gap) + 8), "white"); d = ImageDraw.Draw(im)
    for i, (t, p) in enumerate(items): q, c = divmod(i, cols); d.text((8 + c * (w + 8), 3 + q * (h + gap)), t, fill="black", font=F); im.paste(Image.fromarray(p).convert("RGB"), (8 + c * (w + 8), gap - 2 + q * (h + gap)))
    im.save(fn)
