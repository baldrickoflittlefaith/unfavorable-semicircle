"""follow_all.py SODIR VDIR DLL [N:PLACE:DRAWS ...]: predicts EVERY low byte. Block starts and the generator's place are counted from LOCUS 3's first block (library byte 1,989,600, 1,989,255,888 draws after start 1) by two draws a byte; N:LIBRARYBYTE:DRAWS gives another soundtrack its own start.
Printed for each soundtrack: share of low bytes whose nearest class is the predicted one, for both arithmetics; the same one value late and one draw late; likeness and usual miss of the heights; the worst 1,000 values."""
import sys, numpy as np
from readnoise import soundtrack, PLACE, LOW, NS, L; from candidates import CL; from blockstate import setup, block; from filters import loglik
B = 220500
def jump(s, n):
    """Microsoft's generator, n draws on (n may be negative), modulo 2^31"""
    n %= 2**31; A, C = 214013, 2531011; a, c = 1, 0
    while n:
        if n & 1: a, c = a * A % 2**31, (c * A + C) % 2**31
        A, C = A * A % 2**31, (C * A + C) % 2**31; n >>= 1
    return (a * s + c) % 2**31
def klass(x): return np.concatenate([np.abs(x[i:i + 200000, None] - CL).argmin(1) for i in range(0, len(x), 200000)])
def want(b, n): return klass(L[np.maximum((b.astype(int) - 128) * 256 + n, -32768) & 255])
if __name__ == "__main__":
    d, V, dll = sys.argv[1:4]; g = setup(d); own = {int(q.split(":")[0]): tuple(map(int, q.split(":")[1:])) for q in sys.argv[4:]}
    f = np.memmap(dll, "u1", "r")
    for N in (own or PLACE):
        x0, D0 = own.get(N, (1989600, 1989255888)); p = PLACE[N]; T = (len(np.load(f"{V}/LOCUS{N}.npy", mmap_mode="r")) - 15) // 2 - 1; W = [[] for _ in range(4)]; H = []; k = (p - x0) // B
        while x0 + k * B < p + T:
            x = x0 + k * B; u, z = max(x, p), min(x + B, p + T); X, _ = soundtrack(V, dll, N, u - p, z - p); b = np.asarray(f[x:z]); lk = np.zeros((len(b), len(NS)), "f4"); c = klass(X[:, 0]); s = jump(1, D0 + 2 * (x - x0)); n = block(g, 0, s, b, lk)[2]; o = u - x
            for i, q in enumerate((n, block(g, 0, s, b, lk, wide=1)[2], np.r_[0, n[:-1]], block(g, 0, jump(s, 1), b, lk)[2])): W[i].append(want(b, q)[o:] == c)
            H.append(np.c_[X[:, 0], L[np.maximum((b.astype(int) - 128) * 256 + n, -32768) & 255][o:]].astype("f4")); k += 1
        W = [np.concatenate(q) for q in W]; H = np.concatenate(H); d3 = np.median(np.abs(H[:, 0] - H[:, 1])) / .6745; low = W[0][:T // 1000 * 1000].reshape(-1, 1000).mean(1)
        print(f"LOCUS {N:2d}: {len(W[0]):,} low bytes predicted; right {W[0].mean():.4f} | 64-bit steps {W[1].mean():.4f}, one value late {W[2].mean():.4f}, one draw late {W[3].mean():.4f} | likeness of heights {np.corrcoef(H.T)[0, 1]:.4f}, usual miss {d3:.2f} units | by 1,000 values: lowest {low.min():.3f}, under 0.6 in {np.mean(low < .6):.4f}", flush=True)
