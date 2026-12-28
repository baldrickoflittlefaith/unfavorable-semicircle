"""Windows of the public height model Copernicus GLO-30, read over the network (no login). Kept in WORK/win."""
import os, subprocess, numpy as np
from PIL import Image
WORK = os.environ.get("GROUND_WORK", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "work", "harvest-ground"))
LAT, LON = 54.134, -73.120
ENV = dict(os.environ, GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif", GDAL_CACHEMAX="200", GDAL_HTTP_MAX_RETRY="5", GDAL_HTTP_RETRY_DELAY="2")
URL = "https://copernicus-dem-30m.s3.amazonaws.com"
def vrt():
    f = WORK + "/glo30.vrt"
    if os.path.exists(f): return f
    have = subprocess.run(["curl", "-s", URL + "/tileList.txt"], capture_output=True, text=True).stdout.split()
    want = {f"Copernicus_DSM_COG_10_N{a:02d}_00_W{o:03d}_00_DEM" for a in range(48, 60) for o in range(62, 86)}
    t = sorted(want & set(have)); print(len(t), "tiles of", len(want)); assert len(t) > 100
    L = WORK + "/tiles.txt"; open(L, "w").write("\n".join(f"/vsicurl/{URL}/{x}/{x}.tif" for x in t))
    subprocess.run(["gdalbuildvrt", "-q", "-input_file_list", L, f], check=True, env=ENV); return f
def window(lat, lon, res, n, tag):
    "n x n heights, north up, res metres, centred on lat, lon"
    os.makedirs(WORK + "/win", exist_ok=True); f = f"{WORK}/win/{tag}.tif"
    if not os.path.exists(f):
        h = res * n / 2
        subprocess.run(["gdalwarp", "-q", "-overwrite", "-t_srs", f"+proj=laea +lat_0={lat} +lon_0={lon} +datum=WGS84", "-te", *map(str, (-h, -h, h, h)), "-ts", str(n), str(n), "-r", "average" if res > 30 else "bilinear",
                        "-dstnodata", "-9999", "-ot", "Float32", "-of", "GTiff", "-wm", "200", vrt(), f + ".tmp"], check=True, env=ENV)
        os.replace(f + ".tmp", f)
    w = np.array(Image.open(f)); assert w.shape == (n, n) and w.dtype == np.float32; return w
def places(n, seed=1, km=500):
    "random land places within km of La Grande 4, random scales 5 to 500 m a level; windows of 128 x 128 levels"
    rng = np.random.default_rng(seed); out = []; k = 0
    while len(out) < n:
        k += 1; d = km * np.sqrt(rng.random()); a = rng.random() * 2 * np.pi; s = 5 * 100 ** rng.random()
        la = LAT + d * np.cos(a) / 111.2; lo = LON + d * np.sin(a) / 111.2 / np.cos(np.radians(la))
        w = window(round(la, 4), round(lo, 4), s, 128, f"p{seed}-{k}")
        if (w < -100).mean() > .02 or w.std() < 3: continue
        out.append((la, lo, s, np.where(w < -100, 0, w)))
    return out
if __name__ == "__main__":
    P = places(100); print(len(P), "windows; spread of heights", np.percentile([p[3].std() for p in P], [0, 25, 50, 75, 100]).round(1))
