"""Test 9: where does the sound of each BRINE video begin and end? Run: python3 -B brine_ends.py"""
import subprocess, glob, re, numpy as np
for kind, pat in (("WebM", "brine/BRINE *.webm"), ("MP4", "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*.mp4")):
    print(kind, " (first and last sample over 0.002, and over 0.02, in seconds; length of the decoded sound; short of 180 s, ms)")
    for f in sorted(glob.glob(pat), key=lambda p: int(re.search(r"BRINE (\d+)", p)[1])):
        x = np.abs(np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2)).max(1); a, b = np.flatnonzero(x > .002)[[0, -1]] / 44100; c, d = np.flatnonzero(x > .02)[[0, -1]] / 44100
        print(f"  BRINE {re.search(r'BRINE (\d+)', f)[1]:>2}: {a:.4f} to {b:.4f}; {c:.4f} to {d:.4f}; {len(x) / 44100:.4f}; sounding {b - a:.4f} s, short by {1000 * (180 - (b - a)):.1f}")
