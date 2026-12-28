"""One made list, chart and squares as read back.  PYTHON -B plant.py true|video WORK FROM NAME [SEED half|none]
true: NAME's true chart = chart 3 of FEND + the read-back error of FROM (FROM "fend": chart 3 itself).  video: through VP8; with the added error of WORK/noise.npy (red, green, blue) on the chart. See CHECKS.txt"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "fend-pieces")); from common import *
SD = lambda W: np.load(f"{W}/noise.npy")
def chart(W, name, c, sd, seed): P, d = net(np.clip(np.rint(c[:CH] + np.random.default_rng(seed + 1000).normal(0, 1, (CH, 3)) * sd), 0, 255)); np.save(f"{W}/{name}-chart.npy", P); return P, d
if __name__ == "__main__":
    do, W, old, name = sys.argv[1:5]; base = np.load(f"{W}/fend-chart.npy")
    if do == "true": T = base if old == "fend" else np.clip(base + np.load(f"{W}/{old}-chart.npy") - np.load(f"{W}/{old}t-chart.npy"), 0, 255); np.save(f"{W}/{name}t-chart.npy", T); sys.exit()
    seed = int(sys.argv[5]); C = Calc(W, name + "t"); on = np.random.default_rng(seed).random(C.n) < .5 if sys.argv[6] == "half" else np.zeros(C.n, bool)
    sent = C.kept | on[C.piece]; ix = np.where(sent)[0][:303930]; fr = np.concatenate([chartframes(np.load(f"{W}/{name}t-chart.npy")), C.Q[ix][:, [1, 2, 0]].reshape(-1, 3)]); c = send(f"{W}/{name}.webm", fr, seed); assert len(c) == len(fr); np.savez(f"{W}/{name}-sent.npz", c=c.astype(np.float32), sent=sent, X=C.X, seed=seed)
    big = (C.size[:C.n5] >= 20).sum(); print(name, "| squares sent", len(ix), "| true chart: %d loose pieces in the five boxes, %d of 20 squares or more; sent: %d" % (C.n5, big, on[:C.n5].sum()), end=" ")
    if (pathlib.Path(W) / "noise.npy").exists(): P, d = chart(W, name, c, SD(W), seed); print("| two uses of a point of the chart: %.2f levels as sent through the video, %.2f with the added error" % (net(c[:CH])[1], d), flush=True)
    else: print(flush=True)
