"""DIAGONAL: does the sound change only at the ticks of a clock of 802.1085 a second? The squared step from sample to sample is summed against a wave of each rate. The rate is found in the first half
of the part with sound and used in the second. Run: python3 diagonal_clock.py VIDEO"""
import subprocess, sys, numpy as np
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-vn", "-ac", "1", "-f", "f32le", "-t", "215", "-"], capture_output=True).stdout; x = np.frombuffer(r, "<f4").astype(float); probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", sys.argv[1]], capture_output=True, text=True).stdout.strip(); sr = int(probe)
on = np.where(np.abs(x) > .01)[0]; print("rate of the file", sr, "; sound from %.2f to %.2f s" % (on[0] / sr, on[-1] / sr)); x = x[on[0]:on[-1]]; d = np.diff(x) ** 2; d = np.minimum(d, np.percentile(d, 99.9)); h = len(d) // 2
def spec(y): Y = np.abs(np.fft.rfft(y - y.mean(), 4 * len(y))); return np.fft.rfftfreq(4 * len(y), 1 / sr), Y
for n, y in (("first half", d[:h]), ("second half", d[h:]), ("all", d)):
    f, Y = spec(y); k = (f > 300) & (f < 6000); F, Z = f[k], Y[k]; i = np.argsort(Z)[::-1]; got = []
    for j in i:
        if all(abs(F[j] - g) > 1 for g, _ in got): got.append((F[j], Z[j] / np.median(Z)))
        if len(got) == 6: break
    print(n, "strongest rates, times the usual level:", [(round(a, 4), round(b, 1)) for a, b in got])
