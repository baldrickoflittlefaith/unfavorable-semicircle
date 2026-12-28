"""Shared parts: the panel's two maps, the water map, the gradient field."""
import os, subprocess, sys, numpy as np
from scipy import ndimage as N
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
WORK = os.environ.get("PLACE_WORK", os.path.join(ROOT, "work", "harvest-place"))
R = 6378137.0
def merc(lat, lon): return R * np.radians(lon), R * np.log(np.tan(np.pi / 4 + np.radians(lat) / 2))
def unmerc(x, y): return np.degrees(2 * np.arctan(np.exp(y / R)) - np.pi / 2), np.degrees(x / R)
def picture():
    raw = np.fromfile(ROOT + "/viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3)
    return raw[:, [c for c in range(750) if c % 15 != 8]]
def panel():
    p = picture()[330:626, 0:631].astype(np.float32)
    return dict(white=p[..., 2] / 255, black=(p.max(2) < 30).astype(np.float32))
def field(a):
    gy, gx = np.gradient(a); g = gx + 1j * gy; return (g * g / np.maximum(np.abs(g), 1e-9)).astype(np.complex64)
def water(cx, cy, half, res, tag):
    "Share of water, Web Mercator square round cx, cy; res in Mercator metres."
    f = "%s/cells/%s.bin" % (WORK, tag); os.makedirs(os.path.dirname(f), exist_ok=True); n = int(round(2 * half / res))
    if not os.path.exists(f):
        src = [WORK + "/jrc/occurrence_%dW_60Nv1_4_2021.tif" % w for w in (70, 80, 90, 100, 110, 120)]; vrt = WORK + "/water.vrt"
        if not os.path.exists(vrt): subprocess.run(["gdalbuildvrt", "-q", vrt] + src, check=True)
        subprocess.run(["gdalwarp", "-q", "-overwrite", "-t_srs", "EPSG:3857", "-te", *map(str, (cx - half, cy - half, cx + half, cy + half)), "-ts", str(n), str(n), "-r", "near", "-srcnodata", "None", "-of", "ENVI", vrt, f + ".tmp"], check=True)
        a = np.fromfile(f + ".tmp", np.uint8); ((a >= 50) & (a <= 100)).astype(np.uint8).tofile(f); os.remove(f + ".tmp")
    return np.fromfile(f, np.uint8).reshape(n, n)
