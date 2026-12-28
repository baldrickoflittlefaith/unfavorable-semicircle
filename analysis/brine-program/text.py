"""text.py DIR VIDEO FROM TO PROGRAM TRAIN [back]: reads a stretch as text, in pieces of 700 with 9 starting levels each (the best score counts). Three rounds; after each, the slow error (apart for even and odd places) is measured against the text found and taken off."""
import sys, subprocess, numpy as np
D, n, a, b, prog, train = sys.argv[1:7]; a = int(a); b = int(b); U = np.load(f"{D}/BRINE_{n}_f.npy").astype(float)[a:b]; U = U[::-1].copy() if len(sys.argv) > 7 else U
k = np.hanning(41); k /= k.sum(); S = []
P = subprocess.Popen([prog, train], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
def run(o, sg, beam):
    P.stdin.write(np.int32(len(o)).tobytes()+np.float32(sg).tobytes()+np.int32(beam).tobytes()+o.astype("f4").tobytes()); P.stdin.flush(); sc = np.frombuffer(P.stdout.read(4), "f4")[0]; raw = P.stdout.read(len(o)); return np.frombuffer(raw, "u1").astype(float), float(sc), raw
import os; N = int(os.environ.get('PIECE', 700)); step = int(os.environ.get('STEP', N))
for s in range(0, len(U)-200, step):
    best = None
    for off in (20, 28):
        for alt in (-12, 0, 12):
            o = U[s:s+N]+off; i = np.arange(len(o)); o = o+np.where((i+s) % 2, -alt, alt)/2; sg = 13.
            for r in range(3):
                t, sc, raw = run(o, sg, 40 if r < 2 else 150)
                if r < 2:
                    g, c = np.polyfit(t, o, 1); g = min(max(g, .85), 1.2); o = (o-np.mean(o-g*t))/g; e = np.clip(o-t, -30, 30)
                    for q in (0, 1): m = i % 2 == q; w = np.convolve(np.where(m, e, 0), k, "same")/np.convolve(m.astype(float), k, "same"); o[m] -= w[m]
                    sg = max(6., np.std(np.clip(o-t, -30, 30)))
            if best is None or sc-np.log(sg) > best[0]: best = (sc-np.log(sg), sg, off, alt, raw)
    S.append(best[0]); print(f"[{a+s}: score {best[0]:.2f}, error {best[1]:.1f}, start {best[2]} {best[3]}]\n"+best[4].decode("latin1").replace("\r", ""), flush=True)
