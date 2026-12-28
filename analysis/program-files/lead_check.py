"""lead_check.py VIDEO RIGHT.exe WRONG.exe : check by the lead, own code. The certificate ends in 256 random bytes, Microsoft's own seal on it, which end.py to second.py never scored alone. The clock and the place are fitted on the certificate's bytes 0 to 900 only; the sound's height is then read at the moments of bytes 967 to 1,170 (the sound stops near 1,179).
Said beforehand: likeness of the seal over 0.9 with the right file; under 0.3 with the seal of the other file's certificate, with the right seal backwards, and with 10,000 shuffles of it."""
import sys, subprocess, numpy as np
sr = 48000; T0 = 3196; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T0), "-t", "3", "-i", sys.argv[1], "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def cert(p):
    d = open(p, "rb").read(); k = d.rfind(b"Microsoft Time-Stamp PCA0\x1e\x17\r"); i = d.rfind(b"\x30\x82\x04\xc3\x30\x82\x03\xab", 0, k); return np.frombuffer(d[i:i+1223], "u1").astype(float)
R, W = cert(sys.argv[2]), cert(sys.argv[3]); c = lambda a, b: float(np.corrcoef(a, b)[0, 1]); at = lambda t0, r, i: np.interp((t0-T0+i/r)*sr, np.arange(len(x)), x)
i = np.arange(0, 900); best = max((c(at(t, r, i), R[i]), t, r) for r in np.arange(4416, 4422.6, .5) for t in np.arange(3198.05, 3198.12, 2e-5)); print("place fitted on bytes 0 to 900: %.4f s, %.1f bytes a second, likeness %.3f" % (best[1], best[2], best[0]))
j = np.arange(967, 1170); v = at(best[1], best[2], j); g = np.random.default_rng(5); sh = [c(v, g.permutation(R[j])) for _ in range(10000)]
print("seal, %d random bytes: likeness %.3f | other file's seal %.3f | backwards %.3f | largest of 10,000 shuffles %.3f" % (len(j), c(v, R[j]), c(v, W[j]), c(v, R[j][::-1]), max(np.abs(sh))))
