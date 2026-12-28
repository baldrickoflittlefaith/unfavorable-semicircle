"""table.py BYTES FILE ...: whose is the function table in BRINE 3 (from 379,010) and BRINE 0 (to 105,000)? Only the length of each function (end less begin, low byte, as an angle) is compared: moving the code leaves it alone. Pieces of 400 rows. Control: the lengths in reversed order."""
import sys, struct, numpy as np, scipy.signal as ss
D = sys.argv[1]; T = [np.load(f"{D}/3.npy")[379010:379010+12*43400].reshape(-1, 12), np.load(f"{D}/0.npy")[2:2+12*8700].reshape(-1, 12)]; A = [np.exp(2j*np.pi*(t[:, 4]-t[:, 0])/256) for t in T]; W = 400
for f in sys.argv[2:]:
    b = open(f, "rb").read(); p = struct.unpack_from("<I", b, 60)[0]; a, n = struct.unpack_from("<II", b, p+24+112+24); o = p+24+struct.unpack_from("<H", b, p+20)[0]; x = next(x for x in (struct.unpack_from("<IIII", b, o+40*i+8) for i in range(struct.unpack_from("<H", b, p+6)[0])) if x[1] <= a < x[1]+x[2]); P = np.frombuffer(b, "<u4", n//12*3, a-x[1]+x[3]).reshape(-1, 3); q = np.exp(2j*np.pi*((P[:, 1].astype(int)-P[:, 0].astype(int)) % 256)/256)
    for nm, z in zip(("BRINE 3", "BRINE 0"), A):
        R = []; C = []
        for s in range(0, len(z)-W+1, W):
            for lst, w in ((R, z[s:s+W]), (C, z[s:s+W][::-1])): g = np.real(ss.oaconvolve(q, np.conj(w[::-1]), "valid"))/W; k = int(g.argmax()); v = g[k]; g[max(0, k-3):k+4] = 0; lst.append((v, k-s, g.max(), int(P[k, 0]), int(P[k+W-1, 0])))
        ok = [r for r in R if r[0] >= .45 and r[0] > 1.5*r[2]]; print("/".join(f.split("/")[-4:]), len(P), "rows |", nm, len(R), "pieces; found", len(ok), "| best", round(max(r[0] for r in R), 2), "middle", round(float(np.median([r[0] for r in R])), 2), "| reversed: best", round(max(r[0] for r in C), 2), "| first and last found: row less row", (ok[0][1], ok[-1][1], "functions at", ok[0][3], ok[-1][4]) if ok else "", flush=True)
