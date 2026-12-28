"""Counts the light and dark stray dots in a video of plain colours.
Needs Python 3 with numpy, and ffmpeg.   python3 dots_short.py VIDEO ..."""
import subprocess, sys
import numpy as np

for video in sys.argv[1:]:
    # 1. The brightness of every point of the first 9,000 frames, 50 x 50 points each.
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-frames:v", "9000",
                          "-vf", "scale=50:50:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50).astype(int)
    pictures = light = dark = 0
    last = None
    for f in frames:
        # 2. The background is the middle value. Only plain frames of middling brightness can show both kinds of dot.
        away = f - int(np.median(f))
        if not 90 <= np.median(f) <= 170 or (abs(away) < 12).mean() < 0.97: continue
        # 3. A dot differs from the background by more than 25 levels, and by more than its eight neighbours do.
        size = np.pad(abs(away), 1)
        around = np.max([np.roll(size, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0)
        dot = ((size > 25) & (size > around))[1:-1, 1:-1]
        # 4. A repeated frame, with the same dots as the one before, is counted once.
        now = (dot * np.sign(away)).tobytes()
        if now == last: continue
        last = now
        pictures += 1; light += (dot & (away > 0)).sum(); dark += (dot & (away < 0)).sum()
    name = video.replace("\\", "/").split("/")[-1]
    if not pictures: print(f"{name}: no suitable frames"); continue
    print(f"{name}: {pictures} pictures, {(light + dark) / pictures:.1f} dots each, {light} light, {dark} dark ({100 * dark / max(light + dark, 1):.0f}% dark)")
