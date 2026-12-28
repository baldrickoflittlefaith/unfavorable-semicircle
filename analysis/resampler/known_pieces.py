"""known_pieces.py FOLDER BRINE0.webm OUT.npz: as known_text.py, in pieces of 1,500 bytes. Each piece must pass the marks by itself. OUT: known (value or -1) for each of the values of BRINE 0."""
import sys, os, glob, numpy as np
A = sys.argv[:]; sys.argv = [A[0], "/nonexistent", A[2], os.devnull + ".npz"]
import io, contextlib, pathlib; src = (pathlib.Path(__file__).parent / "known_text.py").read_text().split("out = {}")[0]; exec(src)
from scipy.fft import rfft, irfft, next_fast_len
y = lines[2]; n = 1500; N = next_fast_len(len(y) + n); Y = rfft(y, N); k = np.r_[0, np.cumsum(y * y)]; E = np.sqrt(np.maximum(k[n:] - k[:-n], 1e-9)); known = np.full(len(y), -1, "i2"); tot = back = 0; T = {}
def best(s): r = irfft(Y * np.conj(rfft(s, N)), N)[:len(y) - n + 1] / E / np.sqrt(s @ s); i = int(r.argmax()); w = r.copy(); w[max(0, i - 6):i + 7] = 0; return float(r[i]), i, float(w.max())
for g in sorted(q for q in glob.glob(A[1] + "/**/*", recursive=True) if os.path.isfile(q) and q.endswith((".js", ".css", ".html"))):
    b = open(g, "rb").read().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"); v = np.frombuffer(b, "u1").astype("f8"); h = []
    for o in range(0, len(v) - n + 1, n):
        s = low(v[o:o + n]); r, i, w = best(s); tot += 1
        if tot % 10 == 0: q = best(s[::-1]); back += q[0] >= .85 and q[0] >= 2 * q[2]
        if r >= .85 and r >= 2 * w: h.append((o, i, r)); known[i:i + n] = v[o:o + n]
    if h: T[os.path.relpath(g, A[1])] = h; print(f"{os.path.relpath(g, A[1]):34s} {len(h):3d} of {len(v) // n:3d} pieces, values {min(q[1] for q in h):7d} to {max(q[1] for q in h) + n:7d}, likeness {np.median([q[2] for q in h]):.3f}", flush=True)
print("pieces tried", tot, "| backwards (every tenth):", back, "pass | values known", int((known >= 0).sum()), "from", int(np.flatnonzero(known >= 0)[0]), "to", int(np.flatnonzero(known >= 0)[-1])); np.savez_compressed(A[3], known=known)
