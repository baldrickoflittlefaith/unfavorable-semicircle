"""Test 1b: the same search in LOCUS 14 and 6.  nice PY -B analysis/mnat-round11/locusx.py N WORKFOLDER"""
import glob, os, subprocess, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../locus-values"); from decode import law; from tofile import piece
n, W = sys.argv[1:3]; L = law("alaw"); f = glob.glob(f"{H}/../../archive-org/unfavorablesemicircle_201912/youtube2/♐LOCUS {n}-*.webm")[0]
def raw(ss=None, t=None): return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error"] + (["-t", str(t)] if t else []) + ["-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0,aresample=8640:filter_size=128:cutoff=0.99", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
x = np.frombuffer(raw(t=640).communicate()[0], "<f4"); best = max((piece(x[p + 24 * s::24][:16384].astype("f8") * 128 * np.tile([1, -1], 8192), c0=-8.)[1], p, s) for p in range(24) for s in (200000, 200001)); like, P, s = best
q = raw(); V = []
while True:
    b = q.stdout.read(4 * 24 * 65536)
    if not b: break
    V.append(np.frombuffer(b[:len(b) // 4 * 4], "<f4")[P::24].astype("f4"))
v = np.concatenate(V); o = 14 + (s - 14) % 2; N = (len(v) - o) // 2 * 2; M, O = 16384, 1024; X = np.empty(N, "f4"); ll = []
for a in range(0, N, M - 2 * O):
    r = max(0, min(a, N - M)); z = v[o + r:o + r + M].astype("f8") * 128; z[1::2] *= -1; y, l, c = piece(z); k = 0 if r == 0 else O; X[r + k:r + M] = y[k:]; ll.append(l)
    if r + M >= N: break
lo, hi = X[::2], X[1::2]; LO = np.array([0, 1, 2, 3, 4, 5, 255, 254]); lq = LO[np.concatenate([np.abs(lo[i:i + 65536, None] - L[LO]).argmin(1) for i in range(0, len(lo), 65536)])].astype("u1"); sc = float(np.sqrt(np.mean((lo - L[lq]) ** 2)))
os.makedirs(W + "/x" + n, exist_ok=True); np.save(f"{W}/x{n}/locus2.hi.npy", np.concatenate([np.zeros(21, "f4"), hi])); np.save(f"{W}/x{n}/locus2.lo.npy", np.concatenate([np.zeros(21, "u1"), lq]))
print(f"LOCUS {n}: moment {P} of 24, likelihood {like:.2f}; bytes {len(hi)}; scatter of the low bytes {sc:.3f}; likelihood of the pieces, median {np.median(ll):.2f}", flush=True)
sys.argv = ["games.py", f"{W}/x{n}"]; from games import *
B, Bn = hi[::-1].copy(), (lq[::-1] > 127).astype(int); F, Fn = hi, (lq > 127).astype(int)
for name, h, g in (("forwards", F, Fn), ("backwards", B, Bn)):
    S = sounds(h, g, 0); Q = pictures(h, g, {}); G = [q for q in png(h, g) if q[2] <= 3]; print(name, "| sounds", S, "| pictures", len(Q), Q[:12], "| PNG", G[:12], flush=True)
