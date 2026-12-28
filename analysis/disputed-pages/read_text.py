"""Reads the text in PORT, RUN, NODE (marks) and in NEO, AZO, DIFF (whole videos) straight from a video file. Needs Python 3 with numpy, and ffmpeg.

    python3 read_text.py marks VIDEO [ROW]        words made of black and white frames; ROW is the picture's row length, to name the places
    python3 read_text.py letters VIDEO            one character per frame, written to the screen
"""
import subprocess, sys
import numpy as np

way, video = sys.argv[1:3]
row = int(sys.argv[3]) if len(sys.argv) > 3 else 0

# 1. One colour per frame: the average of its 2,500 points. bt601 is the rule by which these videos store colour; some files carry the wrong label.
limit = ["-frames:v", "3000"] if way == "marks" else []
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:v:0", "-fps_mode", "passthrough", *limit,
                      "-vf", "scale=1:1:flags=area:in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
c = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)

# 2. If one frame in every six repeats the one before, leave those out. The place (0 to 5) is the one with the smallest changes.
change = np.abs(np.diff(c, axis=0)).max(1)
place = (np.arange(len(change)) + 1) % 6
mean = np.array([change[place == p].mean() for p in range(6)])
still = int(mean.argmin())
if mean[still] < 0.1 * np.median(mean):
    c = c[np.arange(len(c)) % 6 != still]
    print(f"every sixth frame repeats, place {still}; {len(c)} frames left", file=sys.stderr)
else:
    print(f"no repeats; {len(c)} frames", file=sys.stderr)

if way == "letters":
    # 3. Red holds the first half of the number, blue or green the second. The channel not used stays near 0 (or, in DIFF, is unrelated).
    second = 1 if c[:, 2].mean() < 5 else 2
    half = np.clip(np.rint(c / 16), 0, 15).astype(np.uint8)
    text = (half[:, 0] * 16 + half[:, second]).tobytes()
    sys.stdout.buffer.write(text)
else:
    # 3. Black is 0, white is 1, anything between is a mark that a character starts. Try every start; a word needs four printable characters.
    s = ["1" if v.min() > 200 else "0" if v.max() < 55 else "g" for v in c]
    k = 0
    while k < len(s) - 9:
        word, j = "", k
        if k == 0 and "g" not in s[:8]:                       # RUN and NODE begin without the first grey frame
            word, j = chr(int("".join(s[:8]), 2)), 8
        while s[j] == "g" and "g" not in s[j + 1:j + 9]:
            word += chr(int("".join(s[j + 1:j + 9]), 2)); j += 9
        word = word.rstrip("\0")
        if len(word) >= 4 and word.isascii() and word.isprintable():
            print(f"frame {k + 1}" + (f" = row {k // row + 1}, place {k % row + 1}" if row else "") + f": {word}"); k = j
        else:
            k += 1
