"""Second check: the 40 characters after "@" in LOCUS 9, read blind. For each, the nearest of the 16 hexadecimal digits by A-law height, without any candidate. Then compared with the parent of Google's tag 49.0.2623.87 (chromium.googlesource.com, looked up on 23 December 2026).
The low byte of each 16-bit value is 0 or a little noise; where it is below 0 the high byte is one lower, which is allowed for.   python lead_check.py F9.npy"""
import sys, numpy as np
def al(b):                                   # ITU-T G.711, in units of 1/128 of full height
    b ^= 0x55; e = (b >> 4) & 7; m = b & 15; v = (2 * m + 33) << (e - 1) if e else 2 * m + 1
    return (v if b & 128 else -v) / 32
X = np.load(sys.argv[1], mmap_mode="r"); D = "0123456789abcdef"; G = "d177478d466b84ab06f0f48081fc30e3b04be6ca"
low = {n: al(n & 255) for n in (0, 1, 2, 3, 4, 5, -1, -2)}
def read(p):
    out = ""; miss = []
    for k in range(40):
        l, h = float(X[2 * (p + k)]), float(X[2 * (p + k) + 1]); n = min(low, key=lambda q: abs(low[q] - l)); e = [abs(h - al(ord(c) - (n < 0))) for c in D]; i = int(np.argmin(e)); out += D[i]; miss.append(e[i])
    return out, float(np.sqrt(np.mean(np.square(miss))))
print("scale: A-law heights from", al(0x2a), "to", al(0xaa))
for d in (0, -1, 1, 40, -5000):
    s, m = read(0x10f663 + d); print(f"place {d:+6d}: {s}  right {sum(a == b for a, b in zip(s, G))} of 40, typical miss {m:.2f}")
print("Google's:     ", G)
