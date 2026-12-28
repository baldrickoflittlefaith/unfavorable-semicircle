"""Draws twelve bytes of a file three times: as characters, as heights of a wave, as greys (three-readings.png). Run from the project folder:
nice python3 -B analysis/files-as-sound/three_readings.py
The twelve bytes are "Estab Discon", the text of QUOT. The drawing is computed from them; it is not measured from a video."""
import sys; sys.path.insert(0, "analysis/shorter-pages")
import kit; from kit import *
B = b"Estab Discon"; L, U = 32, 78; im, d = sheet(1010)
def row(y, t): words(d, L, y, t, DIM, 34)
row(48, "Twelve bytes of a file")
for i, b in enumerate(B): d.rectangle([L + i * U + 3, 66, L + (i + 1) * U - 4, 126], fill="#222226"); d.text((L + (i + .5) * U, 96), str(b), font=font(34), fill=INK, anchor="mm")
row(192, "Read as text: characters")
for i, b in enumerate(B): d.text((L + (i + .5) * U, 238), chr(b) if b != 32 else "space", font=font(48 if b != 32 else 27), fill=ORANGE, anchor="mm")
row(330, "Read as sound: heights of a wave")
Y = lambda b: 760 - b / 255 * 400
d.rectangle([L, Y(255), L + 12 * U, Y(0)], fill="#161619"); d.line([L, Y(128), L + 12 * U, Y(128)], fill=DIM, width=3)
words(d, L + 12, Y(128) - 14, "128, the middle of the wave", DIM, 34); words(d, L + 12, Y(255) + 40, "255", DIM, 34); words(d, L + 12, Y(0) - 10, "0", DIM, 34)
p = [q for i, b in enumerate(B) for q in ((L + i * U, Y(b)), (L + (i + 1) * U, Y(b)))]; d.line(p, fill=BLUE, width=7, joint="curve")
row(836, "Read as a picture: shades of gray")
for i, b in enumerate(B): d.rectangle([L + i * U, 856, L + (i + 1) * U - 1, 966], fill=(b, b, b))
kit.O = "analysis/files-as-sound/"; kit.save(im, "three-readings.png")
