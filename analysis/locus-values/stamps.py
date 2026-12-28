"""stamps.py BASE PLACE...: which top bytes of a build stamp (4 bytes at PLACE) the heights allow. The local offset is taken from the 40 sharp bytes (00 to 3F, 80 to BF) round it; allowed = within 3 of their scatter."""
import sys, numpy as np, datetime; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from tofile import LO, L
X = np.load(sys.argv[1]+".npy", mmap_mode="r"); b = np.fromfile(sys.argv[1]+".bin", "u1")
for a in sys.argv[2:]:
    p = int(a, 0); j = np.arange(p-60, p+60); lo = LO[np.abs(X[2*j][:, None]-L[LO]).argmin(1)] > 127; r = X[2*j+1]-L[(b[j].astype(int)-lo) & 255]; k = (b[j] & 0x40) == 0; m, s = float(np.median(r[k])), float(r[k].std()); h = float(X[2*(p+3)+1])-m; bo = int(LO[np.abs(X[2*(p+3)]-L[LO]).argmin()] > 127)
    ok = [c for c in range(0x30, 0x60) if abs(h-L[c-bo]) < 3*s]; f = lambda c: datetime.datetime.fromtimestamp((c << 24)+(int(b[p+2]) << 16), datetime.timezone.utc).strftime("%Y-%m"); print(a, "offset %.2f scatter %.2f" % (m, s), "| allowed top bytes and months:", [(hex(c), f(c)) for c in ok])
