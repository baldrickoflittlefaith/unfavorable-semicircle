"""Each place of the voice in HARVEST against the 36 known clips, 4 seconds each. The clips are those of tools/transcribe.py, moved over the sound; 1 = identical. Run from the project folder."""
import glob, subprocess, sys, numpy as np
sys.path.insert(0, "tools"); import transcribe as T
K = T.templates(); f = glob.glob("one-offs/second-channel/*HARVEST-*.webm")[0]
for t in [1.15, 417, 738, 1025, 2108, 4129, 12076, 15606, 17073, 22414, 22832, 23138, 23585, 23932]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(max(0, t - 1.5)), "-t", "4", "-i", f, "-vn", "-ar", str(T.RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
    T.sound = lambda *_: a
    print("%d:%02d:%02d" % (t // 3600, t % 3600 // 60, t % 60), " ".join(f"{c} {r:.2f}" for r, c, _ in T.hear(None, K)[0][:3]))
