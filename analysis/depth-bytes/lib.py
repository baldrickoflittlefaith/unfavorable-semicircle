"""Shared by the scripts of this folder. Run from anywhere; the archive is only read."""
import pathlib, subprocess, numpy as np, scipy.fft as sf
from scipy.ndimage import median_filter, uniform_filter1d
P = pathlib.Path(__file__).resolve().parents[2]; H = pathlib.Path(__file__).resolve().parent; R = 44100; G = 1.6817
WAV = P/"sources/web-finds/tomasf.se/20250820222836_BRINE0.wav"; T5 = P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"
RUNS = [[37, 36, 45, 51, 52, 95, 26, 71, 48, 6, 1], [18, 82, 30, 97, 13, 68], [76, 54, 39, 34], [56, 64, 38, 60, 50], [11, 47]]
ON = [(33.85, 35.40), (105.20, 106.75), (134.65, 137.25)]; OFF = [(60., 61.55), (80., 81.55), (160., 162.6)]
def load(f, ss=0, t=None, ch=2, sr=R):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).T.astype("f8")
def video(n): return next((P/"brine").glob(f"BRINE {n}-*.webm"))
def cut(k): x = load(P/f"analysis/depth/sounds/{k:03d}.flac", ch=1)[0]; return x[int(.1*R):int(2.15*R)]
