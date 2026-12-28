"""python run.py NAME MAP LOW HIGH SHRINK [TURN_STEP] : the search of area A for one picture; writes fits/NAME-MAP-LOW.npy. NAME "moved" = BRING moved round (no place to be found)."""
from pictures import *; from search import *
def shrink(a, m, f):
    if f == 1: return a, m
    H, W = a.shape[0] // f * f, a.shape[1] // f * f; a, m = a[:H, :W] * m[:H, :W], m[:H, :W].astype(np.float32); b = lambda v: v.reshape(H // f, f, W // f, f).mean((1, 3)); w = b(m); return b(a) / np.maximum(w, 1e-6), w > .1
if __name__ == "__main__":
    n, mp, lo, hi, f = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); dt = float(sys.argv[6]) if len(sys.argv) > 6 else 3.
    if n.startswith("moved"): from made import moved, MASK; a, m = moved(int(n[5:])), MASK
    else: a, m = shrink(*load()[n], f)
    q = Picture(a, m, 1.5, 6); r = search(q, light_map() if mp == "light" else water_map(), AX, AY, AH, scales(lo * f, hi * f), say=True, ang=np.arange(0, 360, dt)); r[:, 1] /= f
    os.makedirs(WORK + "/fits", exist_ok=True); np.save(WORK + "/fits/%s-%s-%g-%d.npy" % (n.replace(" ", "_").replace(",", ""), mp, lo, f), r)
