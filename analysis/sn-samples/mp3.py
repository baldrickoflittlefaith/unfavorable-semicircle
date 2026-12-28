"""mp3.py : the best matches side by side. The faster sound is slowed (as a tape) to the speed of the other, then: first, second, first, second ... Nothing else is changed but loudness and the lowest rumble."""
from lib import *; from scipy.signal import resample, butter, sosfilt; R = 44100
def part(k, c, t, secs, q, top):
    sr = SR[k[:2]]; p = .05; x = np.asarray(load(k)[int((t - p) * sr):int((t + secs + p) * sr), c], float); y = resample(x, int(len(x) * q * R / sr)); y = sosfilt(butter(2, 50, "high", fs=R, output="sos"), y - y.mean()); y = sosfilt(butter(6, top, "low", fs=R, output="sos"), y); k = int(p * q * R); y = y[k:-k]; n = 300; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return .13 * y / np.sqrt((y * y).mean())
def make(name, A, B, q, d, top):
    a, b = part(*A, d, q, top), part(*B, d * q, 1., top); g, G = np.zeros(int(.25 * R)), np.zeros(int(.7 * R)); z = np.concatenate([np.r_[a, g, b, G] for _ in range(6)]).clip(-1, 1).astype(np.float32); f = f"{H}/{name}.mp3"
    subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "pipe:0", "-b:a", "128k", f], input=z.tobytes(), check=True); print(name, "%.1f s" % (len(z) / R), os.path.getsize(f) // 1000, "kB")
make("belt2-slowed-14-semitones-then-belt2", ("BE12", 0, 328.15), ("BE12", 0, 365.452 - .05 * 2.2449), 2 ** (14 / 12), .2, 2000)
make("brother32-slowed-then-belt14", ("BR32", 0, 1.11), ("BE14", 0, 68.438 - .04 * 1.4373), 1.4373, .25, 1600)
make("brother32-slowed-5-semitones-then-brother32", ("BR32", 0, 1.11), ("BR32", 0, 44.622 - .04 * 1.3348), 2 ** (5 / 12), .38, 1700)
