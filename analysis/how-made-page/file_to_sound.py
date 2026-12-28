"""Draws file-to-sound.png: how a file became a slowed sound, with the real case Hearthstone.exe in LOCK. The program file is only read, never run, and not kept in the project (address: analysis/lock-ico/sources.txt).
From the project folder: nice PYTHON -B analysis/how-made-page/file_to_sound.py LOCK.f32 Hearthstone.exe      LOCK.f32: as in process.py. Hearthstone.exe: build 9166. Prints the numbers that the drawing shows."""
import sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import *
x = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); h = np.fromfile(sys.argv[2], "u1"); PINK = "#d98bc0"
TOP = 11236451; LAST = TOP - len(x) // 32; A = 10972480; icon = h[A:A + 262144].reshape(256, 256, 4)[::-1, :, 2::-1]          # colours of the 256-pixel icon; blue, green, red, see-through, bottom row first
print("bytes", len(h), "| heard: from byte", TOP, "down to", LAST, "=", TOP - LAST, "bytes, %.1f%%" % (100 * (TOP - LAST) / len(h)))
im, d = sheet(1770); head = lambda y, t: words(d, 20, y, t, ORANGE, 40)
head(48, "1  A file: the program Hearthstone.exe"); X = lambda b: 20 + 960 * b / len(h); d.rectangle([20, 72, 980, 122], fill="#4a4a48"); d.rectangle([X(LAST), 72, X(TOP), 122], fill=BLUE)
words(d, 20, 166, "11,631,664 bytes. Blue: the part used in LOCK, 21%", INK, 34); put(im, icon, 20, 192, 190, 190, True)
for i, t in enumerate(("The game's icon is stored in this part.", "Each of its pixels takes four bytes:", "blue, green, red and see-through")): words(d, 240, 250 + 46 * i, t, INK, 34)
# 20 bytes, one minute in, before the second program starts
N, k0 = 20, None; best = 0; H = 16               # H: the first byte of the icon is heard from sample 58,480 = 1,827 bytes and 16 samples (analysis/lock-page/worked_example.txt)
slot = lambda k, n: np.asarray(x[k * 32 + H:(k + n) * 32 + H, 0], float)
for k in range(36 * 1500, 95 * 1500):            # five whole pixels in a row, see-through byte first (backwards). Kept: a likeness of 0.85 to 0.90, about that of the whole minute, and colours as different as possible
    if (TOP - 1 - k - A) % 4 == 3:
        b = h[TOP - N - k:TOP - k][::-1].astype(float); q = b.reshape(5, 4)[:, 1:]; v = q.std(1).sum() + q.std(0).sum()
        if v > best and .85 < np.corrcoef(slot(k, N).reshape(-1, 32).mean(1), b)[0, 1] < .9: best, k0 = v, k
r = slot(35 * 1500, 61 * 1500).reshape(-1, 32).mean(1); print("likeness of the bytes and the wave from 0:35 to 1:36, unchanged: %.2f" % np.corrcoef(r, h[TOP - 96 * 1500:TOP - 35 * 1500][::-1])[0, 1])
b = h[TOP - N - k0:TOP - k0][::-1].astype(float); w = slot(k0, N); m = w.reshape(-1, 32).mean(1); g = np.polyfit(m, b, 1); W = (w - w.min()) / (w.max() - w.min()) * 235 + 20      # scaled to the height of the bars
print("bytes", TOP - 1 - k0, "down to", TOP - k0 - N, "heard from %.3f s:" % ((k0 * 32 + H) / 48000), b.astype(int).tolist(), "| likeness of the bytes and the wave here %.2f" % np.corrcoef(m, b)[0, 1])
head(452, "2  Its bytes, read from the end"); c = 48; tint = ("#8d8d8a", "#ff6b5e", "#4fd39b", "#5aa9ff")
for i in range(N): d.rectangle([20 + c * i + 2, 476, 20 + c * i + c - 3, 540], fill=tint[i % 4])
for i in range(N): d.text((20 + c * i + c / 2 - .5, 508), "%d" % b[i], font=font(25), fill="#000000", anchor="mm")
words(d, 20, 586, "20 of them. Gray: see-through. The others: red, green, blue", INK, 34)
head(656, "3  Each byte held as a height of the wave"); Y = lambda v: 850 - v / 255 * 150
for i in range(N): d.rectangle([20 + c * i + 2, Y(b[i]), 20 + c * i + c - 3, 858], fill="#3a3a38"); d.line([20 + c * i + 2, Y(b[i]), 20 + c * i + c - 3, Y(b[i])], fill=ORANGE, width=6)
t = 20 + (np.arange(len(W)) + .5) * c / 32; d.line(list(zip(t, Y(W))), fill=BLUE, width=5, joint="curve")
for i, (s, q) in enumerate((("Orange: the bytes. Blue: LOCK's left channel at %d:%02d." % divmod(k0 // 1500, 60), INK), ("1,500 bytes a second, so 20 last a 75th of a second", INK))): words(d, 20, 910 + 46 * i, s, q, 34)
head(1028, "4  Mixed with other files"); T = len(x) / 48000; tx = lambda s: 20 + 960 * s / T
for y, s0, col, s in ((1052, 0, BLUE, "left: Hearthstone.exe, backward"), (1110, 2.64, "#d9a441", "left: DOOM3.exe, backward"), (1168, 0, PINK, "right: a file not identified")): d.rectangle([tx(s0), y, 980, y + 50], fill=col); d.text((500, y + 25), s, font=font(34), fill="#000000", anchor="mm")
words(d, 20, 1264, "27 minutes 24 seconds. A voice says L, O, C, K on both", INK, 34)
head(1346, "5  Read back from the sound"); a = Image.open("analysis/lock-page/icon-colour.png").convert("RGB").crop((5, 56, 495, 546)); im.paste(a.resize((380, 380), Image.LANCZOS), (20, 1372))
for i, t in enumerate(("The bytes measured in", "LOCK, laid out as pixels.", "From the middle down,", "Doom 3's program covers", "the icon. That file ends in", "zeros, heard first, as silence")): words(d, 430, 1420 + 52 * i, t, INK, 34)
im.save("analysis/how-made-page/file-to-sound.png", optimize=True); print(im.size)
