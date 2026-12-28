import numpy as np, math, subprocess, glob, os, sys
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
Q = np.asarray(Image.open(P + "/sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float)
N = 49342; T = np.arange(N); PIX = np.floor(T * 19 / 15 + .35).astype(int)   # picture pixel shown by each frame
def frames(name):
    """luma as (frames, 50, 50), decoded with ffmpeg, nothing converted"""
    f = glob.glob(P + {"lock": "/one-offs/first-channel/*LOCK-P5*", "relock": "/one-offs/second-channel/RELOCK*"}[name])[0]
    b = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "2", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 3750)[:, :2500].reshape(-1, 50, 50).astype(np.int16)
def p_z(z): return math.erfc(abs(z) / 2 ** .5)
def p_chi(x, k):   # Wilson-Hilferty, upper tail
    z = ((x / k) ** (1 / 3) - (1 - 2 / (9 * k))) / (2 / (9 * k)) ** .5; return .5 * math.erfc(z / 2 ** .5)
def p_pois(k, lam):  # chance of k or more
    if k == 0: return 1.
    s = 0.; t = math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1)); i = k
    while t > 1e-300 and (t > s * 1e-16 or i < lam): s += t; i += 1; t *= lam / i
    return min(s, 1.)
