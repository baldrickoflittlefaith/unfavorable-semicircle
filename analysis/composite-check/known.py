"""Part D of CHECKS.txt. OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/known.py > analysis/composite-check/known.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
from resized import layouts
V = dict(LOCK=rgb("one-offs/lock.rgb"), PORT=rgb("one-offs/port.rgb"), GOLDEN=rgb("one-offs/golden.rgb"), GEN=rgb("one-offs/gen.rgb"), BROTHER=rgb("series/brother-*.rgb"), RAPID=rgb("one-offs/rapid.rgb"))
def lay(x, w, start=0):
    r = int((len(x) - start) // w); i = (start + np.round(np.arange(r) * w)[:, None] + np.arange(int(w))).astype(int); return x[np.minimum(i, len(x) - 1)]
PORT = V["PORT"][undo(V["PORT"], 25)]; GEN = V["GEN"][undo(V["GEN"], 25)]; W = dict(LOCK=197.36, PORT=332, GOLDEN=769, GEN=240, BROTHER=668)
clean = dict(LOCK=lay(V["LOCK"], 197.36), PORT=lay(PORT, 332), GOLDEN=lay(V["GOLDEN"], 769), GEN=lay(GEN, 240), BROTHER=lay(V["BROTHER"], 668))
g = clean["GOLDEN"]; b = V["BROTHER"]
bad = dict(LOCK=clean["LOCK"][..., [2, 1, 0]], PORT=clean["PORT"][:, ::-1][..., [0, 2, 1]], GOLDEN=g[:len(g) * 7 // 8][::-1, ::-1], GEN=lay(GEN, 240, 37)[..., [1, 2, 0]], BROTHER=255 - lay(b[np.arange(len(b)) % 50 != 49], 668))
print("D1"); P, ok = pic(D + "FOND_composite.full.png"); F = rgb("series/fond-*.rgb"); i = np.concatenate([k * 42751 + np.round(np.arange(5700) * 7.5 + 3).astype(int) for k in range(8)]); say(analyse(P, ok, F[i], "FOND_composite.full.png")[0])
WS = dict(LOCK=197, PORT=332, GOLDEN=769, GEN=240, BROTHER=668); ref = dict(LOCK=V["LOCK"], PORT=PORT, GOLDEN=V["GOLDEN"], GEN=GEN, BROTHER=b)
for t, S in (("D2, with a fault", bad), ("D3, without", clean)):
    print("\n\n" + t)
    for n, P in S.items():
        say(analyse(P, np.ones(P.shape[:2], bool), ref[n], n)[0]); im = Image.fromarray(P.round().astype(np.uint8)); q = np.asarray(im.resize((500, round(500 * P.shape[0] / P.shape[1])), Image.LANCZOS)).astype(np.float32); print("   at 500 wide:", layouts(q, ref[n], WS[n]))
P = lay(V["RAPID"], 500)[..., [2, 1, 0]]; print("\n\nD3, grey"); say(analyse(P, np.ones(P.shape[:2], bool), V["RAPID"], "RAPID, red and blue exchanged")[0])
