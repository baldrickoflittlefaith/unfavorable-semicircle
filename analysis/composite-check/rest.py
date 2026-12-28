"""The last pictures: N* BRILL (125 frames for a place), FMI with 15 before 14, QUOT decoded anew, MOTH, BREADTH in its own rows, NIL, the community's REDLOC.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/rest.py WORK > analysis/composite-check/rest.txt      WORK holds fmi.npz, made by numbered.py"""
import sys, os, subprocess, glob as G; sys.path.insert(0, "analysis/composite-check")
from straight import *
from numbered_lib import frames
x = rgb("one-offs/n-brill.rgb"); V = np.stack([np.median(x[i:i + 125], 0) for i in range(0, len(x) - 62, 125)]); P, ok = pic(D + "BRILLN_composite.png"); print("N* BRILL places", len(V)); straight("BRILLN_composite.png", P, ok, V); say(analyse(P, ok, V, "BRILLN_composite.png")[0])
z = np.load(sys.argv[1] + "/fmi.npz"); f = [z[str(i)] for i in range(16)]; P, ok = pic(D + "FMI_93s.full.png")
for n, o in (("in the order of the numbers", list(range(16))), ("15 before 14", list(range(14)) + [15, 14])): straight("FMI_93s.full.png, " + n, P, ok, np.concatenate([f[i] for i in o]).astype(np.float32)); say(analyse(P, ok, np.concatenate([f[i] for i in o]).astype(np.float32), "FMI, " + n)[0])
B = rgb("series/breadth-*.rgb"); P, ok = pic(D + "BREADTH_composite.full.jpg"); i = np.arange(1571 * 1000)
for T in (448, 336, 1e12):
    j = np.clip(i + 2 * np.floor(i / T * 1.0).astype(int), 0, len(B) - 1); V = B[j]; straight(f"BREADTH_composite.full.jpg, two frames passed over after every {T:.0f}", P, ok, V)
q = G.glob("one-offs/first-channel/*QUOT-*.mkv"); print("\nQUOT files", q)
P, ok = pic(D + "QUOT_composite.full.png")
for p in q[:4]:
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[:2]); r = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
    k = ok.copy(); k[-1, -1] = False
    for n, v in (("average of the whole frame", r.mean((1, 2))), ("middle value", np.median(r.reshape(len(r), -1, 3), 1)), ("the dot in the middle", r[:, h // 2, w // 2]), ("root of the average square", np.sqrt((r ** 2).mean((1, 2))))): straight(f"QUOT {os.path.basename(p)}, {n}", P, k, v)
P, a = pic(D + "MOTH_composite.full.png"); L = [np.fromfile(C + f"series/moth-{k}.rgb", np.uint8).reshape(-1, 3) for k in range(0, 56) if os.path.exists(C + f"series/moth-{k}.rgb")]; e = np.cumsum([0] + [len(q) for q in L]); W = P.shape[1]; print("\nMOTH", P.shape, "videos", len(L), "frames", e[-1])
for r in list(range(0, 2744, 196)):
    k = int(np.searchsorted(e, min(int(r / 2744 * e[-1]), e[-1] - 1), "right") - 1); best = None; w = bright(P[r]); s0 = np.array([w[c:c + 2000].std() for c in range(0, W - 2000, 500)]); c = int(np.argmax(s0)) * 500
    if s0.max() < 2: print("  row", r, "too plain"); continue
    for m in range(max(0, k - 1), min(len(L), k + 2)):
        s = Finder(bright(L[m].astype(np.float32))).scores(w[c:c + 2000]); i = int(np.argmax(np.abs(s)))
        if best is None or abs(s[i]) > abs(best[0]): best = (float(s[i]), m, i)
    v = verdict(P[r, c:c + 2000], L[best[1]][best[2]:best[2] + 2000].astype(np.float32), np.repeat(np.arange(10), 200)); print(f"  row {r}: video in place {best[1]}, frame {best[2]}, {best[0]:.3f}; {v['verdict']} strength {v['colour']} best {v['best']} {v['table'][v['best']]} next {v['second']} {v['table'][v['second']]}", flush=True)
