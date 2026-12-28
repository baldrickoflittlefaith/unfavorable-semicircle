"""The reader of analysis/quot-sound on other low sounds, unchanged.   PYTHON -B others.py QUOT_VIDEO EMPTYFOLDER START:FILE ...   (START in seconds, or mid)"""
import sys, os; sys.dont_write_bytecode = True
FILES = sys.argv[3:]; sys.argv = sys.argv[:3]
import subprocess
import numpy as np
from quot_text import q
FS = 48000; R = np.unique(np.r_[20*1.001**np.arange(int(np.log(100)/np.log(1.001))+1), 50, 100, 200, 300])
for a in FILES:
    st, f = a.split(":", 1); pr = lambda e: subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", e, "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
    codec, ch = pr("stream=codec_name"), int(pr("stream=channels").split(",")[0]); du = float(pr("format=duration")); st = du/2 if st == "mid" else float(st)
    raw = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *(["-ss", str(st)] if st else []), "-i", f, "-t", "10", "-map", "0:a:0", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, ch).astype(float)
    for c in range(ch):
        x = raw[:, c]
        if codec == "opus": x = q.hold_tops(q.undo_filter(x))[0]
        if x.std() < 1e-6: print(os.path.basename(f).split("-")[0], c, "silent"); continue
        s = q.clock_search(x, R, 24); i = int(np.argmax(s)); nul = max(q.clock_search(q.noise_like(x), R[::20], 8).max() for _ in range(20)); r = R[i]; ok = s[i] > nul and abs(r/50-round(r/50))*50/r < .002 and r > 40
        out = f"{os.path.basename(f).rsplit('.', 1)[0][:12]} side {c}, {codec}: best {r:.2f} a second {s[i]:.3f}, noises' highest {nul:.3f} -> {'CLOCK' if ok else 'above noise, not round' if s[i] > nul else 'no'}"
        if ok:
            n = int(len(x)*r/FS)-1; T = FS/r; h = .01*(np.quantile(x, .995)-np.quantile(x, .005)); d = max(range(24), key=lambda d: q.lumpy(x[((np.arange(n)*T+d*T/24).astype(int))[:400]], h)); v = x[(np.arange(n)*T+d*T/24).astype(int)]*128
            for nm, w in (("x128", v), ("x128+128", v+128)): out += f" | {nm}: printable {np.mean([(z in (9, 10, 13)) or 32 <= z <= 126 for z in np.round(w)]):.2f}, space {np.mean(np.round(w) == 32):.2f}, {w.min():.0f} to {w.max():.0f}"
        print(out, flush=True)
