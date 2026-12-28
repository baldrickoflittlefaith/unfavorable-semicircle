"""mix.py OUT.f32 LOCK.f32 FILE_H FILE_D RATE : a made mixture, slowed by libsoxr, coded in Opus (RATE chosen so that the file has about LOCK's 189 kb/s) with LOCK's own right side, and decoded. Left side only is kept."""
import sys, subprocess, os; from os.path import dirname, abspath; sys.path.insert(0, dirname(abspath(__file__))); from joint import *
out, lock, fh, fd = sys.argv[1:5]; N = int(1644.7 * R); A = .0067
def slow(z, rate, cut, start):
    v = z.astype(np.float32) - 128; f = np.fft.rfft(v); f[int(len(f) * cut):] = 0; v = np.fft.irfft(f, len(v)).astype("<f4") if cut < .9 else v
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-", "-af", f"aresample={R}:resampler=soxr:precision=28", "-f", "f32le", "-"], input=v.tobytes(), capture_output=True, check=True).stdout, "<f4")
    x = np.zeros(N, np.float32); a = int(round(start * R)); y = y[:N - a]; x[a:a + len(y)] = y; return x
H = load(fh)[395212:395212 + 2470000]; D = load(fd)[:2420000]
x = np.empty((N, 2), "<f4"); x[:, 0] = np.clip(A * (slow(H, 1500, 1, CLOCK["H"][0]) + slow(D, 1468, .803, CLOCK["D"][0])), -1, 1); r = np.memmap(lock, "<f4", "r").reshape(-1, 2); x[:, 1] = r[:N, 1]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-c:a", "libopus", "-b:a", sys.argv[5], out + ".webm"], input=x.tobytes(), check=True); del x
y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", out + ".webm", "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4"); y.tofile(out); print("rate %.0f kb/s, %d samples" % (os.path.getsize(out + ".webm") * 8 / 1644.7 / 1000, len(y)))
