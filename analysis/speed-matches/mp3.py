"""PYTHON -I mp3.py : the two parts of a match, one after the other, at the same speed. DC and the lowest rumble taken out, loudness evened."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; from scipy.signal import resample, butter, sosfilt
def part(it, a, secs, r, c=0, cut=30):
    """secs seconds from a, played r times as long (tape)."""
    x = read(it, a, secs, 44100)[:, c].astype(float); y = resample(x, int(len(x)*r)); y = sosfilt(butter(2, cut, "high", fs=44100, output="sos"), y-y.mean()); n = 400; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return .12*y/np.sqrt((y*y).mean())
def join(name, *p):
    z = np.concatenate([np.r_[q, np.zeros(33075)] for q in p]).clip(-1, 1).astype(np.float32); f = f"{H}/{name}.mp3"
    subprocess.run(["ffmpeg", "-nostdin" if False else "-hide_banner", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "128k", f], input=z.tobytes(), check=True); print(name, len(z)/44100, os.path.getsize(f)//1000, "kB")
if __name__ == "__main__":
    g = {i[1]: i for i in items()}
    join("clean-3rd-then-4th-sped-up-4", part(g["CLEAN 0"], 10.57, 10.56, 1), part(g["CLEAN 0"], 42.23, 42.24, 1/4.0013))
    join("clean-4th-then-last-sped-up-7.8", part(g["CLEAN 0"], 42.23, 12, 1), part(g["CLEAN 0"], 725.38, 12*7.81, 1/7.81))
    join("delock-then-redloc-sped-up-1.52", part(g["DELOCK"], 85, 15, 1, cut=120), part(g["REDLOC"], 132.63, 22.83, 1/1.522, cut=120))
