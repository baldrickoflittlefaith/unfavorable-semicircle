"""decode.py DIR DECODE_PROGRAM: reads the start address of every function from the table (table.npy). Levels are first put right with the known means (low 120, middle 127.5), then twice from the addresses found. Saves begins.npy (address/8, counted from the turn of the first row) and prints how well the two moments at which each address is heard agree with it."""
import sys, subprocess, numpy as np
D = sys.argv[1]; T = np.load(D+"/table.npy").astype(float); T = np.r_[T[600:43995], T[43995:43995+8790]]
ok = T[:, [3, 7, 11]].std(1) < 60; first = int(np.flatnonzero(np.convolve((abs(T[:, 3]) < 45) & (abs(T[:, 7]) < 45) & (abs(T[:, 11]) < 60), np.ones(40), "valid") >= 36)[0]); T = T[first:]; print("first row of the table: row", 31000+600+first, "of BRINE 3")
prev = np.r_[T[:1, [0, 1]], T[:-1, [4, 5]]]; O = np.c_[T[:, 0], T[:, 1], prev]; j = 43995-600-first; part = np.arange(len(T)) >= j
for p in (~part, part):
    for c, m in ((0, 120), (1, 127.5), (2, 124), (3, 127.5)): O[p, c] += m-O[p, c].mean()
sl, sm = 17., 15.
for it in range(3):
    np.c_[O, np.full(len(O), sl), np.full(len(O), sm)].astype("f4").tofile(D+"/o.bin"); subprocess.run([sys.argv[2], D+"/o.bin", D+"/r.bin", str(len(O))], check=True); r = np.fromfile(D+"/r.bin", "i4"); lo = (r & 31)*8.; mi = (r >> 5) & 255
    for p in (~part, part):
        for c, t in ((0, lo), (1, mi), (2, np.where(lo > 0, lo-4, 244)), (3, np.where(lo > 0, mi, (mi-1) % 256))):
            g = p & (abs(O[:, c]-t) < 60); k, b = np.polyfit(t[g], O[g, c], 1); O[p, c] = (O[p, c]-b)/k; print("  ", "BRINE 0" if p is part else "BRINE 3", ("begin low", "begin middle", "end low", "end middle")[c], "scale %.3f shift %.1f error %.1f" % (k, b, (O[g, c]-t[g]).std())) if it == 2 else 0
    sl = np.std((O[:, 0]-lo)[abs(O[:, 0]-lo) < 60]); sm = np.std((O[:, 1]-mi)[abs(O[:, 1]-mi) < 60]); print("round", it, "rows", len(r), "turns", round(r[-1]/8192, 1), "errors", round(sl, 1), round(sm, 1), "median length", np.median(np.diff(r))*8, "mean", round(np.diff(r).mean()*8, 1))
np.save(D+"/begins.npy", r); h = T[:, 2]; print("high byte heard, against turns:", np.polyfit((r/8192)[~part], h[~part], 1).round(3), np.polyfit((r/8192)[part], h[part], 1).round(3))
