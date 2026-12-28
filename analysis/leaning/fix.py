"""The corrected array of BROTHER, and the whole set with it.   PY -B analysis/leaning/fix.py > analysis/leaning/fix.txt    (project folder)   Writes brother-exact.npy and clean-32768.npy (512 x 512 x 3, int16, -1 = never shown).
In other scripts:   import sys; sys.path.insert(0, "analysis/leaning"); from fix import load; Z = load()      in place of np.load("analysis/shared-sources/set.npz")"""
import numpy as np
HERE = "analysis/leaning/"; SET = "analysis/shared-sources/set.npz"
class Set(dict):
    files = property(lambda s: list(s))
def load(path=SET, brother="BROTHER"):
    Z = np.load(path); N = {brother: "brother-exact.npy", "CLEAN": "clean-32768.npy"}; return Set({k: np.load(HERE + N[k]) if k in N else Z[k] for k in Z.files})
def videos():
    "BROTHER 0 to 31, each with its repeated frames averaged, by first() of analysis/shared-sources/build.py"
    s = open("analysis/shared-sources/build.py").read(); d = {"np": np}; exec(s[s.index("def first"):s.index("def rgb")], d)
    return [d["first"](np.fromfile(f"viewer/composites/series/brother-{i}.rgb", np.uint8).reshape(-1, 3).astype(np.float32), 23, None) for i in range(32)]
if __name__ == "__main__":
    from PIL import Image
    V = videos(); q = lambda x: np.round(np.clip(x, 0, 255)).astype(np.int16); print("colours a video:", [len(v) for v in V], "together", sum(map(len, V)))
    old = np.load(SET)["BROTHER"]; lean = q(np.concatenate(V))[:512 * 512].reshape(512, 512, 3); print("set.npz is remade exactly:", bool((lean == old).all()))
    x = np.concatenate([v[1:] if i > 15 else v for i, v in enumerate(V)]); print("without the first colour of videos 16 to 31:", len(x)); a = q(x).reshape(512, 512, 3)
    same = (a == old).all((1, 2)); print("rows equal to set.npz: 0 to", int(np.argmin(same)) - 1, "| of all rows", int(same.sum()))
    e = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB"))[::2, ::2].astype(int); d = np.abs(np.clip(x.reshape(512, 512, 3) * 1.6, 0, 255).astype(np.uint8).astype(int) - e); print("against brother-exact.png, times 1.6: within 2 levels %.5f, largest difference %d" % ((d <= 2).mean(), d.max()))
    np.save(HERE + "brother-exact.npy", a); print("levels", a.min(), "to", a.max())
    d = {"np": np}; b = open("analysis/shared-sources/build.py").read(); exec(b[b.index("def place"):b.index("def first")], d); c = [d["place"](np.fromfile(f"viewer/composites/series/clean-{i}.rgb", np.uint8).reshape(-1, 3).astype(np.float32), 31, .35, 32768) for i in range(8)]; c = np.concatenate(c); c = np.where(np.isnan(c), -1, np.round(c)).astype(np.int16).reshape(512, 512, 3)
    print("CLEAN: rows equal to set.npz: 0 to", int(np.argmin((c == np.load(SET)["CLEAN"]).all((1, 2)))) - 1); np.save(HERE + "clean-32768.npy", c)
