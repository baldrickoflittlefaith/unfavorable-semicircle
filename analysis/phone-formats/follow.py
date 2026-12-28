"""follow.py WORK PROJECT ID SIDE RATE [START SECONDS] : rule F2 and F3 for one sound and point rate. Also run on our own VOX and other test sounds with ID = file name in WORK/snd."""
import sys, subprocess, os, numpy as np; from detect import *
W, PR, i, side, r = sys.argv[1:6]; r = float(r); t, d = (float(a) for a in (sys.argv[6:8] or (0, 60))); lib(W+"/adpcm.so")
if os.path.exists(f"{W}/snd/{i}.npy"): x = np.load(f"{W}/snd/{i}.npy").astype(float)/32768; q = 44100
else:
    l = [l.rstrip("\n").split("\t") for l in open(H+"/list.tsv") if l.startswith(i)][0]; ch = min(2, int(l[4])); q = 48000 if "opus" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name", "-of", "csv=p=0", PR+"/"+l[5]], capture_output=True, text=True).stdout or "RESET" in l[2] else 44100
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", PR+"/"+l[5], "-t", str(d), "-map", "0:a:0", "-ac", str(ch), "-ar", str(q), "-f", "s16le", "-"], capture_output=True).stdout, "<i2").reshape(-1, ch)[:, 1 if side == "R" else 0].astype(float)/32768
u = 8; y = resample_poly(x, u, 1); FS = q*u
def m(p):
    a, b = np.percentile(p, [.2, 99.8]); s = np.abs(np.diff(p))/(b-a); h = (p-a)/(b-a); return (s > .75).sum()/max(1, (s > .4).sum()), int(((s > .64) & (s < .72)).sum()), int((s > .4).sum()), (h < .015).mean(), (h > .985).mean(), np.histogram(np.clip(h, 0, .999), 8, (0, 1))[0]/len(h), (s > .85).sum()/max(1, ((s > .6) & (s < .8)).sum())
P = [read(y, FS, r, ph/40) for ph in range(40)]; half = lambda p, k: p[:len(p)//2] if k == 0 else p[len(p)//2:]
b = min(range(40), key=lambda k: m(half(P[k], 0))[0]); s = m(half(P[b], 1)); v = V(half(P[b], 1)); vv = [V(half(p, 1), 8)[0] for p in P[::8]]
print(i, side, "%.2f a second, from %.0f s" % (r, t), "| best place %.3f" % (b/40), "| second half: steps over 75%% among those over 40%%: %.4f of %d; steps 64-72%%: %d; V %.3f (other places %s)" % (s[0], s[2], s[1], v[0], " ".join("%.2f" % a for a in vv)), "| at the end stops %.3f %.3f | heights by eighths %s | wraps %.2f" % (s[3], s[4], " ".join("%.2f" % a for a in s[5]), s[6]), flush=True)
