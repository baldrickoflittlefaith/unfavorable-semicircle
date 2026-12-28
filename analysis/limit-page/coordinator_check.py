"""coordinator_check.py LIMIT.webm : written apart from measure.py. Counts LIMIT's sounds in each channel, their loudness, the return of sounds 1 to 6, and sound 12 against the left side of number 16.
A sound: 10 ms blocks above -70 dB of full scale; gaps under 1 s are joined, sounds under 0.05 s dropped."""
import sys, subprocess, numpy as np
R = 16000
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",sys.argv[1],"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,"<f4").reshape(-1,2)
print("length %.2f s" % (len(x)/R)); B = R//100; S = {}
for c, n in ((0,"left"),(1,"right")):
    for lim in (-60, -70, -80):
        e = (x[:len(x)//B*B,c].reshape(-1,B)**2).mean(1); on = np.flatnonzero(10*np.log10(e+1e-12) > lim); s = []
        for i in on:
            if s and i-s[-1][1] <= 100: s[-1][1] = i
            else: s.append([i,i])
        s = [q for q in s if q[1]-q[0] >= 5]; print(n, "limit", lim, "dB:", len(s), "sounds")
        if lim == -70: S[c] = s
for c in S:
    for a,b in S[c]:
        v = x[a*B:(b+1)*B,c]; print("  %s %8.2f to %8.2f s, %6.2f s, %6.1f dB" % ("LR"[c], a/100, (b+1)/100, (b+1-a)/100, 10*np.log10((v**2).mean())))
