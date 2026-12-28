"""Lead's check, on BRINE videos the test did not use: no known bytes. The hiss is bytes at 5,000 a second; its loudness changes slowly with pitch, so a steep fall just under 2,500 Hz is the resampler's edge.
The level is a straight line fitted from 1,900 to 2,250 Hz. Calculated for libsoxr best: -3 dB at 2,376 Hz, -20 dB at 2,421. libsamplerate best 2,402 / 2,443; FFmpeg 2,418 / 2,690; libsoxr medium 2,034 / 2,239; libresample high 2,187 / 2,395."""
import subprocess, glob, numpy as np
from scipy.signal import welch
for n in (1, 2, 4, 5, 6, 7, 10, 11, 12, 13, 15):
    o = []
    for f in (glob.glob(f"brine/BRINE {n}-*.webm")[0], f"archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/♐BRINE {n}.mp4"):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4"); F, p = welch(x, 44100, nperseg=8192); d = 10 * np.log10(p + 1e-20)
        k = (F > 1900) & (F < 2250); a = np.polyfit(F[k], d[k], 1); r = d - np.polyval(a, F); r = np.convolve(r, np.ones(3) / 3, "same"); e = lambda v: np.interp(0, *(lambda i: ([-(r[i - 1] - v), -(r[i] - v)], [F[i - 1], F[i]]))(int(np.argmax((r < v) & (F > 2250))))); o.append(f"-3 dB at {e(-3):.0f}, -20 dB at {e(-20):.0f}")
    print(f"BRINE {n:2d} WebM {o[0]} Hz | MP4 {o[1]} Hz")
