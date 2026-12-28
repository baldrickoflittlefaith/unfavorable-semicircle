"""Do H.264 and VP8 change the marks? One line picture as corner and as two states, one colour a frame, 50 x 50 pixels, 30 a second.
python -B analysis/brother-corner/compress.py SCRATCH > analysis/brother-corner/compress.txt"""
import sys, subprocess, os; sys.path.insert(0, "analysis/brother-corner")
import numpy as np, measure as ms, methods as mt, pictures as pc
D = sys.argv[1]; I = pc.lines(12); V = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1"]
for n, J in (("corner, one state", mt.corner(I, 150)), ("two states", mt.corner(pc.changed(I, 51), 150, state=I))):
    J = np.clip(np.round(J), 0, 255).astype(np.uint8); print(n, "\n   before:", ms.line(ms.marks(J))); a, b = f"{D}/a.mp4", f"{D}/b.webm"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", a], stdin=subprocess.PIPE)
    for row in J: p.stdin.write(np.broadcast_to(row[:, None, None], (512, 50, 50, 3)).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(V + ["-i", a, "-c:v", "libvpx", "-threads", "1", "-deadline", "realtime", "-cpu-used", "4", "-b:v", "70k", "-crf", "10", b], check=True, stdin=subprocess.DEVNULL)
    for f in (a, b):
        q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-fps_mode", "passthrough", "-vf", "crop=26:26:12:12,scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
        K = np.frombuffer(q, np.uint8).reshape(512, 512, 3).astype(int); e = abs(K - J).max(2); print("   after", "H.264:" if f == a else "H.264 and VP8:", f"{os.path.getsize(f) * 8 / (262144 / 30) / 1000:.0f} kbit/s, colours off by more than 5: {(e > 5).mean():.4f},", ms.line(ms.marks(K)), flush=True)
        if f == a: continue
        os.remove(a); os.remove(b)
