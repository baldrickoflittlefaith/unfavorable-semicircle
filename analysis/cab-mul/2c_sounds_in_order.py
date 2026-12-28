#!/usr/bin/env python3
"""Draws sounds.png: the 19 recordings of CAB in the order of their file numbers, as spectrograms. Run from the project folder:
nice python3 -B analysis/cab-mul/2c_sounds_in_order.py
Needs the archived clips. The order is that of analysis/mnat-round3/seq19.txt; NUMBER is the first clip held with each recording, as on 2b_sound_sheet.py's sheet."""
import csv, glob, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
ORDER = "LHRPGDIFBSNEKCJMAOQ"
NUMBER = dict(A=0, B=34, C=35, D=18, E=31, F=2, G=13, H=6, I=3, J=14, K=5, L=21, M=1, N=20, O=48, P=62, Q=22, R=7, S=19)
letter = {int(r["number"]): r["letter"] for r in csv.DictReader(open("transcripts/twitter/cab-values.csv"))}
font = lambda s: ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "Noto Sans"], capture_output=True, text=True).stdout, s)
W, H, TOP, LEFT, WIDE = 1000, 66, 64, 190, 800; im = Image.new("RGB", (W, TOP + 19 * H + 4), "white"); d = ImageDraw.Draw(im); word = ""
d.text((66, TOP / 2), "File", font=font(34), fill="#555", anchor="mm"); d.text((LEFT + 4, TOP / 2), "Letter, and its recording", font=font(34), fill="#555", anchor="lm")
for k, r in enumerate(ORDER):
    n = NUMBER[r]; f = glob.glob(f"archive-org/unfavorable-semicircle-archive/extracted/*/Twitter/CAB series/♐CAB {n} - *.mp4")[0]
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ar", "16000", "-ac", "2", "-f", "s16le", "-"], stdout=subprocess.PIPE).stdout, np.int16).reshape(-1, 2)[:, 0].astype(float)
    a = np.pad(a, (0, max(0, 88000 - len(a))))[:88000]; w = np.hanning(512); F = np.array([np.abs(np.fft.rfft(a[j:j + 512] * w)) for j in range(0, len(a) - 512, 53)]).T
    z = np.clip((20 * np.log10(F + 1) - 20) / 90, 0, 1)[::-1][:256].reshape(64, 4, -1).max(1); y = TOP + k * H
    im.paste(Image.fromarray((255 * (1 - z)).astype(np.uint8)).resize((WIDE, H - 6)), (LEFT, y)); d.line((0, y + H - 3, W, y + H - 3), fill="#bbb")
    c = letter[n] if r != "Q" else ""; word += c or "_"; d.text((66, y + H / 2 - 3), str(k), font=font(34), fill="#555", anchor="mm"); d.text((150, y + H / 2 - 5), c or "–", font=font(46), fill="black", anchor="mm")
    print(k, r, "clip", n, len(a) / 16000, c)
assert word == "ssequencesequences_", word
im.save("analysis/cab-mul/sounds.png", optimize=True); print(word, im.size)
