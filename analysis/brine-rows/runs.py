"""runs.py FILE ...: step 2 of CHECKS.txt. Runs of nearly equal blocks in a program file, by repeats alone; the sound is not used. Run with python3 -I and numpy; files are read as bytes, never loaded.
A run of R: the share of bytes equal to the byte R further on, over one block, stays at 0.8 or more; blocks that are nearly all one value (padding, empty tables) do not count."""
import sys, numpy as np
def runs(a, R, least=20):
    e = np.r_[0, np.cumsum(a[:-R] == a[R:], dtype=np.int32)]; q = (e[R:]-e[:-R])/R >= .8; d = np.flatnonzero(np.diff(np.r_[0, q.astype(np.int8), 0])); o = []
    for s, t in zip(d[::2], d[1::2]):
        n = (t-1+2*R-s)/R                                              # last block that still agrees, and the one after it
        if n < least: continue
        b = a[s:s+R]; own = max((b[:-k] == b[k:]).mean() for k in range(1, R//2+1) if R % k == 0) if R > 1 else 1
        if own > .75: continue                                         # the block itself repeats inside: a shorter row
        o.append((int(s), round(float(n), 2)))
    return o
if __name__ == "__main__":
    for f in sys.argv[1:]:
        a = np.fromfile(f, np.uint8); al = {R: runs(a, R) for R in range(64, 1025, 16)}; n = sum(map(len, al.values())); print(f"{f}: {len(a)} bytes, {n} runs of 20 or more blocks at the 61 lengths from 64 to 1,024")
        for R in (432, 256): print(f"   {R}:", al[R])
        hit = [(s, n1, t, n2) for s, n1 in al[432] for t, n2 in al[256] if 74 <= n1 <= 83 and 31 <= n2 <= 38 and abs(t-(s+n1*432)) <= 2*432]; oth = [(R, s, n1, Q, t, n2) for R in al for s, n1 in al[R] for Q in al if Q != R for t, n2 in al[Q] if abs(t-(s+n1*R)) <= 2*R and (R, Q) != (432, 256)]
        print("   HIT 432 x 78 then 256 x 34:", hit or "none", "| other pairs of runs next to each other:", len(oth), oth[:12], flush=True)
