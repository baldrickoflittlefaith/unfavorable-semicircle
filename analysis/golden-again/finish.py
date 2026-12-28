"""finish.py OUT : controls of the time, the two record numbers, sources and their numbers, blocks. Format fields only."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; from head import find; from collections import Counter; from scipy.stats import spearmanr
OUT = sys.argv[1]; u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8"); M = "Microsoft-Windows-"; rng = np.random.default_rng(1); CH = (("AppReadiness/Operational", 259), ("AppReadiness/Operational", 226), ("SettingSync/Debug", 273), ("System", 256))
H = []; sh = {d: [] for d in range(-7, 8)}; rd = []; bl = []; ELF = np.frombuffer(b"ElfChnk\0", "u1").astype("f8"); EF = np.frombuffer(b"ElfFile\0", "u1").astype("f8"); bestf = 99
for f in sorted(glob.glob(OUT+"/fit_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.); g = int(f[-9:-4]); h = [k for k, _ in find(v) if 10 < k < len(v)-420]
    for k in rng.integers(20, len(v)-40, 16): rd.append(v[k+22:k+24])
    for k in h:
        s = 9
        for i, (n, o) in enumerate(CH):
            t = u((M if n != "System" else "")+n)
            if np.sqrt(((v[k+o:k+o+len(t)]-t)**2).mean()) < 3: s = i; break
        H.append(np.r_[g, k, s, v[k+8:k+11], v[k+20:k+24], v[k+162:k+165], v[k+134:k+138]])
        for d in sh: sh[d].append(v[k+22+d:k+24+d])
    W = np.lib.stride_tricks.sliding_window_view(v, 8); d = np.sqrt(((W-ELF)**2).mean(1)); bestf = min(bestf, np.sqrt(((W-EF)**2).mean(1)).min())
    for k in np.flatnonzero(d < 4.5):
        if d[k] == d[max(0, k-9):k+10].min(): a = [x for x in h if abs(x-k-512) <= 1]; bl.append((g, int(k), d[k], *v[k+8:k+10], *v[k+16:k+18], *v[k+40:k+42], H[-len(h)+h.index(a[0])][2] if a else -1))
H = np.array(H); med = np.median(H[:, 8]); ok = lambda q: ((abs(np.array(q)[:, 1]-1) < 1.5) & (abs(np.array(q)[:, 0]-med) < 3)).mean(); print("heads %d. Bytes 22 and 23 near (%.1f, 1): at the heads %.3f; moved by -7 to 7: %s; at %d random places %.4f" % (len(H), med, ok(sh[0]), " ".join("%.3f" % ok(sh[d]) for d in sh if d), len(rd), ok(rd)))
print('"ElfFile" (start of a whole file): best rms %.1f' % bestf)
for i, nm in list(enumerate(["AppReadiness/Operational"]))+[(1, "same, 33 values shorter"), (2, "SettingSync/Debug"), (3, "System"), (9, "none of these")]:
    q = H[H[:, 2] == i]
    if len(q) < 3: continue
    N = np.round(q[:, 3])+256*np.round(q[:, 4]); d = q[:, 10]-q[:, 3]; print("%-26s %4d records; second byte of the number: %s; bytes 20 to 23, medians %s; 5 to 95%% of byte 20: %.0f to %.0f, of byte 21: %.0f to %.0f" % (nm, len(q), Counter(np.round(q[:, 4]).astype(int)).most_common(5), np.median(q[:, 6:10], 0).round(1), *np.percentile(q[:, 6], [5, 95]), *np.percentile(q[:, 7], [5, 95])))
    if i == 0: print("   own number (+162) less the head's, low byte: median %.2f, within 3: %.2f (pairs shuffled %.2f); second byte: median %.2f; byte 20 against the number, rank correlation (second byte under 0.8): %.2f" % (np.median(d), (abs(d) < 3).mean(), (abs(q[:, 10]-rng.permutation(q[:, 3])) < 3).mean(), np.median(q[:, 11]-q[:, 4]), spearmanr(q[q[:, 4] < .8][:, 3], q[q[:, 4] < .8][:, 6])[0]))
print("blocks (run, place, rms; first, last number low and second byte; size of head, format says 128 0; source of the first record):"); [print("  ", b[0], b[1], np.round(b[2:9], 1), int(b[9])) for b in bl]
