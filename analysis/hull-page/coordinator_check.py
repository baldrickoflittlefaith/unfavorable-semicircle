"""coordinator_check.py : written apart. 1) Do HULL's pictures change on every fourth frame? 2) Is there a line at 1,829.725 Hz in the two single parts of the sound, and is it weak where they overlap?"""
import numpy as np, subprocess, glob
f = [g for g in glob.glob("one-offs/second-channel/*HULL*") if g.endswith((".webm",".mp4",".mkv"))][0]
w, h, r = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")[:3]
v = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout, np.uint8).reshape(-1, int(h), int(w)).astype(float)
d = np.abs(np.diff(v, axis=0)).mean((1, 2)); print(w, "x", h, r, "frames", len(v))
for n in (20, 33, 50, 80):
    k = np.argsort(d)[::-1][:n]+1; print("largest %d changes, by frame number modulo 4: %s; modulo 3: %s; modulo 5: %s" % (n, np.bincount(k % 4, minlength=4), np.bincount(k % 3, minlength=3), np.bincount(k % 5, minlength=5)))
print("mean change by frame number modulo 4:", np.round([d[(np.arange(1, len(d)+1) % 4) == i].mean() for i in range(4)], 2))
R = 44100; x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float); print("sound %.2f s" % (len(x)/R))
for a, e in ((1, 11.9), (12.3, 15.7), (16.1, len(x)/R-.3)):
    p = x[int(a*R):int(e*R)]; N = 1 << 23; S = np.abs(np.fft.rfft(p*np.hanning(len(p)), N)); hz = np.arange(len(S))*R/N; q = (hz > 1780) & (hz < 1880); i = S[q].argmax(); print("%.1f to %.1f s: highest line from 1,780 to 1,880 Hz at %.3f, %.1f times the median; at 1829.725: %.1f times" % (a, e, hz[q][i], S[q][i]/np.median(S[q]), S[q][np.abs(hz[q]-1829.725) < .15].max()/np.median(S[q])))
