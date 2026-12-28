"""Shared by the scripts here. Run everything from the project folder with python3 -I."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = P + "/analysis/widths-and-delock"; DATA = HERE + "/data"; ONE = P + "/viewer/composites/one-offs"
ARCH = P + "/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
LIVE = P + "/sources/web-finds/third-channel-live/AZO 0 - gZ5qUx1h9m8.mp4"


def rgb(name):
    """The project's own one-colour-per-frame file."""
    return np.fromfile(name if "/" in name else f"{ONE}/{name}.rgb", np.uint8).reshape(-1, 3).astype(np.float32)


def raw601(src, name, w=50, h=50):
    """Mean Y, U, V of every frame, read before any colour conversion, then turned to RGB by the BT.601 rule. Some of YouTube's
    copies are labelled BT.709 though the colours were stored by the 601 rule; following the label tints them. Kept in data/."""
    out = f"{DATA}/{name}.yuv.npy"
    if not os.path.exists(out):
        n = w * h * 3 // 2; p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); L = []
        while b := p.stdout.read(n * 4096):
            a = np.frombuffer(b, np.uint8).reshape(-1, n); L.append(np.stack([a[:, :w * h].mean(1), a[:, w * h:w * h * 5 // 4].mean(1), a[:, w * h * 5 // 4:].mean(1)], 1).astype(np.float16))
        assert p.wait() == 0; np.save(out, np.concatenate(L))
    y, u, v = np.load(out).astype(np.float32).T; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1)


def undo_rate(a, f=25, g=30):
    """One colour per original frame, for a video made at f frames a second and saved at g. Returns colours, the share of the
    supposed repeats that do change colour, and the share of all other steps that change."""
    n = len(a); d = np.abs(np.diff(a, axis=0)).max(1) > 6; best = None
    for ph in np.arange(0, 1, 1 / (2 * f)):
        s = np.floor(np.arange(n) * f / g + ph + 1e-9).astype(int); rep = np.diff(s) == 0; w = d[rep].mean()
        if best is None or w < best[0]: best = (w, d[~rep].mean(), s - s[0])
    s = best[2]; m = s[-1] + 1; c = np.bincount(s, minlength=m); return np.stack([np.bincount(s, a[:, k], m) / c for k in range(3)], 1).astype(np.float32), float(best[0]), float(best[1])


def autocorr(y, longest):
    """Likeness of the colours to themselves at every shift 0..longest (mean of the channels, corrected for overlap)."""
    y = np.asarray(y, np.float64); y = y[:, y.std(0) > 2]; y = y - y.mean(0); n = len(y); m = 1 << int(n + longest).bit_length()
    a = sum(np.fft.irfft(np.abs(np.fft.rfft(y[:, c], m)) ** 2, m)[:longest + 1] / (y[:, c] ** 2).sum() for c in range(y.shape[1]))
    return a / y.shape[1] * n / np.arange(n, n - longest - 1, -1)
