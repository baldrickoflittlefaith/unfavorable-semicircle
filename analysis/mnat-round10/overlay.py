"""overlay.py OUT.tsv SWEEP.tsv... : for each frame that passed in a VP8 video: is it the frame that ends a group with a hidden picture (golden renewed, hidden picture before it)? Marks: CHECKS.txt"""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from vp8head import frames; from judge import NAME
out = open(sys.argv[1], "w"); S = [0, 0]
for p in sys.argv[2:]:
    for l in open(p):
        v = l.rstrip("\n").split("\t")
        if not v[0].endswith(".webm") or not v[6]: continue
        n = [0, 0, 0, 0]; base = [0, 0]
        for h in v[6].split(";"):
            k, t, key, z, w = h.split(","); t = float(t); r = frames(v[0], max(0, t-3), 260)
            if len(r) < 3 or r[:, 4].max() > 127 or not (r[:, 3] == 1).any(): continue
            sh = np.flatnonzero(r[:, 3] == 1); i = sh[np.argmin(np.abs(r[sh, 0]-t))]; hid = np.flatnonzero(r[:, 3] == 0); g = (r[:, 5] == 1) & (r[:, 3] == 1) & (r[:, 2] == 0)
            ov = lambda j: g[j] and ((hid < j) & (hid >= j-25)).any()
            kind = "key" if r[i, 2] else "end of a group" if ov(i) else "golden renewed" if g[i] else "plain"; a = sum(ov(j) for j in sh); base[0] += a; base[1] += len(sh); n[("end of a group", "golden renewed", "key", "plain").index(kind)] += 1
            out.write("%s\t%s\t%.3f\t%s\t%s\t%s\tq %d, middle of the frames around %d\t%d bytes, middle %d\toff %.3f\n" % (v[0], k, t, z, NAME[int(w)], kind, r[i, 4], np.median(r[sh, 4]), r[i, 1], np.median(r[sh, 1]), r[i, 0]-t))
        out.flush()
        if sum(n): print("%-26s passes %2d: end of a group %2d, golden renewed otherwise %2d, key %2d, plain %2d | of all frames near them %.3f end a group" % (pathlib.Path(v[0]).stem[:-12], sum(n), *n, base[0]/max(1, base[1])), flush=True); S[0] += n[0]; S[1] += sum(n)
print("all: %d of %d" % tuple(S))
