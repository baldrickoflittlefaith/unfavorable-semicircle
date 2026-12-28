"""Pictures of unknown layout: the video is laid in rows of W colours from frame s, brought to the size of the picture by averaging, and compared in brightness; then the colour order at the best place. Next best direction given.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/odd.py > analysis/composite-check/odd.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
from PIL import Image
def lay(V, W, s, size):
    v = V[s:]; h = len(v) // W; a = v[:h * W].reshape(h, W, 3); return np.asarray(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize(size, Image.BOX)).astype(np.float32)
def trial(name, P, V, Ws, Ss=(0,), grey=1):
    res = []
    for k in range(8):
        Q = turn(P, k); size = (Q.shape[1], Q.shape[0]); y = Q.mean(-1); b = (-9,)
        for W in Ws:
            for s in Ss:
                L = lay(V, W, s, size); c = corr(y.ravel(), L.mean(-1).ravel())
                if c > b[0]: b = (c, W, s, k)
        res.append(b)
        if k == 0 and b[0] > .97: pass
    res.sort(reverse=True); c, W, s, k = res[0]; Q = turn(P, k); L = lay(V, W, s, (Q.shape[1], Q.shape[0])); v = verdict(Q.reshape(-1, 3), L.reshape(-1, 3), np.repeat(np.arange(Q.shape[0]), Q.shape[1]))
    print(f"\n== {name}: {P.shape[1]} x {P.shape[0]}; {TURNS[k]}, rows of {W} from frame {s}: brightness {c:.4f}; next direction {TURNS[res[1][3]]} {res[1][0]:.4f}\n   {v['verdict']}, strength {v['colour']}, best {v['best']} {v['table'][v['best']]}, next {v['second']} {v['table'][v['second']]}, as it is {v['table']['RGB']}, strips {v.get('strips')}", flush=True)
if __name__ == "__main__":
    p = lambda f: pic(D + f)[0]
    trial("CULLET", p("Cullet_composite.full.png"), rgb("one-offs/cullet.rgb"), list(range(380, 1200, 2)))
    f = [rgb(q) for q in ("one-offs/form-0.rgb", "one-offs/form-1.rgb", "one-offs/form-2.rgb")]; print([len(q) for q in f]); A = p("Form0+1+2.png")
    trial("FORM, all three in a row", A, np.concatenate(f), list(range(400, 2500, 8)))
    for n in range(3): trial(f"FORM {n} alone, whole picture", A, f[n], list(range(300, 1900, 8)))
    B = rgb("series/breadth-*.rgb"); S = p("BREADTH_composite.full.jpg")
    F = Finder(bright(B[:, :]));
    for r in (300, 700, 900, 1100, 1300, 1500):
        q = F.scores(bright(S[r])); i = int(np.argmax(q)); print("  BREADTH row", r, "lies at", i, round(float(q[i]), 3), "row x 1000 =", r * 1000, "difference", i - r * 1000)
    q = pic(D + "QUOT_composite.full.png")[0].reshape(-1, 3); v = rgb("one-offs/quot.rgb"); print("  QUOT frames", len(v)); print(np.c_[np.arange(121), q, v[:121]].astype(int)[::8].tolist())
