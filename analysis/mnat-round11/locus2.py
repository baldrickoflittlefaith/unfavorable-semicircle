"""Reads the bytes that LOCUS 2 plays (own code of this project: analysis/locus-values/tofile.py, piece). No file of the game is used.
   nice PY -B analysis/mnat-round11/locus2.py "archive-org/.../LOCUS 2-....webm" WORKFOLDER   -> WORKFOLDER/locus2.x.npy (height at each value, drift restored), locus2.b.npy (nearest byte), locus2.lo.npy
One value lasts 24 points at 8,640 a second. The moment within a value: point 23 of 24, and 0.105 of a value later. Pieces of 16,384 values, 1,024 of overlap."""
import os, subprocess, sys, numpy as np, scipy.fft as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../locus-values"); from decode import law; from tofile import piece
L = law("alaw"); f, W = sys.argv[1:3]
def stream():
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0,aresample=8640:filter_size=128:cutoff=0.99", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(4 * 24 * 65536)
        if not b: break
        yield np.frombuffer(b[:len(b) // 4 * 4], "<f4")
v = np.load(W + "/locus2.v.npy", mmap_mode="r") if os.path.exists(W + "/locus2.v.npy") else None
if v is None:
    P = 23; v = np.concatenate([x[P::24].astype("f4") for x in stream()]); np.save(W + "/locus2.v.npy", v)   # P: sharpest moment of the first piece
SHIFT = .105   # of a value; the first piece is nearly silent and gave the moment 2.5 points too early (CHECKS.txt, change 1)
def get(a, m):
    z = np.zeros(m + 1024); i, j = max(0, a - 512), min(len(v), a + m + 512); z[i - a + 512:j - a + 512] = v[i:j]; F = sf.rfft(z); return sf.irfft(F * np.exp(2j * np.pi * np.arange(len(F)) / len(z) * SHIFT), len(z))[512:-512] * 128
print("values:", len(v), flush=True)
def parity():
    r = []
    for h in (14, 15):
        z = get(h - 1, 16384); z[1::2] *= -1; r.append((piece(z)[1], h))
    print("likelihood of the two ways to pair low and high:", r); return max(r)[1]
h = parity(); s = h - 1; n = (len(v) - s) // 2 * 2; M, O = 16384, 1024; X = np.empty(n, "f4"); ll = []
for a in range(0, n, M - 2 * O):
    q = max(0, min(a, n - M)); z = get(s + q, M); z[1::2] *= -1; x, l, c = piece(z); k = 0 if q == 0 else O; X[q + k:q + M] = x[k:]; ll.append(l)
    if q + M >= n: break
    if len(ll) % 50 == 0: print(len(ll), "pieces", flush=True)
lo, hi = X[::2], X[1::2]; LO = np.array([0, 1, 2, 3, 4, 5, 255, 254]); lq = np.empty(len(lo), "u1"); b = np.empty(len(hi), "u1")
for i in range(0, len(hi), 65536):
    lq[i:i + 65536] = LO[np.abs(lo[i:i + 65536, None] - L[LO]).argmin(1)]; b[i:i + 65536] = (np.abs(hi[i:i + 65536, None] - L).argmin(1) + (lq[i:i + 65536] > 127) + 128) & 255
print("bytes:", len(b), "scatter of the low bytes", round(float(np.sqrt(np.mean((lo - L[lq]) ** 2))), 3), "likelihood min/median", round(min(ll), 2), round(float(np.median(ll)), 2)); print("low bytes", dict(zip(*[q.tolist() for q in np.unique(lq, return_counts=True)]))); np.save(W + "/locus2.hi.npy", hi.astype("f4")); np.save(W + "/locus2.lo.npy", lq); np.save(W + "/locus2.b.npy", b)
