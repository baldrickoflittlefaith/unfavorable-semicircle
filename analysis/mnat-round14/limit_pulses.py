"""Test 7: the pulses of LIMIT's tone near 387 Hz, right channel of the WebM. Run with a Python that has scipy: python -B limit_pulses.py"""
import subprocess, glob, numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert, find_peaks
SR = 4000; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "2200", "-i", glob.glob("one-offs/second-channel/LIMIT-*.webm")[0], "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2)[:, 1].astype(float)
b = sosfiltfilt(butter(4, (330, 440), "band", fs=SR, output="sos"), x); e = np.abs(hilbert(b)); e = sosfiltfilt(butter(3, 45, fs=SR, output="sos"), e); q = SR // 10
lv = np.sqrt((b[:len(b) // q * q].reshape(-1, q) ** 2).mean(1)); on = lv > lv.max() * .02; on = np.convolve(on, np.ones(5), "same") > 0; ed = np.flatnonzero(np.diff(np.r_[0, on, 0])); tot = 0
print("sounds with the tone (over 2% of its strongest level), pauses under 0.5 s joined")
for a, c in zip(ed[::2], ed[1::2]):
    y = e[a * q:c * q]; z = b[a * q:c * q]
    if len(y) < SR: continue
    S = np.abs(np.fft.rfft(z * np.hanning(len(z)), 1 << 18)); f = np.fft.rfftfreq(1 << 18, 1 / SR); tone = f[S.argmax()]
    m = y - np.convolve(y, np.ones(SR // 4) / (SR // 4), "same"); M = np.abs(np.fft.rfft(m * np.hanning(len(m)), 1 << 18)); g = (f > 1) & (f < 40); k = f[g][M[g].argmax()]; depth = M[g].max() / np.median(M[g])
    pk, _ = find_peaks(y, prominence=.3 * np.quantile(y, .95), distance=int(.02 * SR)); d = np.diff(pk) / SR; tot += len(pk)
    fit = np.polyval(np.polyfit(np.arange(len(d)), d, 2), np.arange(len(d))) if len(d) > 5 else d; off = np.abs(d / fit - 1) if len(d) > 5 else np.zeros(1)
    print(f"  {2200 + a / 10:7.1f} to {2200 + c / 10:7.1f} s: tone {tone:.1f} Hz, strongest beat {k:.2f} a second ({depth:.0f} x middle); pulses {len(pk)}, distances " + (f"{np.quantile(d,.1):.3f} / {np.median(d):.3f} / {np.quantile(d,.9):.3f} s, within 10% of a smooth line {(off < .1).mean():.0%}" if len(d) else ""))
print("pulses in all:", tot)
