"""Makes the picture of FOND from its eight videos, separates it into its two pictures, and finds the repeat in its left sound channel.
Needs Python with numpy, and ffmpeg.      python3 fond_read.py FOLDER      FOLDER holds FOND 0 to 7.
Writes FOND.ppm, FOND-odd.ppm and FOND-even.ppm into the folder in which it is started."""
import glob, os, subprocess, sys
import numpy as np

def ffmpeg(*options):
    return subprocess.run(["ffmpeg", "-v", "error", *options, "-"], capture_output=True, check=True).stdout

def video(number):
    return sorted(glob.glob(os.path.join(sys.argv[1], "*FOND %d[-.]*" % number)))[0]

def likeness(a, b):                      # correlation, averaged over red, green and blue: 1 identical, 0 unrelated
    return np.mean([np.corrcoef(a[..., c].ravel(), b[..., c].ravel())[0, 1] for c in range(3)])

# 1. One colour for each saved frame. Four colours a second in 30 frames a second: colour k ends 7.5 x (k + 1) frames after the first frame.
colours = []
for number in range(8):
    raw = ffmpeg("-i", video(number), "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo")
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 50 * 50, 3).mean(axis=1)
    which = np.maximum(np.ceil(np.arange(len(frames)) / 7.5).astype(int) - 1, 0)      # the colour that each frame should show
    step = np.abs(np.diff(frames, axis=0)).max(axis=1)
    due = np.diff(which) == 1
    held = np.bincount(which)
    print("FOND %d: %d frames, %d colours, held for %s ... %s frames; steps over 4 levels: %d of %d where a colour should stay, %d of %d where a new one is due"
          % (number, len(frames), len(held), " ".join(map(str, held[:6])), held[-1], (step[~due] > 4).sum(), (~due).sum(), (step[due] > 4).sum(), due.sum()))
    colours.append(np.stack([np.bincount(which, frames[:, c]) / held for c in range(3)], axis=1))
colours = np.concatenate(colours)
print("colours in all:", len(colours), "= 200 x", len(colours) / 200)

# 2. The row length: colours one row apart lie one above the other and should be alike.
score = {d: likeness(colours[:-d], colours[d:]) for d in range(1, 1001)}
print("likeness of colours at a distance:", ", ".join("%d: %.2f" % (d, score[d]) for d in (1, 2, 198, 199, 200, 201, 202, 400, 600)))
print("best distances:", sorted(score, key=score.get)[:-6:-1])

# 3. The picture, and its odd and even columns.
picture = colours.reshape(-1, 200, 3)
for name, part in (("FOND", picture), ("FOND-odd", picture[:, 0::2]), ("FOND-even", picture[:, 1::2])):
    with open(name + ".ppm", "wb") as f:
        f.write(b"P6 %d %d 255\n" % (part.shape[1], part.shape[0]) + part.round().astype(np.uint8).tobytes())
print("columns: neighbours %.2f, two apart %.2f" % (likeness(picture[:, :-1], picture[:, 1:]), likeness(picture[:, :-2], picture[:, 2:])))
print("rows:    neighbours %.2f, two apart %.2f" % (likeness(picture[:-1], picture[1:]), likeness(picture[:-2], picture[2:])))

# 4. The left sound channel at 8,000 values a second. Four seconds from 0:20 are laid on every place of the channel.
RATE = 8000
left = np.frombuffer(ffmpeg("-i", video(0), "-af", "pan=mono|c0=c0", "-ar", str(RATE), "-f", "f32le"), "<f4").astype(float)
left = left - left.mean()
piece = left[20 * RATE:24 * RATE]
size = 1 << int(np.ceil(np.log2(len(left) + len(piece))))
products = np.fft.irfft(np.fft.rfft(left, size) * np.conj(np.fft.rfft(piece, size)), size)[:len(left) - len(piece) + 1]
energy = np.concatenate([[0], np.cumsum(left ** 2)])
found = products / np.sqrt((energy[len(piece):] - energy[:-len(piece)]) * (piece ** 2).sum())
print("the four seconds from 0:20 are heard at:")
for turn in range(8):
    at = int(found.argmax())
    print("  %8.3f s, likeness %.3f%s" % (at / RATE, found[at], "" if found[at] > .5 else "   (the best of all other places)"))
    if found[at] < .5: break
    found[max(0, at - RATE):at + RATE] = -1
