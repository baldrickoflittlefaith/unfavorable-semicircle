"""Test 1a of CHECKS.txt: pieces of RATE's two parts in every soundtrack, 1/4 to 4 times, both directions.   python -B scan.py FOLDER [control]     LEN=16 in the environment: the second run, pieces of 16 s
Uses the shape stage of ../zufcho-phrase/lib.py with other bounds. FOLDER/ID.tsv: side, template, shape, place s, speed, backwards. "control": the ten known pieces, in their partners only."""
import os, sys, threading, queue, time; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "zufcho-phrase")); import lib as z; import numpy as np, torch
z.LO, z.HI, z.STEP, z.NF = 60., 5000., 1 / 36, 4096; LEN = int(os.environ.get("LEN", "4")); N8 = 36 if LEN == 4 else 72; OVL = 19 if LEN == 4 else 72; torch.set_num_threads(1); SR = z.SR; P = z.P
z.grid = lambda b: [("speed", b * 2 ** (j / N8), b * 2 ** (j / N8)) for j in range(-N8 // 2, N8 // 2) if .25 - 1e-9 <= b * 2 ** (j / N8) <= 4 + 1e-9]
class Det(z.Detector):
    def __init__(s, temps): s.names = list(temps); s.L = float(LEN); s.B = [z.Bank(b, list(temps.items())) for b in (.25, .5, 1., 2., 4.)]; s.W = {}
def cut(f, ch, side, t): x = z.ff(["-ss", "%.3f" % t, "-t", str(LEN), "-i", str(P / f), "-map", "0:a:0", "-ar", str(SR)], ch)[side]; return z.fade(z.band(np.pad(x, (0, max(0, LEN * SR - len(x))))[:LEN * SR], z.LO, z.HI))
def shuffle(x): n = len(x) // 8; return np.concatenate([z.fade(x[k * n:k * n + n], 100) for k in (3, 6, 1, 4, 7, 2, 0, 5)])
R = "one-offs/stabilitory-newing/RATE.webm"
def templates():
    A = z.ff(["-i", str(P / R), "-map", "0:a:0", "-ar", str(SR)], 2); T = {}
    for part, a, b in ((2, 206, 396), (3, 420, 545)):
        for i in (range(4) if LEN == 4 else (0, 2)):
            side = i % 2 if LEN == 4 else i // 2; t = a + (i + .5) * (b - a) / 4 - 2 if LEN == 4 else min(a + (i + .5) * (b - a) / 4 - 2, b - 16)
            while True:
                e = np.array([A[side][int((t + k * .1) * SR):int((t + k * .1 + .1) * SR)].std() for k in range(10 * LEN)])
                if (e > .003).mean() >= .8: break
                t += .25 if t + LEN + .25 < b else -20
            T["p%d_%d_%s_%.2f" % (part, i, "LR"[side], t)] = cut(R, 2, side, t)
    for n in [k for k in T if k[3] in ("13" if LEN == 4 else "2")]: T["false_" + n] = shuffle(T[n])
    return T
SD = [l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")]
def blocks(f, ch, OV=OVL):
    import subprocess; p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE); keep = np.zeros((0, ch), "f4"); t = 0
    while True:
        b = p.stdout.read((z.BLOCK * SR - len(keep)) * 4 * ch); a = np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)
        if not len(a): break
        x = np.concatenate([keep, a]); yield t / SR, x; keep = x[-OV * SR:].copy(); t += len(x) - len(keep)
    p.wait()
def scan(M, L, W):
    q = queue.Queue(1)
    def feed():
        for l in L:
            if (W / (l[0] + ".tsv")).exists(): continue
            q.put((l, None, None)); [q.put((l, t, x)) for t, x in blocks(P / l[4], int(l[2]))]; q.put((l, "end", None))
        q.put(None)
    threading.Thread(target=feed, daemon=True).start(); n = 0; t0 = time.time(); tot = 0
    while (i := q.get()) is not None:
        l, t, x = i
        if t is None: rows = []; secs = [0, 0]; continue
        if t == "end":
            with open(W / (l[0] + ".tsv"), "w") as f:
                print("#", *("%.1f" % s for s in secs), l[4], sep="\t", file=f); [print(*r, sep="\t", file=f) for r in rows]
            n += 1; tot += sum(secs)
            if n % 10 == 0: print(n, "%.1f h of sides" % (tot / 3600), "%.0f s" % (time.time() - t0), flush=True)
            continue
        same = x.shape[1] < 2 or (x[:, 0] - x[:, 1]).std() <= 1e-3 * max(1e-9, x.std())
        for s in range(1 if same else 2):
            y = x[:, s]
            if y.std() < 3e-5: continue
            secs[s] += len(y) / SR - (OVL if t else 0); y = np.ascontiguousarray(np.pad(y, (4410, max(0, SR - len(y))))).astype("f4"); r, _ = M.look(y, False)
            best = {}
            for k in r:
                if k[1] > best.get((k[0], k[6]), [0] * 9)[1]: best[k[0], k[6]] = k          # the best in the block for each template and direction, and all above .3
            rows += [("LR"[s], k[0], "%.4f" % k[1], "%.2f" % (k[2] + t - .1), "%.4f" % k[4], k[6]) for k in r if k[1] > .3 or best[k[0], k[6]] is k]
    print("done", "%.1f h" % (tot / 3600), "%.0f s" % (time.time() - t0), flush=True)
if __name__ == "__main__":
    W = Path(sys.argv[1]); W.mkdir(exist_ok=True); find = lambda s: [l for l in SD if s in l[4].split("/")[-1]][0]
    if len(sys.argv) > 2:
        b16, rate, de, re_, ha, cl = (find(s) for s in ("⊕ BROTHER 16-", "RATE.webm", "DELOCK-", "REDLOC-", "HARVEST-", "CLEAN 0")); J = [(b16, 0, t, rate) for t in (30, 85, 150)] + [(de, 0, t, re_) for t in (40, 100)] + [(re_, 0, t, ha) for t in (30, 90, 150)] + ([(cl, 0, t, cl) for t in (12, 16)] if LEN == 4 else [])
        T = {"%s@%g>%s" % (a[4].split("/")[-1][:14], t, c[4].split("/")[-1][:12]): cut(a[4], int(a[2]), s, t) for a, s, t, c in J}; T |= {"false_" + k: shuffle(v) for k, v in T.items()}
        for c in {id(j[3]): j[3] for j in J}.values(): names = [k for k in T if ">" + c[4].split("/")[-1][:12] in k]; M = Det({k: T[k] for k in names}); M.least = .2 if LEN == 4 else .06; scan(M, [c], W); del M; torch.cuda.empty_cache()
    else: T = templates(); print(*T); M = Det(T); M.least = .2 if LEN == 4 else .1; scan(M, SD, W)
