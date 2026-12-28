"""Question 2: DIAGONAL's sides at one value a sample, and DIAGONAL's own wave 55 times as fast.   PY -B diag_sound.py WORK"""
import sys, subprocess, numpy as np
sys.argv = sys.argv[:2] + ["none"]
from diag_search import dec, sides, P, R
H = P / "analysis/sound-leads"; x = dec(next((P / "one-offs/second-channel").glob("*DIAGONAL*")), 44100, 1, "-t", "212")[0][441:int(210.02 * 44100)].astype("f8"); b, _ = sides(x, 44100); c = np.r_[0, np.cumsum(x)]; e = (np.arange(len(b) + 1) * 44100 / R).astype(int); m = np.diff(c[e]) / np.diff(e); s = b * 2. - 1; z = np.zeros(22050)
o = .3 * np.r_[s - s.mean(), z, m - m.mean()]; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "192k", str(H / "diagonal-55-times-as-fast-sides-then-wave.mp3")], input=o.astype("<f4").tobytes())
