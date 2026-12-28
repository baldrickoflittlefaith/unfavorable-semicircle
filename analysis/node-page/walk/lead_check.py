"""lead_check.py : check by the lead, own code. Average brightness and colour differences of every frame of NODE and GEN, turned into red, green and blue by both rules. Share of frames with a colour more than 10 levels outside 0 to 255."""
import subprocess, numpy as np
D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
for n in ("NODE", "GEN"):
    f = D+f"♐{n}.mp4"; q = lambda *a: subprocess.run(a, capture_output=True).stdout
    lab = q("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,color_space,pix_fmt", "-of", "csv=p=0", f).decode().strip(); w, h = map(int, lab.split(",")[:2]); cw, ch = (w+1)//2, (h+1)//2
    b = np.frombuffer(q("ffmpeg", "-v", "error", "-i", f, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"), "u1").reshape(-1, w*h+2*cw*ch)
    y = (b[:, :w*h].mean(1)-16)*255/219; u = (b[:, w*h:w*h+cw*ch].mean(1)-128)*255/224; v = (b[:, w*h+cw*ch:].mean(1)-128)*255/224; print(n, "label", lab, "frames", len(y))
    for nm, kr, kb in (("BT.601", .299, .114), ("BT.709", .2126, .0722)):
        r = y+2*(1-kr)*v; bl = y+2*(1-kb)*u; g = (y-kr*r-kb*bl)/(1-kr-kb); o = np.maximum(-np.minimum(np.minimum(r, g), bl), np.maximum(np.maximum(r, g), bl)-255); print("  ", nm, "over 10 outside", f"{100*(o>10).mean():.2f}%", "farthest", round(float(o.max()), 1))
