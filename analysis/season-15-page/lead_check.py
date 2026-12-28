"""A second, simpler check that clips 318834 and 621998 hold one file. python3 -I analysis/season-15-page/lead_check.py
The places where the phone sound of 621998 moved on are laid on the raw sound of 318834, with nothing evened out. Number: how often such a place is louder than another multiple of 33 (0.5 is luck)."""
import glob, json, subprocess, numpy as np
G = json.load(open("analysis/season15/files/gsm_frames.json"))["f47ccf3f"]; p = glob.glob("archive-org/first-channel-clips/original/*318834-*")[0]
y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4")[1152:]
A = np.array(G["accepted_frames"]); B = np.setdiff1d(np.arange(G["frames"]), A)
def odds(o):
    i, j = A * 33 + o, B * 33 + o; a, b = y[i[(i >= 448) & (i < len(y))]], np.sort(y[j[(j >= 448) & (j < len(y))]]); return np.searchsorted(b, a).mean() / len(b)
v = {o: odds(o) for o in range(-1000, 1001)}; w = np.array([x for o, x in v.items() if abs(o) > 2]); print("shift 0: %.3f; the other shifts: %.3f to %.3f, spread %.3f" % (v[0], w.min(), w.max(), w.std()))
