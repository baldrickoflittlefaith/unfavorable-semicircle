"""Makes the small data files behind the wiki page "Decoding, step by step" from the saved videos. PORT and CULLET need none: the page
uses the frame colours that the site already serves (viewer/composites/one-offs/port.rgb and cullet.rgb).
Run from the project folder. Needs numpy and ffmpeg:
  nice python3 -B analysis/decoding-view/make_data.py [LEVELS.npy] > analysis/decoding-view/make_data.txt
lock.json   LOCK, left channel. wave: 32,768 samples from 60.08 s, one row of the picture. peaks: the highest sample in each group of 128, 264 rows of 256
lock-colour.bin   LOCK, one average for each byte of the icon, as signed 8-bit numbers in steps of 1/150
poem.json   FEND 12. wave: the first 99 rows of the page at 200 samples a second, on the scale of an 8-bit sound (silence 128), without anything above
            50 Hz. That is twice the samples such a wave needs, so the browser can rebuild it at any instant. alphabet: the 35 marks of FEND 2.
            path, texts: the characters of the poem from analysis/poem-page/characters.tsv"""
import base64, csv, difflib, glob, json, re, subprocess, sys
import numpy as np
sys.path.insert(0, "analysis/poem-page")
import read_one as R
OUT = "analysis/decoding-view/"
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()

# LOCK: the same constants as analysis/lock-page/sound_picture.py
RATE, STEP, WIDE, ROWS, FROM, ROW = 48000, 128, 256, 264, 64, 88
f = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "182", "-i", f, "-map", "0:a", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
left = np.frombuffer(raw, "<f4").reshape(-1, 2)[FROM:, 0]
peak = left[:ROWS * WIDE * STEP].reshape(-1, STEP).max(1)
at = ROW * WIDE * STEP
print("LOCK: peaks from %.3f to %.3f; wave from %.4f s, %.3f to %.3f" % (peak.min(), peak.max(), (at + FROM) / RATE, left[at:at + WIDE * STEP].min(), left[at:at + WIDE * STEP].max()))
print("  first peaks of row %d:" % ROW, peak[ROW * WIDE:ROW * WIDE + 14].round(2))
json.dump(dict(rate=RATE, step=STEP, wide=WIDE, rows=ROWS, row=ROW, start=(at + FROM) / RATE, wave=b64((left[at:at + WIDE * STEP] * 10000).round().astype("<i2")),
               peaks=b64((peak * 10000).round().clip(-32768, 32767).astype("<i2"))), open(OUT + "lock.json", "w"), separators=(",", ":"))

# The poem: FEND 12 with the functions of analysis/poem-page/read_one.py
A = "archive-org/unfavorablesemicircle_201912/youtube2/"
w, count = R.sound(A + "FEND 12-aHdHjDQxbOo.webm", 0)
rows, per = 99, 2
n = rows * R.WIDTH * per + 480
wave = np.interp(np.arange(n) * R.SR / R.RATE / per, np.arange(len(w)), w)
shift = R.instant(w); level, left_over, blank, _ = R.solve(w, shift, count); print("FEND 12: %d bytes, instant %.4f, blank %.2f, %d marks" % (count, shift, blank, (level != 32).sum()))
# the alphabet, with FEND 12's instant: both sounds start on the same sample, and 35 marks are too few to find it by trial
a, na = R.sound(A + "FEND 2-YUMaPwNLWSg.webm", 0); la, _, ba, _ = R.solve(a, shift, na)
where = np.flatnonzero(np.abs(la - 32) > 6); where = where[(where > 100) & (where < 8500)]; alpha = 32 + (la[where] - 32) * (128 - ba) / 96   # in steps of the wave itself; not the edges of the sound, as in facts.py
print("FEND 2: %d bytes, blank %.2f; marks %d, distances %s\n " % (na, ba, len(alpha), sorted(set(np.diff(where).tolist()))), alpha.round(2))
want = np.array([ord(c) for c in "bcdefghijklmnopqrstuvwxyz1234567890"]); k = ((alpha[:25] - 32) @ (want[:25] - 32)) / ((alpha[:25] - 32) @ (alpha[:25] - 32))
# (the page keeps the wave's own steps, and only moves the resting level to 32: both pages are equally loud, but rest at different levels)
got = 32 + k * (alpha - 32); print("  scale from b to z, with a blank fixed at 32: %.4f; right after rounding: %d of 35; the digits come out %s" % (k, (got.round() == want).sum(), (got - want)[25:].round(2)))
for t in np.arange(.95, 1.051, .005): print("  scale %.3f: %2d of 35 right" % (t, ((32 + t * (alpha - 32)).round() == want).sum()))

table = list(csv.DictReader(open("analysis/poem-page/characters.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
poem = [re.sub(r"<br>$|<span [^>]*></span>", "", l[2:].rstrip("\n")) for l in open("wiki/pages/creator/poem.md", encoding="utf-8") if l.startswith("> ") and "height =" not in l][:19]
# the text as each copy gives it, from analysis/poem-page/uncorrected.txt, and which characters differ from the corrected text
parts = re.split(r"^== (.*) ==\n", open("analysis/poem-page/uncorrected.txt", encoding="utf-8").read(), flags=re.M)[1:]
lines = {n: [l for l in t.split("\n") if l.strip()] for n, t in zip(("average", "FEND 12", "FOND right", "MAX TEND"), parts[1::2])}; print("sections:", parts[::2])
right = []   # for each line of the average, {place in the line: letter it stands for}. The same places hold for each copy
for l, p in zip(lines["average"], poem):
    i = [k for k, c in enumerate(l) if c != " "]; want = [c for c in p if c != " "]; right.append({})
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [l[k] for k in i], want, False).get_opcodes():
        if op in ("equal", "replace"): assert a1 - a0 == b1 - b0; right[-1].update({i[a0 + d]: want[b0 + d] for d in range(a1 - a0)})
texts = {}
for name, ls in lines.items():
    assert len(ls) == 19; same = sum(l[k:k + 1] == c for l, r in zip(ls, right) for k, c in r.items())
    texts[name] = dict(lines=ls, wrong=[[k for k, c in enumerate(l) if c != " " and r.get(k) != c] for l, r in zip(ls, right)], same=same); print(name, "letters as in the corrected text:", same, "of", sum(map(len, right)))
truth = [(int(r["byte"]), r["read"]) for r in table if len(r["read"]) == 1 and "!" <= r["read"] <= "~" and int(r["byte"]) < rows * R.WIDTH]
for t in (.97, .985, .99, .995, 1, 1.005): print("  scale %.3f: %d of the %d letters in the first %d rows right" % (t, sum(round(32 + t * (level[i] - 32) * (128 - blank) / 96) == ord(c) for i, c in truth), len(truth), rows))
json.dump(dict(per=per, rows=rows, width=R.WIDTH, shift=round(float(shift), 4), blank=round(float(blank), 2), wave=b64((wave * 100).round().astype("<i2")), alphabet=alpha.round(4).tolist(),
               path=[[int(r["byte"]), r["read"]] for r in table], poem=poem, texts=texts), open(OUT + "poem.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
if len(sys.argv) > 1: np.save(sys.argv[1], level)   # the levels of the whole page, for test.mjs

# LOCK's icon in colour, as in analysis/family-pages/read_lock_icon.py: one average for each 32 samples, four to a pixel, 256 x 256 pixels
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "177", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
PLACE, BYTE, SCALE = 58480, 32, 150            # first sample; samples to a byte; steps to 1.0 in the file
b = np.frombuffer(raw, "<f4")[PLACE:PLACE + 256 * 256 * 4 * BYTE].reshape(-1, BYTE).mean(1)
small = (b * SCALE).round().clip(-127, 127).astype(np.int8); small.tofile(OUT + "lock-colour.bin")
diff = lambda x: (x.reshape(256, 256, 4)[..., 1:] - x.reshape(256, 256, 4)[..., :1])[70:145].reshape(-1, 3)
print("LOCK in colour: averages from %.2f to %.2f, %.2f%% cut off by the small scale; colours of rows 70 to 144, small against exact: %s" % (b.min(), b.max(), 100 * (np.abs(b * SCALE) > 127).mean(), [round(float(np.corrcoef(diff(b)[:, c], diff(small.astype(float))[:, c])[0, 1]), 4) for c in range(3)]))
