"""Lead's check of two statements: (1) the grey marks near the top left stand in columns 9, 18, 27, 36 of rows 1 to 4; the pixel at the end of row 3 before the second word is green.
(2) the sounds at 8:04 and 20:40 are one recording.   python3 lead_check.py VIDEO"""
import sys, subprocess, numpy as np
f = sys.argv[1]
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-t", "300", "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=20:20,format=gbrp", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
p = np.frombuffer(r, np.uint8).reshape(-1, 3, 400); c = np.median(p, 2)[:, [2, 0, 1]].astype(int); W = 699
rep = [round(float((np.abs(np.diff(c, axis=0)).max(1)[k::6] < 6).mean()), 2) for k in range(6)]; k = int(np.argmax(rep)); print("share of frames equal to the one before, by place in six:", rep)
q = c[[i for i in range(len(c)) if (i - 1) % 6 != k]]
print("rows 1 to 6, columns 1 to 60: # black, . white, g grey, c coloured")
for y in range(6): print(y + 1, "".join("#" if m.max() < 40 else "." if m.min() > 215 else "g" if np.ptp(m) < 25 else "c" for m in q[y * W:y * W + 60]), "| last pixel of the row", q[y * W + W - 1].tolist())
def snd(a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def cut(a): k = np.flatnonzero(np.abs(a) > .02 * np.abs(a).max()); return a[k[0]:k[-1] + 1]
def best(a, b):
    n = 1 << 21; s = np.fft.irfft(np.conj(np.fft.rfft(a, n)) * np.fft.rfft(b, n), n); return round(float(np.abs(s).max() / np.sqrt((a @ a) * (b @ b))), 3)
A, B = cut(snd(480, 20)), cut(snd(1236, 20)); print(f"sounds near 8:04 and 20:40, {len(A) / 24000:.2f} and {len(B) / 24000:.2f} s: likeness {best(A, B)}; one backwards {best(A[::-1], B)}")
