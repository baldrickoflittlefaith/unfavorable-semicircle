"""Sentinel-2 cloudless (EOX, public tiles), kept on disk. python tiles.py LAYER ZOOM LAT LON HALF_KM : fetches the square and writes one joined grey-and-colour file."""
import http.client, os, sys, time, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); WORK = ROOT + "/work/bring-place/"; R = 6378137.0; RES = lambda z: 2 * np.pi * R / 256 / 2 ** z
CON = []
def merc(lat, lon): return R * np.radians(lon), R * np.log(np.tan(np.pi / 4 + np.radians(lat) / 2))
def unmerc(x, y): return np.degrees(2 * np.arctan(np.exp(y / R)) - np.pi / 2), np.degrees(x / R)
def tile(layer, z, x, y):
    f = "%s/tiles/%s_%d_%d_%d.jpg" % (WORK, layer, z, y, x); os.makedirs(WORK + "/tiles", exist_ok=True)
    if not os.path.exists(f) or not os.path.getsize(f):
        for k in range(4):
            try:                                      # one connection, kept open
                if not CON: CON.append(http.client.HTTPSConnection("tiles.maps.eox.at", timeout=60))
                CON[0].request("GET", "/wmts/1.0.0/%s/default/g/%d/%d/%d.jpg" % (layer, z, y, x), headers={"User-Agent": "Mozilla/5.0"}); q = CON[0].getresponse(); b = q.read()
                if q.status == 200: break
                b = b""; time.sleep(5 * (k + 1))
            except Exception: CON.clear(); b = b""; time.sleep(5 * (k + 1))
        open(f, "wb").write(b); time.sleep(.02)
    try: return np.asarray(Image.open(f).convert("RGB"))
    except Exception: return np.zeros((256, 256, 3), np.uint8)
def square(layer, z, lat, lon, half):
    "RGB of the tiles that cover the square (half in ground metres); also the Mercator x and y of the outer corner of pixel 0, 0."
    r = RES(z); h = half / np.cos(np.radians(lat)); X, Y = merc(lat, lon); a, b = [int((v + np.pi * R) / r // 256) for v in (X - h, X + h)]; c, d = [int((np.pi * R - v) / r // 256) for v in (Y + h, Y - h)]
    im = np.zeros(((d - c + 1) * 256, (b - a + 1) * 256, 3), np.uint8)
    for y in range(c, d + 1):
        for x in range(a, b + 1): im[(y - c) * 256:(y - c + 1) * 256, (x - a) * 256:(x - a + 1) * 256] = tile(layer, z, x, y)
    return im, a * 256 * r - np.pi * R, np.pi * R - c * 256 * r
if __name__ == "__main__":
    l, z, la, lo, h = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:6]); im, x, y = square(l, z, la, lo, h * 1e3); np.savez(WORK + "/%s_%d_%g_%g.npz" % (l, z, la, lo), im=im, x=x, y=y); print(im.shape, x, y, "black share %.4f" % (im.max(2) == 0).mean())
