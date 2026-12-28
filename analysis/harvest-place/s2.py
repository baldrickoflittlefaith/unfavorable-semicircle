"""Sentinel-2 cloudless (EOX, public tiles) round a point. picture(lat, lon, half-size in ground metres, zoom) -> RGB array, Web Mercator, middle = the point."""
import io, time, urllib.request
from PIL import Image
from lib import *
def tile(z, x, y, layer="s2cloudless-2020_3857"):
    f = "%s/tiles/%s_%d_%d_%d.jpg" % (WORK, layer, z, y, x); os.makedirs(WORK + "/tiles", exist_ok=True)
    if not os.path.exists(f) or not os.path.getsize(f):
        q = urllib.request.Request("https://tiles.maps.eox.at/wmts/1.0.0/%s/default/g/%d/%d/%d.jpg" % (layer, z, y, x), headers={"User-Agent": "Mozilla/5.0"}); open(f, "wb").write(urllib.request.urlopen(q, timeout=60).read()); time.sleep(.15)
    return np.asarray(Image.open(f).convert("RGB"))
def view(lat, lon, half, z, layer="s2cloudless-2020_3857"):
    r = 2 * np.pi * R / 256 / 2 ** z; h = int(half / np.cos(np.radians(lat)) / r); X, Y = merc(lat, lon); px, py = (X + np.pi * R) / r, (np.pi * R - Y) / r
    x0, x1, y0, y1 = [int(v // 256) for v in (px - h, px + h, py - h, py + h)]
    im = np.concatenate([np.concatenate([tile(z, x, y, layer) for x in range(x0, x1 + 1)], 1) for y in range(y0, y1 + 1)], 0); a, b = int(round(py)) - h - y0 * 256, int(round(px)) - h - x0 * 256
    return im[a:a + 2 * h, b:b + 2 * h], r * np.cos(np.radians(lat))
