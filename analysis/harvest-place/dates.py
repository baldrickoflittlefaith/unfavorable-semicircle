"""python dates.py : the white areas of the panel against every public scene up to 10 October 2016 (Microsoft Planetary Computer, open, no login). See CHECKS.txt."""
import json, re, sys, urllib.request, concurrent.futures as cf
from lib import *
p = np.loadtxt(HERE + "/best.txt"); k = 1 / np.cos(np.radians(53.9)); X, Y = merc(53.9, -73.3); mx, my = p[0] * k, p[1] * k; M = 200
cx, cy = X + p[4] * k, Y - p[5] * k; x0, y1 = cx - (315.5 + M) * mx, cy + (148 + M) * my; nx, ny = 631 + 2 * M, 296 + 2 * M; API = "https://planetarycomputer.microsoft.com/api/"
def get(u, d=None): return json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(d).encode() if d else None, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=90))
def scenes(col, a, b):
    r = []
    for y in range(a, b + 1): r += get(API + "stac/v1/search", dict(collections=[col], intersects=dict(type="Point", coordinates=[-73.128, 54.134]), datetime="%d-01-01/%s" % (y, "2016-10-10" if y == 2016 else "%d-12-31" % y), limit=400))["features"]
    return r
def cut(a):
    i, u = a; f = "%s/scenes/%s.bin" % (WORK, i)
    if not os.path.exists(f):
        e = dict(os.environ, GDAL_HTTP_TIMEOUT="60", GDAL_HTTP_MAX_RETRY="3", GDAL_NUM_THREADS="1")
        q = subprocess.run(["nice", "gdalwarp", "-q", "-overwrite", "-t_srs", "EPSG:3857", "-te", *map(str, (x0, y1 - ny * my, x0 + nx * mx, y1)), "-ts", str(nx), str(ny), "-r", "bilinear", "-ot", "Float32", "-of", "ENVI", "/vsicurl/" + u, f + ".t"], env=e, capture_output=True)
        if q.returncode: print(i, re.sub(r"\?\S+", "", q.stderr.decode())[-200:], file=sys.stderr); return i, None
        os.rename(f + ".t", f)
    return i, np.fromfile(f, np.float32).reshape(ny, nx)
if __name__ == "__main__":
    os.makedirs(WORK + "/scenes", exist_ok=True); L = []
    for col, band, a in (("landsat-c2-l2", "red", 1999), ("sentinel-2-l2a", "B04", 2015)):
        tok = get(API + "sas/v1/token/" + col)["token"]; L += [(f["id"], f["assets"][band]["href"] + "?" + tok) for f in scenes(col, a, 2016) if band in f["assets"]]
    A = N.gaussian_filter(panel()["white"], 4)[::4, ::4]; A = (A - A.mean()) / A.std(); g = np.random.default_rng(3); sh = []
    while len(sh) < 200:
        d = g.integers(-M, M + 1, 2)
        if np.hypot(*d) >= 40: sh.append(d)
    def at(b, dy, dx): c = b[M + dy:M + dy + 296, M + dx:M + dx + 631][::4, ::4]; return float((A * (c - c.mean())).mean() / (c.std() + 1e-9))
    R = []
    with cf.ThreadPoolExecutor(6) as ex:
        for i, b in ex.map(cut, L):
            if b is None: R.append((i, None)); continue
            miss = (b[M:-M, M:-M] == 0).mean()
            if miss > .2: R.append((i, None)); continue
            b = N.gaussian_filter(b, 4); R.append((i, max((at(b, y, x) for y in range(-6, 7, 3) for x in range(-6, 7, 3)), key=abs), max((at(b, *d) for d in sh), key=abs), miss))
    ok = [r for r in R if r[1] is not None]; ok.sort(key=lambda r: -abs(r[1])); print("%d scenes, %d usable; highest likeness at a wrong shift in any scene %.3f" % (len(R), len(ok), max(abs(r[2]) for r in ok)))
    for r in ok[:12]: print("  %s likeness %+.3f (highest wrong shift of the same scene %+.3f), empty share %.2f" % r)
