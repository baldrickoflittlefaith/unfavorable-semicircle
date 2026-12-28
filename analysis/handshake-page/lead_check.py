"""The lead's own check: slide two quarter-second pieces of the handshake (0 to 0.25 s and 0.28 to 0.53 s, from ZUFCHO's right side) along all 100 of DEPTH's sounds, 100 to 1,900 Hz. Beside it, the same pieces backwards. python3 -B lead_check.py"""
import glob, subprocess, numpy as np
R = 8000; rd = lambda f, m="1c": np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", m + ",highpass=f=100,lowpass=f=1900", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
z = rd("one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm", "pan=mono|c0=c1"); u = 2.81
def best(x, t): n = len(t); c = np.correlate(x, t, "valid"); cs = np.r_[0, np.cumsum(x * x)]; e = np.sqrt(np.maximum(cs[n:] - cs[:-n], 1e-9)); q = np.abs(c) / e / np.linalg.norm(t); q[e < .05 * e.max()] = 0; k = int(q.argmax()); return q[k], k / R
S = {f.split("/")[-1][:3]: rd(f, "pan=mono|c0=c0") for f in sorted(glob.glob("analysis/depth/sounds/*.flac"))}; print(len(S), "sounds")
for name, a, b in (("handshake 0.02 to 0.25 s", .02, .25), ("handshake 0.29 to 0.52 s", .29, .52)):
    t = z[int((u + a) * R):int((u + b) * R)]; r = sorted(((*best(x, t), k) for k, x in S.items()), reverse=True); w = max(best(x, t[::-1])[0] for x in S.values())
    print(name + ":", "; ".join("sound %s %.2f at %.2f s of %.2f" % (k, v, p, len(S[k]) / R) for v, p, k in r[:3]), "| backwards, best of all: %.2f" % w)
