"""coordinator_check.py : written apart. FOLD's shades, first frame, row lengths and pulses, from the saved video.  python -B analysis/fold-page/coordinator_check.py"""
import numpy as np, subprocess, glob
f = [g for g in glob.glob("one-offs/second-channel/*FOLD*") if g.endswith((".webm", ".mp4", ".mkv"))][0]
w, h = map(int, subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")[:2])
v = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3)
c = np.median(v[:, h//4:3*h//4, w//4:3*w//4].reshape(len(v), -1, 3), 1); print("frames", len(v), "size", w, h, "| largest difference, frames 0 and 1:", np.abs(v[0].astype(int)-v[1]).max(), "| 1 and 2:", np.abs(v[1].astype(int)-v[2]).max())
c = c[1:]; s = c.max(1)-c.min(1); g = c.mean(1)
for m in (10, 20, 30): print("spread of colour over", m, ":", (s > m).sum(), "coloured | white (over 245)", ((s <= m) & (g > 245)).sum(), "black (under 10)", ((s <= m) & (g < 10)).sum(), "grey", ((s <= m) & (g <= 245) & (g >= 10)).sum(), "| first coloured frame", int(np.argmax(s > m)))
b = g-g.mean(); r = sorted(((np.corrcoef(b[:-d], b[d:])[0, 1], d) for d in range(5, 555)))[::-1]; print("best row lengths", [(d, round(float(x), 3)) for x, d in r[:5]], "| 37:", round(float(np.corrcoef(b[:-37], b[37:])[0, 1]), 3))
rng = np.random.default_rng(3); q = [max(np.corrcoef(p[:-d], p[d:])[0, 1] for d in range(5, 555)) for p in (rng.permutation(b) for _ in range(200))]; print("random orders at least as high: %.3f" % np.mean(np.array(q) >= r[0][0]))
a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout, np.float32); e = np.sqrt(np.convolve(a**2, np.ones(80)/80, "same"))[::40]
print("sound", round(len(a)/8000, 2), "s; loudness by second:", " ".join("%.2f" % e[i*200:i*200+200].mean() for i in range(len(a)//8000)))
on = e > .35*np.percentile(e, 95); st = np.flatnonzero(np.diff(on.astype(int)) == 1)/200; keep = [st[0]]
for t in st[1:]:
    if t-keep[-1] > .3: keep.append(t)
print("starts of loud passages:", " ".join("%.2f" % t for t in keep))
