"""Lead's check: is the whole frame repeated, with its dots, or only its colour? 6,000 frames from frame 6,000 on of each video. Each frame is compared with the one before, by place in the rhythm of six.
Colour: median over the picture, change in levels. Dots: pixels more than 25 levels from that median; overlap = dots in both / dots in either. A place is printed when the colour stands still there."""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",").split(",")
    W, H = int(q[0]), int(q[1]); n = 12000; p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    D = [[] for _ in range(6)]; O = [[] for _ in range(6)]; N = []; a = None
    for i in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if i < 5999 and n - i > 6001: continue
        x = np.frombuffer(b, "u1").reshape(-1, 3).astype(int); c = np.median(x, 0); d = np.abs(x - c).max(1) > 25; N.append(d.sum())
        if a is not None:
            D[i % 6].append(np.abs(c - a[0]).max()); u = (d | a[1]).sum()
            if u >= 3: O[i % 6].append((d & a[1]).sum() / u)
        a = (c, d)
    p.kill(); name = f.split("/")[-1][:26]
    print(f"{name:27s} {W}x{H}, dots a frame {np.mean(N):.1f} | colour change by place:", " ".join("%.2f" % np.mean(v) for v in D), "| share unchanged:", " ".join("%.2f" % np.mean(np.array(v) == 0) for v in D), "| dots overlap:", " ".join("%.2f" % np.mean(v) if v else "-" for v in O))
