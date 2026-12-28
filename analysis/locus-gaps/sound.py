"""Part B. python3 -B analysis/locus-gaps/sound.py > analysis/locus-gaps/results/sound.txt   Start and length of the runs in seconds, from runs.txt.
The cut is made after decoding: a seek in the file lands on a different sample in LOCUS 3 and 10 and made equal sounds look unequal."""
import numpy as np, subprocess, re, glob
T = {}; v = None
for l in open("analysis/locus-gaps/results/runs.txt"):
    if m := re.match(r"LOCUS (\d+) VP8", l): v = int(m[1])
    elif l.startswith("LOCUS"): v = None
    elif v is not None and (m := re.search(r"RUN .*?, (\d+):(\d+):([\d.]+) to .*length to next frame ([\d.]+)", l)): T[v] = (int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]), float(m[4]))
twins = {3: 10, 10: 3}
def pcm(v, a, d): f = glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*LOCUS {v}-*.webm")[0]; return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", f, "-map", "0:a:0", "-af", f"atrim={a:.3f}:{a + d:.3f}", "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout, "<i2").astype(float), f
for v, (a, n) in T.items():
    x, f = pcm(v, a - 300, 600 + n); r = np.sqrt((x[:len(x) // 44100 * 44100].reshape(-1, 44100) ** 2).mean(1)); s = np.arange(len(r)); i = (s >= 300) & (s + 1 <= 300 + n); lo, hi = np.percentile(r[~i], [1, 99])
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-read_intervals", f"{a - 5}%{a + n + 5}", "-show_entries", "packet=pts_time", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(); t = np.array([float(q.strip(",")) for q in p]); z = np.flatnonzero(np.diff(np.r_[0, (x == 0).astype(int), 0]))
    line = f"LOCUS {v}: run at {a:.3f} s for {n:.3f} s | packets {len(t)}, longest step {np.diff(t).max():.3f} s | loudness inside {r[i].min():.0f} to {r[i].max():.0f} (middle {np.median(r[i]):.0f}), 1st to 99th percentile outside {lo:.0f} to {hi:.0f}, seconds inside that range {((r[i] >= lo) & (r[i] <= hi)).mean():.2f} | longest silence (exact zeros) {int((z[1::2] - z[::2]).max()) if len(z) else 0} samples"
    if v in twins: y, _ = pcm(twins[v], a - 300, 600 + n); m = min(len(x), len(y)); line += f" | same sound as LOCUS {twins[v]} here: {bool((x[:m] == y[:m]).all())}"
    print(line)
