"""The joined stretches with the hum and hiss turned down, by denoise() from analysis/voice-hunt/vlib.py, as for clip 09-574016-twelve-words-cleaned. All stretches go through it together, so the hum is judged over 36 s.
python -B soften.py CLEANDIR OUTDIR"""
import sys, pathlib, subprocess, numpy as np; from scipy.signal import resample_poly
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"voice-hunt")); import vlib
torch = vlib.torch; F = sorted(pathlib.Path(sys.argv[1]).glob("*.joined.npy")); X = [resample_poly(np.load(f), 160, 441).astype(np.float32) for f in F]
X = [x/np.sqrt((x**2).mean()) for x in X]; y = vlib.denoise(torch.from_numpy(np.concatenate(X))[None].to("cuda"))[0].cpu().numpy(); p = 0
for f, x in zip(F, X):
    z = y[p:p+len(x)]; p += len(x); z = z*.8*32767/np.percentile(np.abs(z), 99.9)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "16000", "-ac", "1", "-i", "-", "-b:a", "96k", f"{sys.argv[2]}/{f.name.split('.')[0]}-joined-cleaned.mp3"], input=np.clip(z, -32768, 32767).astype("<i2").tobytes())
