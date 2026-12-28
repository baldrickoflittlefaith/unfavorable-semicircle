"""Encodes the visible picture of a video again (H.264, then VP8 at the video's own rate). It holds nothing under black before encoding.
  python3 remake.py VIDEO OUT.webm [first frames]
Flat videos (one color a frame): the visible ground plus every stray dot at 1.5 times its strength. Others: Y cut to 16 to 235."""
import os, re, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames, ground, size

PICTURES = ("RESQEN", "LONE", "HULL", "CRIMP", "REDLOC", "-vYet", "QUOT", "LIMIT", "SQEN", "MAX_TEND")  # mostly one shade, but the frame shows a drawing
def is_flat(p, Y): return not os.path.basename(p).lstrip("♐").startswith(PICTURES) and np.median(ground(Y)[2]) > .85

def rate(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "default=nw=1:nk=1", p], capture_output=True, text=True).stdout.strip()
    a, b = map(int, r.split("/")); f = a / b
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", p, "-map", "0:v:0", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    kb = int(re.search(r"video:\s*(\d+)", r)[1]); n = int(re.findall(r"frame=\s*(\d+)", r)[-1])
    return round(f), max(5, kb * 8.192 * f / n)

def coder(out, w, h, fps, kbit, codec="chain"):
    """Returns (pipe to write raw frames to, function that finishes)."""
    raw = ["-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-"]; base = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    vp = ["-c:v", "libvpx", "-b:v", f"{kbit:.0f}k", "-threads", "1", "-deadline", "good", "-cpu-used", "2", "-g", "128"]
    x = ["-c:v", "libx264", "-threads", "1", "-preset", "medium"]
    if codec == "chain":
        a = subprocess.Popen(base + raw + x + ["-crf", "18", out + ".mp4"], stdin=subprocess.PIPE)
        def end():
            a.stdin.close(); a.wait(); subprocess.run(base + ["-i", out + ".mp4"] + vp + [out], check=True); os.remove(out + ".mp4")
    else:
        o = {"vp8": vp, "vp9": ["-c:v", "libvpx-vp9", "-b:v", f"{kbit:.0f}k", "-threads", "1", "-cpu-used", "2"], "h264": x + ["-b:v", f"{kbit:.0f}k"]}[codec]
        a = subprocess.Popen(base + raw + o + [out], stdin=subprocess.PIPE)
        def end(): a.stdin.close(); a.wait()
    return a.stdin, end

def visible(Y, U, V, flat):
    if not flat: return np.clip(Y, 16, 235).astype(np.uint8), U, V
    md, mean, k = ground(Y); g = np.clip(mean, 16, 235)[:, None, None]; d = Y - g
    a = np.abs(d); dot = (a > 25) & (a == maximum_filter(a, size=(1, 3, 3)))
    med = lambda x: np.broadcast_to(np.median(x.reshape(len(x), -1), 1)[:, None, None], x.shape).astype(np.uint8)
    return np.clip(np.round(np.where(dot, g + 1.5 * d, g)), 16, 235).astype(np.uint8), med(U), med(V)

if __name__ == "__main__":
    p, out = sys.argv[1:3]; first = int(sys.argv[3]) if len(sys.argv) > 3 else None
    c, w, h = size(p); fps, kb = rate(p); Y, U, V = next(frames(p, 512)); flat = is_flat(p, Y)
    pipe, end = coder(out, w, h, fps, kb)
    for Y, U, V in frames(p, 512, first):
        a, b, c = visible(Y, U, V, flat); n = len(a); pipe.write(np.concatenate([a.reshape(n, -1), b.reshape(n, -1), c.reshape(n, -1)], 1).tobytes())
    end(); print(os.path.basename(p), "flat" if flat else "picture", fps, "fps", round(kb), "kbit/s")
