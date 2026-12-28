"""Known pictures treated like BREADTH's.   nice PYTHON -B analysis/breadth-source/controls.py WORK > analysis/breadth-source/controls.txt   (after pack.py and calc.py)   Leaves WORK/maps.npz: map 0 = BREADTH, 1 to 24 = BREADTH shifted, 25 to 48 = controls. "controls.py WORK 2": the second set of controls, maps2.npz"""
import sys, csv, json; sys.path.insert(0, "analysis/breadth-dither"); from levels import label, times, six, spoil, H0; import numpy as np; from PIL import Image
W = sys.argv[1]; L = list(csv.DictReader(open(W + "/list.tsv"), delimiter="\t")); A2 = len(sys.argv) > 2; rng = np.random.default_rng(1225 if A2 else 1224); P = [l for l in L if l["kind"] == "p" and not (A2 and l["group"] == "calculated")]
def load(l): return np.load(f"{W}/c/{l['number']}.npy")
def sized(a, how):
    h, w = a.shape[:2]
    if how == "as it is": return a
    n = {"1024 wide": (1024, round(h * 1024 / w)), "2048 wide": (2048, round(h * 2048 / w)), "squeezed": (1024, 128)}[how]; return np.asarray(Image.fromarray(a).resize(n, Image.LANCZOS))
def turn(a, f): return a[::-1 if f & 2 else 1, ::-1 if f & 1 else 1]
if __name__ == "__main__":
    L0 = np.load("analysis/breadth-dither/red-levels.npy"); M = [L0]; S = []; TAG = "2" if A2 else ""; old = np.load(W + "/maps.npz")["M"] if A2 else None
    for _ in range(24): dx, dy = int(rng.integers(64, 961)), int(rng.integers(0, 128)); S.append((dy, dx)); M.append(np.roll(L0, (dy, dx), (0, 1)))
    M = list(old[:25]) if A2 else M; T = []; tried = no = 0; how = ["as it is", "1024 wide", "2048 wide", "squeezed"]
    while len(T) < 24:
        l = P[rng.integers(len(P))]; k = how[len(T) % 4]; a = load(l); k = "as it is" if A2 and k == "1024 wide" and a.shape[1] == 1024 else k; a = sized(a, k); h, w = a.shape[:2]
        if h < 128 or w < 1024 or h > 4096: no += 1; continue
        tried += 1; y, x, f, c = int(rng.integers(h - 127)), int(rng.integers(w - 1023)), int(rng.integers(4)), int(rng.integers(4)); s = turn(a[y:y + 128, x:x + 1024], f).astype(float); X = np.concatenate([s, s @ np.array([[.299], [.587], [.114]])], 2); v = X[..., c]; med = np.median(v)
        if med < 2: continue
        red = np.floor(v * rng.uniform(.7, 1.6) / med); o = X[..., 3]; p = np.stack([red, np.clip(60 + o * .35, 0, 255), np.clip(130 + o * .4, 0, 255)], 2); n = int(rng.choice([6, 8, 10])); H = spoil(six(times(np.rint(p), n)), rng); Q = label(H, 2)
        if (Q == 0).mean() < .05 or (Q == 2).mean() < .05: continue
        T.append(dict(candidate=l["number"], group=l["group"], name=l["name"], size=k, row=y, column=x, way=f, channel=c, passes=n, zero=round(float((Q == 0).mean()), 3), one=round(float((Q == 2).mean()), 3))); M.append(Q)
    np.savez(W + f"/maps{TAG}.npz", M=np.array(M, np.uint8)); json.dump(T, open(W + f"/truth{TAG}.json", "w")); print("shifts (rows, columns):", S); print(f"controls: {tried} strips drawn that are large enough ({no} pictures too small), {len(T)} gave 5% of both kinds of area"); [print(i + 25, *t.values(), sep=" | ") for i, t in enumerate(T)]
