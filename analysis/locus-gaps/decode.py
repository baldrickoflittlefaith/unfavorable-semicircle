"""One row a frame: time, keyframe, coded bytes, and mean, lowest, highest of the decoded Y, Cb, Cr (no colour conversion).
python3 -I decode.py VIDEO OUT.npz"""
import subprocess, sys, numpy as np
v, out = sys.argv[1:]
p = subprocess.run(["ffprobe", "-v", "error", "-threads", "1", "-select_streams", "v:0", "-show_entries", "frame=key_frame,best_effort_timestamp_time,pkt_size,pict_type", "-of", "compact=p=0", v], capture_output=True, text=True)
rows = [dict(x.split("=", 1) for x in l.split("|") if "=" in x) for l in p.stdout.splitlines() if "key_frame" in l]
t = np.array([float(r["best_effort_timestamp_time"]) for r in rows]); key = np.array([int(r["key_frame"]) for r in rows], np.uint8); size = np.array([int(r.get("pkt_size", 0)) for r in rows], np.int32)
q = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", v, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
N = 3750; S = []; cut = [(0, 2500), (2500, 3125), (3125, 3750)]
while b := q.stdout.read(N * 4000):
    a = np.frombuffer(b, np.uint8).reshape(-1, N); S.append(np.concatenate([np.stack([a[:, i:j].mean(1), a[:, i:j].min(1), a[:, i:j].max(1)], 1) for i, j in cut], 1).astype(np.float32))
err = q.stderr.read().decode()[:2000]; S = np.concatenate(S); np.savez(out, t=t, key=key, size=size, yuv=S, err=p.stderr[:2000] + err)
print(v.split("/")[-1], "frames listed", len(t), "decoded", len(S), "errors", repr((p.stderr + err)[:200]), flush=True)
