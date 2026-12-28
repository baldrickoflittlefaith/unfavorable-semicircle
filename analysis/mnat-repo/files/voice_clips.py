"""voice_clips.py : saves the eight places cleaned by voices.py (run that first) as clips, and one drawing. Only the band 30 to 3,000 Hz is kept and the loudness set, the same for all. ORDER as in voice.py."""
from common import *
sys.path.insert(0, ROOT + "/analysis/depth-brine-mp4"); import lib
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); D = {}
for p, (n, on, off) in lib.PL.items():
    y = lib.bp(np.load(f"/tmp/ufsc_voice_{p}.npy")[3], 30, 3000); y = y[int(.75 * 44100):int((off - on + 1.25) * 44100)]; k = int(.05 * 44100); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k)
    y = y * .1 / np.sqrt((y * y).mean()); y *= min(1, .89 / np.abs(y).max()); name = f"BRINE-{n}-at-{int(on // 60)}m{int(on % 60):02d}s.mp3"; D[p] = y; print(name, f"{len(y) / 44100:.2f} s, peak {20 * np.log10(np.abs(y).max()):.1f} dB")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-map_metadata", "-1", "-b:a", "128k", f"{H}/clips/{name}"], input=y.astype("<f4").tobytes(), check=True)
old = sound(ROOT + "/analysis/depth-brine-mp4/clips/BRINE-2-at-1m44s.mp3", 44100, channels=1)[:, 0]; w = lib.webm(2)[1]; on = lib.PL["B2"][1]; raw = w[int((on - .25) * 44100):][:len(old)]
plt.rcParams.update({"font.size": 25}); f, ax = plt.subplots(3, 1, figsize=(10, 11), dpi=100, sharex=True)
for a, (x, t) in zip(ax, ((raw, "As posted, right side"), (old, "Left side subtracted, copies joined"), (D["B2"], "Library's bytes subtracted"))):
    s, fr, tt, im = a.specgram(x / np.sqrt((x * x).mean()), NFFT=2048, noverlap=1792, Fs=44100, cmap="magma", vmin=-85, vmax=-22); a.set_ylim(0, 1700); a.set_yticks([0, 500, 1000, 1500]); a.set_title(t, fontsize=26); a.set_ylabel("Pitch, Hz")
ax[-1].set_xlabel("Seconds"); f.tight_layout(); f.savefig(H + "/brine-voice.png")
