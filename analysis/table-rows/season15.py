"""season15.py WORK: writes the 91 noises of season 15's list (analysis/season15/inputs/noise.pkl) as sound files, name = first 8 signs of the stream's MD5, with its label."""
import sys, pickle, pathlib, subprocess, numpy as np
W = pathlib.Path(sys.argv[1])/"noises"; W.mkdir(exist_ok=True, parents=True)
for k, v in pickle.load(open(pathlib.Path(__file__).resolve().parents[1]/"season15/inputs/noise.pkl", "rb")).items():
    a = np.clip(np.round(v["a"]*32768), -32768, 32767).astype("<i2"); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "s16le", "-ar", str(v["sr"]), "-ac", str(a.shape[1]), "-i", "-", "-c:a", "flac", str(W/f"{k[:8]}_{v['label'].replace(' ', '-')}.flac")], input=a.tobytes(), check=True)
