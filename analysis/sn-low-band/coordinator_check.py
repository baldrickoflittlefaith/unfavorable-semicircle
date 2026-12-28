"""coordinator_check.py : written apart. Long-term spectrum of every ⊕BROTHER soundtrack, both sides (first 6 minutes), in steps of 1/24 octave.
1. Level at 430 to 480 Hz against the mean of 300 to 360 and 560 to 620 Hz, and the deepest place between 380 and 560 Hz. The same for ⊕RATE and for ⊕BELT 2, 5, 9.
2. ⊕RATE sped up 1.132 times is the recording of ⊕BROTHER 16: the level of the left side of 16 minus that of ⊕RATE at pitches 1.132 times lower, over the whole length of both."""
import subprocess, glob, re, numpy as np
from scipy.signal import welch
def spec(f, ch, T=360):
    x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-t",str(T),"-i",f,"-ac","2","-ar","11025","-f","s16le","-"],capture_output=True).stdout,"<i2").reshape(-1,2)[:,ch].astype(float); return welch(x, 11025, nperseg=8192)
g = 50*2**(np.arange(0, 24*5.6)/24)
def lev(f, p, s=1.0): return np.array([10*np.log10(p[(f >= a/s*2**(-1/48)) & (f < a/s*2**(1/48))].mean()+1e-9) if ((f >= a/s*2**(-1/48)) & (f < a/s*2**(1/48))).any() else np.nan for a in g])
m = lambda L, a, b: np.nanmean(L[(g >= a) & (g <= b)])
F = sorted(glob.glob("stabilitory-newing-BROTHER/*.webm")+glob.glob("stabilitory-newing-BROTHER/*.mp4")); seen = set(); L16 = None
rest = ["one-offs/stabilitory-newing/RATE.webm"]+sorted(f for f in glob.glob("*/*BELT*.webm") if re.search(r"BELT (2|5|9)-", f))
for f in F+rest:
    n = re.sub(r"-[\w-]{11}\.\w+$", "", f.split("/")[-1]); 
    if n in seen: continue
    seen.add(n); o = []
    for ch in (0, 1):
        L = lev(*spec(f, ch)); w = (g >= 380) & (g <= 560); o.append("%.1f dB, lowest at %.0f Hz" % (m(L, 430, 480)-(m(L, 300, 360)+m(L, 560, 620))/2, g[w][np.nanargmin(L[w])]))
    print(n, "| left", o[0], "| right", o[1], flush=True)
    if n.endswith("BROTHER 16"): B16 = f
    if "RATE" in n: RT = f
a = lev(*spec(B16, 0, 4000)); b = lev(*spec(RT, 0, 4000), 1.132); d = a-b; d -= m(d, 200, 350)
print("BROTHER 16 minus RATE:", " ".join("%.0f:%+.0f" % (x, y) for x, y in list(zip(g, d))[24::4] if x < 2600))
