"""lead_check.py VIDEO : the lead's own check that a row in BELT 20 is 68 one-byte numbers, from the raw wave, without the agent's filter or fit.
Said beforehand. If each height is one byte, the second byte of the position (place 29 of 68) rises evenly over the 141 rows, by the sum of all sizes / 256 (about 168 levels of 256), and the first byte (place 28) runs through its range
about once a row, unrelated to it: |r| < 0.3 between them. If each height were a two-byte number, place 28 and 29 would be one number: both would rise together, r near 1. Any start within 2 bytes and row lengths within 0.01% are allowed for both."""
import subprocess, sys, numpy as np
sr = 48000; t0 = 274.0; a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", "2", "-i", sys.argv[1], "-ac", "2", "-ar", str(sr*8), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2)[:, 0]
T = .0052625; best = None
for s in np.arange(274.40, 274.52, T/68/4):
    k = (((s-t0)+T*(np.arange(141)[:, None]+(np.arange(68)[None]+.5)/68))*sr*8).round().astype(int); V = a[k]; x = np.arange(141.)
    r = np.array([np.corrcoef(x, V[:, c])[0, 1] for c in range(68)]); c = int(np.nanargmax(r))
    if best is None or r[c] > best[0]: best = (r[c], s, c, V)
r, s, c, V = best; q = np.percentile(abs(V), 99.5)/127
print(f"steadiest rise: start {s:.5f}, place {c}, r with the row number {r:.3f}")
for d in range(-6, 4): v = V[:, (c+d) % 68]; print(f"place {d:+d} from it: r with the rise {np.corrcoef(v, V[:, c])[0, 1]:+.2f}, spread {v.std()/q:5.1f}, first ten rows {v[:10].mean()/q:+6.1f}, last ten {v[-10:].mean()/q:+6.1f}")
