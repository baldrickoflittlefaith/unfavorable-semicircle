"""Makes the data of the fifth example on the wiki page "Decoding, step by step": HOLDOUT's noises. Run from the project folder. Needs numpy and ffmpeg:
  nice python3 -B analysis/decoding-view/make_holdout.py HOLDOUT.webm > analysis/decoding-view/make_holdout.txt
holdout.bin    the sound itself at 11,025 samples a second, as signed 8-bit numbers: pieces 1 to 100, the seconds around pieces 734 to 744,
               and the first piece of each of the ten noises that do not occur in pieces 1 to 100
holdout.json   where each stretch begins, and the result of analysis/holdout-page/read_holdout.py, which is run unchanged: the number of the noise in
               each of the 5,495 pieces, and the character of each noise. The browser repeats the comparison for the pieces in holdout.bin."""
import contextlib, io, json, runpy, sys
import numpy as np
OUT = "analysis/decoding-view/"
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("analysis/holdout-page/read_holdout.py")
sound, RATE, PIECE, kinds, first, key = (g[k] for k in ("sound", "RATE", "PIECE", "kinds", "first", "key")); assert g["start"] == 0
late = [k for k in first if k >= 100]; assert len(late) == 10 and len(kinds) == 5495
cuts = [(0, int(100.6 * RATE))] + [(int(732.4 * RATE), int(745.2 * RATE))] + [(round(k * PIECE), round((k + 1) * PIECE)) for k in late]
top = max(np.abs(sound[a:b]).max() for a, b in cuts)
data = np.concatenate([(sound[a:b] / top * 127).round().astype(np.int8) for a, b in cuts]); data.tofile(OUT + "holdout.bin")
json.dump(dict(rate=RATE, piece=PIECE, unit=float(top) / 127, cuts=[[int(a), int(b - a)] for a, b in cuts], first=first, late=late, opening=g["OPENING"],
               letters="".join(key[k] for k in range(34)), kinds="".join(chr(48 + k) for k in kinds), phrases=g["WORDS"]), open(OUT + "holdout.json", "w"), separators=(",", ":"))
print("holdout.bin: %d bytes, %.1f seconds, highest sample %.3f" % (len(data), len(data) / RATE, top))
print("pieces %d, noises %d, in pieces 1 to 100: %d; read with the key from pieces 1 to 100: %d" % (len(kinds), len(first), 34 - len(late), sum(k < 24 for k in kinds)))
print("the other ten noises, first piece and character:", [(k + 1, key[kinds[k]]) for k in late])
print("pieces 734 to 744:", "".join(key[k] for k in kinds[733:744]), [k + 1 for k in kinds[733:744]])
