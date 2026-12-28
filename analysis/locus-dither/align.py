"""align.py VDIR DLL: is the library byte beside each high byte the right one? For every soundtrack, the high bytes heard against the library's bytes 2 before to 2 after the listed place (share within 1.5 units, 200,000 bytes from byte 1,000,000 on). No low byte is used, and no missing band is put back: neighbouring differences are not needed for the choice."""
import sys, numpy as np
from readnoise import PLACE, L, load, parity
V, dll = sys.argv[1:3]; f = np.memmap(dll, "u1", "r"); T = L[np.arange(256)]
for N, p in PLACE.items():
    p -= N in (1, 15, 12, 8)   # the place as listed in place.txt
    low = parity(V, f"LOCUS{N}"); st = 14 + (low + 15) % 2; a = 1000000; h = load(V, f"LOCUS{N}", low, st + 2 * a - 1, st + 2 * (a + 200000) - 1)[1::2]; r = []
    for s in range(-2, 3): e = T[f[p + a + s:p + a + s + 200000]]; r.append(float(np.corrcoef(h, e)[0, 1]))
    print(f"LOCUS {N:2d}: first high byte at value {st}; likeness of high bytes with the library at -2, -1, 0, +1, +2:", *np.round(r, 3), flush=True)
