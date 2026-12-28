"""The lead's own check: how far one side minus the other brings BRINE 0's hidden recording out of the hiss, in our copy and in tomasf's WAV.
python3 -B analysis/side-difference/lead_check.py FILE..."""
import sys, subprocess, numpy as np
R = 8000
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "130", "-t", "14", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)
    n = 512; w = np.hanning(n)[:, None]; S = np.stack([np.fft.rfft(x[i:i+n] * w, axis=0) for i in range(0, len(x) - n, 128)]); fr = np.fft.rfftfreq(n, 1/R); b = (fr > 300) & (fr < 1200)
    L, Q = S[:, b, 0], S[:, b, 1]; g = (L * Q.conj()).sum(0) / (abs(Q) ** 2).sum(0); D = L - g * Q
    lv = lambda Z: 10 * np.log10((abs(Z) ** 2).mean(1) + 1e-20); d, p = lv(D), lv(L)
    print(f.split("/")[-1], "| plain side: loud moments over quiet ones %.1f dB" % (np.percentile(p, 95) - np.percentile(p, 20)), "| after subtracting: %.1f dB" % (np.percentile(d, 95) - np.percentile(d, 20)), "| hiss removed by %.1f dB" % (np.median(p) - np.median(d)))
print("\nFitted again only on moments without the recording (the quietest half after the first fit), three times over:")
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "132", "-t", "8", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)
    S = np.stack([np.fft.rfft(x[i:i+n] * w, axis=0) for i in range(0, len(x) - n, 128)]); L, Q = S[:, b, 0], S[:, b, 1]; k = np.ones(len(L), bool)
    for _ in range(4):
        g = (L * Q.conj())[k].sum(0) / (abs(Q) ** 2)[k].sum(0); d = lv(L - g * Q); k = d <= np.median(d)
    p = lv(L); print(f.split("/")[-1], "| loudest moments over quietest quarter, after subtracting: %.1f dB (95th percentile), %.1f dB (loudest)" % (np.percentile(d, 95) - np.percentile(d, 25), d.max() - np.percentile(d, 25)), "| hiss removed %.1f dB" % (np.percentile(p, 25) - np.percentile(d, 25)))
