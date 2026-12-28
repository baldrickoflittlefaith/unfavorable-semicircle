"""Makes the shape of FEND from its videos, and reads the beginning of the text in its sound. Needs Python with numpy, and ffmpeg.
python3 fend_read.py FOLDER      FOLDER holds the videos. FEND 1 gives the shape, FEND 12 the text; with all of 1 to 19 the whole second list is tested.
Writes FEND.obj, the surface for 3D programs, and FEND.pgm, a picture of the chart beside the second list."""
import glob, os, subprocess, sys
import numpy as np

def ffmpeg(*options):
    return subprocess.run(["ffmpeg", "-v", "error", *options, "-"], capture_output=True, check=True).stdout

def video(number):
    return sorted(glob.glob(os.path.join(sys.argv[1], "*FEND %d-*" % number)) + glob.glob(os.path.join(sys.argv[1], "*FEND %d.*" % number)))

# 1. One colour for each frame. A video has 50,002 frames. The first two are surplus and left out. Reading stops at the first video that is missing.
colours = []
for number in range(1, 20):
    if not video(number): break
    raw = ffmpeg("-i", video(number)[0], "-fps_mode", "passthrough", "-vf", "scale=8:8:flags=area+accurate_rnd+full_chroma_int", "-pix_fmt", "rgb24", "-f", "rawvideo")
    colours.append(np.frombuffer(raw, np.uint8).reshape(-1, 64, 3)[2:50002].mean(axis=1))
print("videos read: FEND 1 to", len(colours))
colours = np.concatenate(colours)

# 2. The third chart: 99 rows of 99 squares, three frames each, from frame 8,809 of FEND 1, which is number 8,807 without the first two. The frames are corners 2, 3 and 1.
#    A point of the net belongs to several squares, so its values are averaged. Red and green only repeat the place in the net.
START, END = 8806, 8806 + 99 * 99 * 3
chart = colours[START:END].reshape(99, 99, 3, 3)
total, uses = np.zeros((100, 100, 3)), np.zeros((100, 100, 1))
for k, (down, right) in enumerate([(0, 1), (1, 1), (0, 0)]):
    total[down:down + 99, right:right + 99] += chart[:, :, k]
    uses[down:down + 99, right:right + 99] += 1
total[99, 0], uses[99, 0] = total[98, 0], uses[98, 0]                # the one point that is never sent: the one above it is taken
blue = (total / uses)[:, :, 2]
place = np.linspace(0, 255, 100)
across, down = np.tile(place, 98), np.repeat(place[:98], 100)
print("chart 3: likeness of red with the place across %.4f" % np.corrcoef((total / uses)[:98, :, 0].ravel(), across)[0, 1])
print("         likeness of green with the place down %.4f" % np.corrcoef((total / uses)[:98, :, 1].ravel(), down)[0, 1])

# 3. The surface as a file: red is X, green is Y, blue is Z, in whole numbers. Seen from below in Blender, it stands as in the picture.
with open("FEND.obj", "w") as f:
    f.writelines("v %d %d %d\n" % (round(place[c]), round(place[r]), round(blue[r, c])) for r in range(100) for c in range(100))
    f.writelines("f %d %d %d %d\n" % (n, n + 1, n + 101, n + 100) for n in (100 * r + c + 1 for r in range(99) for c in range(99)))

# 4. The second list, three frames a square. The largest step should come after every third frame, and the squares should lie on the chart.
rest = colours[END:END + (len(colours) - END) // 3 * 3]
step = (np.diff(rest, axis=0) ** 2).sum(axis=1)
print("second list: %d squares" % (len(rest) // 3))
print("  squared step after the 1st, 2nd, 3rd frame: %.1f, %.1f, %.1f" % tuple(step[k::3].mean() for k in range(3)))
square = rest.reshape(-1, 3, 3).mean(axis=1)
across, down = (square[:, :2] / 255 * 99).round().astype(int).clip(0, 99).T
other = np.random.default_rng(0).permutation(len(square))
for name, z in (("as sent", square[:, 2]), ("shuffled", square[other, 2])):
    there = blue[down, across]
    print("  blue against chart 3, %s: likeness %.2f, usual difference %.1f" % (name, np.corrcoef(z, there)[0, 1], np.median(np.abs(z - there))))

# 5. A picture. Left: chart 3, with its blue as brightness. Right: the same from the second list, averaged where several squares lie. Black: no square was sent.
spot = (square[:, :2] / 255 * 249).round().astype(int).clip(0, 249) @ [1, 250]
count = np.bincount(spot, minlength=62500)
right = (np.bincount(spot, square[:, 2], minlength=62500) / np.maximum(count, 1)).reshape(250, 250)
left, right = np.kron(blue, np.ones((5, 5))), np.kron(right, np.ones((2, 2)))
with open("FEND.pgm", "wb") as f:
    f.write(b"P5 1020 500 255\n" + (np.hstack([left, np.zeros((500, 20)), right]) * 1.5).clip(0, 255).astype(np.uint8).tobytes())

# 6. The sound. A character lasts 441 samples. A blank is the usual height and becomes 0; one step is 1/128 of full height.
if not (video(2) and video(12)): sys.exit("FEND 2 or FEND 12 is not there: no text")
n = np.arange(-60, 61)
ripple = 0.944 * np.sinc(0.944 * n) * np.kaiser(121, 4)              # the wave of a single character, at the places of its neighbours; the sound ends at 47.2 Hz

def separate(wave):
    """The largest character is taken away with its ripples, then the next, down to a height of 6. Then all are taken again, until nothing changes."""
    wave, found = np.pad(wave, 60), np.zeros(len(wave) + 120)
    def take(k):
        size = wave[k] / ripple[60]
        found[k] += size
        wave[k - 60:k + 61] -= size * ripple
    while np.abs(wave[60:-60]).max() > 6:
        take(60 + np.abs(wave[60:-60]).argmax())
    for _ in range(20):
        for k in np.flatnonzero(found): take(k)
    return wave.std(), found[60:-60]

def characters(number, seconds):
    sound = np.frombuffer(ffmpeg("-i", video(number)[0], "-t", str(seconds), "-ac", "1", "-ar", "44100", "-f", "f32le"), "<f4").astype(float)
    wave = np.fft.rfft(sound)
    wave[50 * seconds:] = 0                                          # 100 characters a second make no sound above 50 Hz
    sound = np.fft.irfft(wave, len(sound))
    blank = np.median(sound)
    sound = np.concatenate([np.zeros(441), (sound - blank) * 128])   # one blank in front
    rest, first = min((separate(sound[first::441][:3000])[0], first) for first in range(300, 600, 6))
    print("FEND %d: a blank rests at %.3f; best sample %d; left over %.2f" % (number, blank, first - 441, rest))
    return separate(sound[first::441][:100 * seconds - 200])[1]

# 7. The key. In FEND 2 the letters b to z, numbers 98 to 122, stand alone, 236 places apart. A blank is number 32. This gives the number for each height.
ROW = 236
letters = characters(2, 87)[ROW * np.arange(1, 26) - 1]
scale = np.mean((np.arange(98, 123) - 32) / letters)
print("number of a character = 32 + %.4f x height" % scale)

# 8. The page of FEND 12, in rows of 236.
found, page, k = characters(12, 150), [], 0
while k < len(found):                                                # a high number begins a symbol of two or three, shown as one #
    n = 32 + found[k] * scale                                        # a line end is stored as 13 and 10, shown as //
    page.append(" " if found[k] == 0 else "#" if n > 150 else "/" if n < 20 else chr(round(n)))
    k += 1 if n < 150 else 2 if n < 212 else 3
page = "  " + "".join(page)                                          # two blanks, so that the text begins at the left edge
for row in range(1, 26):
    print("%3d  %s" % (row + 1, page[row * ROW:row * ROW + 60].rstrip()))

# 9. The text runs down the page: the next character is the one below or on the right, or one place further after a space.
k, text = ROW, page[ROW]
while True:
    for move in (ROW, 1, ROW + 1, 2 * ROW, 2, 2 * ROW + 1, ROW + 2):
        if page[k + move:k + move + 1].strip():
            text += (" " if move not in (ROW, 1) else "") + page[k + move]
            k += move
            break
    else: break
print(text)
