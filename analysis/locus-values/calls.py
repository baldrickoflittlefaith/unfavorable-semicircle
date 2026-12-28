"""calls.py FILE.bin...: calls FF 15 d32 in decoded bytes; place + 6 + d, counted from the start of the piece. The low two bytes of d are blurred at most by a few codes, which does not matter here. Luck: d read one place on."""
import sys, numpy as np
for f in sys.argv[1:]:
    b = np.fromfile(f, "u1").astype("i8"); i = np.flatnonzero((b[:-8] == 0xff) & (b[1:-7] == 0x15) | (b[:-8] == 0xfe) & (b[1:-7] == 0x15)); out = []
    for o in (2, 3):
        d = b[i+o]+(b[i+o+1] << 8)+(b[i+o+2] << 16)+(b[i+o+3] << 24); s = i+6+d; s = s[(s < 1 << 28)]
        if len(s) == 0: out.append((0, 0, 0)); continue
        h = np.bincount((s >> 14).astype(int)); k = int((h[:-1]+h[1:]).argmax()) if len(h) > 1 else 0; w = s[(s >> 14 >= k) & (s >> 14 <= k+1)]; out.append((len(w), len(s), int(np.median(w))))
    print(f.split("/")[-1], "calls", len(i), "| in the best 32 KB: %d of %d, middle %d" % out[0], "| luck: %d of %d" % out[1][:2])
