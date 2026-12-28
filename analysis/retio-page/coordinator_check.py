"""coordinator_check.py RECORD OTHER : written apart. Is the 1922 record in RETIO's sound? RECORD and OTHER are sound files (the record; another record of the time as control).
Band 150 to 650 Hz at 4,000 samples a second. Forty pieces of 3 s of RETIO are slid over the whole record; the place with the highest absolute normalised correlation is kept. If the record is in the sound, the places lie on one line: place in the record = time in RETIO + a constant. Speed 1 only."""
import sys, numpy as np, subprocess, glob
from scipy.signal import butter, sosfiltfilt, fftconvolve
def rd(f): x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","4000","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float); return sosfiltfilt(butter(4, (150, 650), "band", fs=4000, output="sos"), x)
R = rd([g for g in glob.glob("one-offs/second-channel/*RETIO*") if g.endswith((".webm", ".mp4", ".mkv"))][0]); print("RETIO %.1f s" % (len(R)/4000))
for nm, f in zip(("the record", "control"), sys.argv[1:]):
    M = rd(f); c = np.r_[0, np.cumsum(M**2)]; d, v = [], []
    for t in np.linspace(2, len(R)/4000-6, 40):
        a = int(t*4000); w = R[a:a+12000]; r = fftconvolve(M, w[::-1], "valid")/np.sqrt((c[12000:]-c[:-12000])*(w**2).sum()+1e-9); i = int(np.abs(r).argmax()); d.append(i/4000-a/4000); v.append(abs(r[i]))
    d, v = np.array(d), np.array(v); m = max(((np.abs(d-x) < .01).sum(), x) for x in d); print("%s: %d of 40 pieces at one constant distance (%.4f s); their likeness %.2f to %.2f; likeness of all, median %.2f" % (nm, m[0], m[1], v[np.abs(d-m[1]) < .01].min(), v[np.abs(d-m[1]) < .01].max(), np.median(v)))
