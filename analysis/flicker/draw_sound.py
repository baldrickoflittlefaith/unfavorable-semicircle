"""The quiet sound beside the flicker in CRIMP and RECOVER.   python3 draw_sound.py CRIMP RECOVER OUT.png"""
import subprocess, sys
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

def left(p):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-vn", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.convolve(np.frombuffer(b, "f4")[::2], np.ones(100) / 100, "same")[::20]        # 2,205 values a second

c, r = left(sys.argv[1]), left(sys.argv[2]); k = round((4.0147 - .1) * 2205); n = int(.655 * 2205); t = np.arange(n) / 2205
fig, a = plt.subplots(figsize=(11, 4.6), facecolor="#0c0c0c"); a.set_facecolor("#0c0c0c")
a.plot(t, c[:n], color="#f0a030", lw=1.6); a.plot(t, r[k:k + n] - .006, color="#5aa9e6", lw=1.6)
a.text(.40, .0545, "CRIMP, from its start", color="#f0a030", fontsize=13, ha="right"); a.text(.65, .038, "RECOVER, from 3.915 s (drawn 0.006 lower)", color="#5aa9e6", fontsize=13, ha="right")
a.axvline(.1, color="#777", ls="--", lw=1); a.text(.107, .062, "compared from here", color="#bbb", fontsize=11)
a.set_ylim(.022, .066); a.set_xlim(0, .66); a.set_xlabel("seconds of CRIMP", color="#eee", fontsize=12); a.set_ylabel("height of the left channel, 1 is full scale", color="#eee", fontsize=11); a.tick_params(colors="#ccc")
for s in a.spines.values(): s.set_color("#555")
fig.tight_layout(); fig.savefig(sys.argv[3], dpi=90, facecolor="#0c0c0c")
