"""One made case.  PYTHON -B plant.py WORK NAME TRUE SEED half|none      TRUE: name of the calculation that is taken as the true one. Writes NAME-sent.npz (truth and colors as read back) and NAME-chart.npy (chart 3 as read back, before the added noise)"""
import sys; from common import *
W, name, true, seed, how = sys.argv[1:]; seed = int(seed); C = Calc(W, true); rng = np.random.default_rng(seed); on = rng.random(C.n) < .5 if how == "half" else np.zeros(C.n, bool)
sent = C.kept | on[C.piece]; ix = np.where(sent)[0][:303930]; fr = np.concatenate([chartframes(np.load(f"{W}/{true}-chart.npy")), C.Q[ix][:, [1, 2, 0]].reshape(-1, 3)]); c = send(f"{W}/{name}.webm", fr, seed); assert len(c) == len(fr)
P, d = net(c[:CH]); np.save(f"{W}/{name}-chart.npy", P); np.savez(f"{W}/{name}-sent.npz", c=c.astype(np.float32), sent=sent, ix=ix, X=C.X); t = net(fr[:CH])[0]
print(name, "| true:", true, "| squares sent", len(ix), "| pieces in the list", on[:C.n5].sum(), "of", C.n5, "| error of a frame %.2f %.2f %.2f levels" % tuple(np.sqrt(((c - np.rint(fr)) ** 2).mean(0))), "| of the net's blue %.2f | two uses of a point differ by %.2f" % (np.sqrt(((P - t)[..., 2] ** 2).mean()), d), flush=True)
