"""Draws known-answers.png: how many sounds with a known answer each search found. Numbers copied from the test-log entries named beside them (check_log.py looks each of them up). Run from the project folder: python -B analysis/audio-lists/known_answers.py"""
import sys; sys.path.insert(0, "analysis/shorter-pages")
import kit; from kit import sheet, words, INK, DIM, BLUE, ORANGE
L = [("Computer files", None, None), ("By tones: uncompressed files", 18, 50), ("By tones: compressed files", 0, 30), ("By texts, as in LOCUS", 58, 60), ("Opened as VOX, overloaded", 48, 48),
     ("By steady rate: steps kept", 48, 48), ("By steady rate: steps smoothed", 1, 16), ("Short tables", 17, 108),
     ("Texts", None, None), ("English text of 28 seconds", 96, 140), ("Loops of 12 characters: found", 108, 108), ("The same loops: text read", 8, 108),
     ("Recordings", None, None), ("Repeats within HARVEST", 544, 630), ("Slowed 1.5 times in pieces", 126, 134), ("DELOCK's pieces in REDLOC", 2, 100)]
H = 64; im, D = sheet(30+len(L)*H); X, W = 575, 235
for i, (t, k, n) in enumerate(L):
    y = 20+i*H
    if n is None: words(D, 20, y+46, t, ORANGE, 36); continue
    words(D, 20, y+44, t, INK, 34); D.rectangle([X, y+14, X+W, y+50], fill="#2b2b2f")
    if k: D.rectangle([X, y+14, X+max(3, round(W*k/n)), y+50], fill=BLUE)
    words(D, X+W+14, y+44, f"{k} of {n}", INK, 34)
kit.O = "analysis/audio-lists/"; kit.save(im, "known-answers.png")
