"""Draws the way of each file from the disk into a soundtrack (chains.png), one line for each case. The facts are those of the table on the wiki page "Files and pictures in sound", from the pages of the videos. Run from the project folder:
nice python3 -B analysis/files-as-sound/chains.py"""
import sys; sys.path.insert(0, "analysis/shorter-pages")
import kit; from kit import *
R = [("LOCUS, ROOT", "Windows|programs", "One byte|a value", "WAV, opened|as A-law", "180 bytes|a second"),
     ("BRINE", "Windows|files", "One byte|a value", "", "5,000 bytes|a second"),
     ("BRILL 49999, the long video", "Two Unreal|files", "One byte|a value", "", "2,400 bytes|a second"),
     ("HULL, BROAD", "Unknown|files", "One byte|a value", "", "1,830 and|4,419 values"),
     ("LOCK, left channel", "Two game|programs", "One byte|a value", "Backward,|then mixed", "1,500 and|1,468 bytes"),
     ("LOCK, right channel", "Unknown|file", "GSM", "", "650 values|a second"),
     ("HARVEST, slowest layer", "Stereo|sound file", "VOX|ADPCM", "", "2,500 bytes|a second"),
     ("SLIM, right side", "16-bit|numbers", "VOX|ADPCM", "", "142.5 bytes|a second"),
     ("Season 15, 15 noises", "Game files,|pictures", "Six or seven|formats", "", "44,100|values"),
     ("FEND, FOND, MAX TEND", "Text", "One byte|a value", "", "100 bytes|a second"),
     ("CLEAN, CULLET", "Text", "One byte|a value", "", "300 bytes|a second"),
     ("QUOT", "Text", "Four bytes|a value", "", "400 bytes|a second"),
     ("FORM (disputed)", "File with|animations", "Not settled", "", "44,100, then|÷ 4.23")]
X, W, G, S, BH, T = [14, 262, 510, 758], 228, 20, 176, 104, 74; C = [INK, BLUE, GREEN, ORANGE]; im, d = sheet(T + S * len(R))
for x, t, c in zip(X, ("File", "Opened as", "Then", "Speed"), C): d.text((x + W / 2, 34), t, font=font(38), fill=c, anchor="mm")
for i, (name, *B) in enumerate(R):
    y = T + S * i; words(d, X[0], y + 36, name, INK, 36); y += 52; last = None
    for x, t, c in zip(X, B, C):
        if not t: continue
        if last is not None: arrow(d, last + 2, y + BH // 2, x - 6, y + BH // 2, DIM, 4) if x - last > 60 else d.polygon([(last + 3, y + BH // 2 - 14), (last + 3, y + BH // 2 + 14), (x - 3, y + BH // 2)], fill=DIM)
        d.rounded_rectangle([x, y, x + W, y + BH], 12, fill="#17171a", outline=c, width=3); L = t.split("|")
        for k, l in enumerate(L): assert font(34).getlength(l) < W - 12, l; d.text((x + W / 2, y + BH / 2 + (k - (len(L) - 1) / 2) * 42), l, font=font(34), fill=INK, anchor="mm")
        last = x + W
kit.O = "analysis/files-as-sound/"; kit.save(im, "chains.png")
