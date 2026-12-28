"""python wide.py light|water NAME : area B, 50 to 70 N (water) or 65 N (light), 60 to 120 W. "m a pixel" is still ground at 54 N; at 65 N the ground is 28% smaller. Writes fits/wide-NAME-MAP.npy."""
from pictures import *; from search import *; import subprocess
from numpy.lib.format import open_memmap
def wide_water():
    r = 100.; x0, y1 = merc(70, -120)[0], merc(70, 0)[1]; x1, y0 = merc(50, -60); W, H = int((x1 - x0) / r), int((y1 - y0) / r); f = WORK + "/water_B.bin"; import glob
    if not os.path.exists(f):
        v = WORK + "/water_B.vrt"; subprocess.run(["gdalbuildvrt", "-q", v] + glob.glob(WORK + "/jrc/*.tif") + glob.glob(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/work/harvest-place/jrc/*.tif"), check=True)
        subprocess.run(["gdalwarp", "-q", "-overwrite", "-wm", "500", "-ot", "Byte", "-t_srs", "EPSG:3857", "-te", *map(str, (x0, y1 - H * r, x0 + W * r, y1)), "-ts", str(W), str(H), "-r", "near", "-srcnodata", "None", "-of", "ENVI", v, f], check=True)
    g = WORK + "/water_B%d.npy"; k = 0; a = np.memmap(f, np.uint8, "r", shape=(H, W)); L = []
    while True:
        if not os.path.exists(g % k):
            o = open_memmap(g % k, "w+", np.uint8, (H >> k, W >> k)); p = a if k == 0 else L[-1]
            for i in range(0, H >> k, 512): b = np.array(p[i:i + 512]) if k == 0 else np.array(p[2 * i:min(2 * i + 1024, (H >> k) * 2), :(W >> k) * 2]).astype(np.uint16); o[i:i + 512] = (((b >= 50) & (b <= 100)) * 255) if k == 0 else ((b[::2, ::2] + b[1::2, ::2] + b[::2, 1::2] + b[1::2, 1::2]) // 4)
            o.flush(); del o
        L.append(np.load(g % k, mmap_mode="r")); k += 1
        if min(L[-1].shape) < 1200: break
    m = Map.__new__(Map); m.x0, m.y0, m.r, m.lev = x0, y1, r, L; return m
def wide_light(): d = np.load(WORK + "/light_B.npz"); return Map(d["a"], float(d["x"]), float(d["y"]), RES(9))
if __name__ == "__main__":
    k, n = sys.argv[1:3]; mp = wide_light() if k == "light" else wide_water(); (x0, y0), (x1, y1) = merc(50, -120), merc(65 if k == "light" else 70, -60)
    if n.startswith("moved"): from made import moved, MASK; a, m = moved(int(n[5:])), MASK
    else: a, m = load()[n]
    r = search(Picture(a, m, 1.5, 6), mp, (x0 + x1) / 2, (y0 + y1) / 2, ((x1 - x0) / 2, (y1 - y0) / 2), scales(120 if k == "light" else 90, 250), say=True, sub=25000.); np.save(WORK + "/fits/wide-%s-%s.npy" % (n, k), r)
