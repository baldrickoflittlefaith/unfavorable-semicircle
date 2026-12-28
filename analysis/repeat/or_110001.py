"""OR_110001, thought not to be held, is inside the public file youtube1.7z. Is it the same picture as the other three OR videos, and is it silent?
    7z x youtube1.7z "unfavorable semicircle/OR_110001*"      then      python3 -I analysis/repeat/or_110001.py OR_110001-Y-v7iJWWJlg.mp4 OR_10001-*.mp4 > analysis/repeat/or_110001.txt"""
import os, subprocess, sys, zlib
import numpy as np
def frames(p, *limit):
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", *limit, "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while b := q.stdout.read(768 * 5000): yield np.frombuffer(b, np.uint8).reshape(-1, 768).astype(int)
long, hour = sys.argv[1:3]; crc = 0
with open(long, "rb") as f:
    while b := f.read(1 << 22): crc = zlib.crc32(b, crc)
print(os.path.basename(long), os.path.getsize(long), "bytes, CRC-32", f"{crc:08x}")
a, b = (np.concatenate(list(frames(p, "-t", "60"))) for p in (long, hour)); n = min(len(a), len(b)); print(f"first minute, {n} frames: largest difference from OR_10001 at the same moment {np.abs(a[:n] - b[:n]).max()} of 255")
first, count, far = a[0], 0, 0
for x in frames(long): count += len(x); far = max(far, np.abs(x - first).max())
print(f"whole video: {count} frames, {count / 25:.0f} s; no value is ever more than {far} from the first frame")
q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", long, "-map", "0:a:0", "-ar", "8000", "-ac", "1", "-f", "s16le", "-"], stdout=subprocess.PIPE); loud = total = 0
while b := q.stdout.read(1 << 22): s = np.frombuffer(b, "<i2").astype(int); total += len(s); loud = max(loud, abs(s).max())
print(f"sound: {total / 8000:.0f} s, largest sample {loud} of 32,768")
