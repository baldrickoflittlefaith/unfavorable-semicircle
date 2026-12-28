"""pauses.py LOCKVIDEO : is the right side of LOCK present under the voice, in the pauses between the letters? Loudness of both sides and likeness of the right side with itself one repeat (0.24615 s) later, in steps of 0.25 s."""
import sys, subprocess, numpy as np
sr = 8000; a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "60", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2).astype(float); P = 1969
db = lambda x: 20*np.log10(x.std()+1e-9); print("time  left dB  right dB  right against one repeat later | right without the repeat, dB")
for t in np.arange(24.5, 36.5, .25):
    i = int(t*sr); x, y = a[i:i+P, 1], a[i+P:i+2*P, 1]; k = (x@y)/(x@x); print(f"{t:6.2f} {db(a[i:i+2000,0]):7.1f} {db(a[i:i+2000,1]):7.1f} {np.corrcoef(x, y)[0,1]:7.2f}")
