"Shared: GOLDEN's and DUAL's frame colours, lit places, density, likeness. See CHECKS.txt."
import numpy as np
from scipy.ndimage import gaussian_filter
def golden(copy=False):
    if copy: from PIL import Image; return np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)
    return np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8)[:769*769*3].reshape(769, 769, 3).astype(int)
def lit(g): return (g.max(2) >= 200).astype(float)
def dens(w, sy=1.2, sx=4): return gaussian_filter(np.asarray(w, float), (sy, sx))
def cor(a, b):
    a = np.ravel(a) - np.mean(a); b = np.ravel(b) - np.mean(b); return float((a*b).sum()/np.sqrt(max((a*a).sum()*(b*b).sum(), 1e-12)))
