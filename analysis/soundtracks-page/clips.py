"""Short sounds for the "Play" buttons of the table on "The soundtracks", for videos of which no other clip existed. Run from the project folder:
  nice python3 -B analysis/soundtracks-page/clips.py > analysis/soundtracks-page/clips.txt
Each clip is cut from the saved copy and turned up or down by one factor, printed here, so that its loudness (root mean square) is 0.06 of the largest value and no peak is above 0.5. Both channels are kept unless one is named."""
import glob, subprocess, numpy as np
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"; O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; C1 = "archive-org/first-channel-clips/original/"
E = {"relock": (O + "*RELOCK*", 600, 10), "sqen": (O + "SQEN.mp4", 10, 8), "recover": (O + "*RECOVER*", 0, 6.9), "brother": (Y + "*BROTHER 0-*", 60, 8), "fold": (O + "*FOLD*", 0, 10), "diagonal": (O + "*DIAGONAL*", 60, 8), "moth": (Y + "*MOTH 0-*", 0, 12), "dual": (Y + "*DUAL 0-*", 0, 8), "port": (A + "*PORT*", 155, 10),
     "run": (A + "*RUN*", 0, 10), "coef": (A + "*COEF*", 60, 8), "diff": (A + "*DIFF*", 5, 8), "gen": (A + "*GEN*", 1000, 10), "hull": (O + "*HULL*", 0, 10), "golden": (O + "*GOLDEN*", 3600, 10), "season-21": (C1 + "*382728-*", 0, 4)}
for n, (p, t, d) in E.items():
    f = sorted(glob.glob(p)); assert f, p; f = f[0]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", f, "-t", str(d), "-map", "0:a:0", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32); x = x - x.mean()
    r, top = float(np.sqrt((x * x).mean())), float(abs(x).max()); k = min(.06 / r, .5 / top); print(f"{n}: {f.split('/')[-1]} from {t} s, {d} s; loudness {r:.4f}, highest {top:.3f}, multiplied by {k:.3f}")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-map_metadata", "-1", "-b:a", "96k", f"analysis/soundtracks-page/clip-{n}.mp3"], input=(x * k).astype(np.float32).tobytes(), check=True)
