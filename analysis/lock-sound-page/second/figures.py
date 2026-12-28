"""Draws layers.png (what is heard when in LOCK) and cuts three clips. From the project's top folder:
  nice python3 -B analysis/lock-sound-page/second/figures.py
Times: Hearthstone (11,236,451 - byte) / 1,500; Doom 3 2.64 + (5,836,800 - byte) x 32.698 / 48,000, with the parts of the two programs in analysis/lock-page/worked_example.txt; the silences from heard.txt."""
import sys, glob, subprocess; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
OUT = "analysis/lock-sound-page/second/"; PINK = "#d98cc0"; ZERO = "#3a3a3a"; GREY = "#9b9b98"; END = 1644.74; SOUND = 1643.85
t = lambda s: 10 + s / END * 980; H = lambda b: (11236451 - b) / 1500; D3 = lambda b: 2.64 + (5836800 - b) * 32.698 / 48000
im, d = sheet(800)
def bar(y, parts):
    for a, z, c, l in parts:
        d.rectangle([t(a), y, max(t(z) - 3, t(a) + 1), y + 76], fill=c)
        if l: d.text(((t(a) + t(z)) / 2, y + 38), l, font=font(34), fill=BG, anchor="mm")
    d.rectangle([t(26.2), y - 5, t(33.9), y + 81], fill="#ffffff")
words(d, 10, 42, "Left: Hearthstone.exe, from its end backward"); bar(62, ((0, H(10679296), ORANGE, "pictures"), (H(10679296), H(8799232), BLUE, "tables and data"), (H(8799232), SOUND, GREEN, "")))
words(d, 10, 200, "Left: DOOM3.exe, from its end backward"); bar(220, ((2.64, D3(5698478), ZERO, ""), (D3(5698478), D3(5468160), GREY, ""), (D3(5468160), D3(5001216), ORANGE, "pictures"), (D3(5001216), D3(3452928), BLUE, "tables and data"), (D3(3452928), 1642.6, GREEN, "")))
words(d, 10, 358, "Right: very likely a third file"); bar(378, ((1.9, 1590.7, PINK, "one short block repeated, then the next"), (1590.7, END, ZERO, "")))
for m in (0, 5, 10, 15, 20, 25): d.line([t(m * 60), 470, t(m * 60), 484], fill=DIM, width=3); words(d, t(m * 60) + (12 if not m else 0), 508, str(m) if m < 25 else "25 min", DIM, 34, "mm")
for x, y, c, l in ((10, 580, ZERO, "silent"), (250, 580, GREY, "address table"), (620, 580, GREEN, "code"), (10, 640, "#ffffff", "0:26 to 0:34: the voice, and another sound beneath it")): d.rectangle([x, y - 30, x + 34, y + 4], fill=c); words(d, x + 48, y, l, INK, 34)
words(d, 10, 710, "The left side is both programs at once.", DIM, 34); words(d, 10, 760, "The right side is silent for its last 54 seconds.", DIM, 34); im.save(OUT + "layers.png", optimize=True); print("layers.png", im.size)
v = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
def clip(n, f): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", v, "-filter_complex", f, "-map", "[o]", "-b:a", "128k", OUT + n], check=True)
P = ((26.26, 27.25), (28.20, 29.25), (30.22, 31.15), (32.20, 33.18))        # the four pauses, analysis/lock-under-voice/levels.txt, a little shorter
clip("pauses.mp3", ";".join(["[0:a:0]asplit=4" + "".join(f"[s{i}]" for i in range(4))] + [f"[s{i}]atrim={a}:{z},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={z - a - .02}:d=0.02[p{i}]" for i, (a, z) in enumerate(P)]) + ";" + "".join(f"[p{i}]" for i in range(4)) + "concat=n=4:v=0:a=1,volume=-8dB[o]")
for n, a, s, c in (("doom-begins", 91, 12, 0), ("end", 1636, 8.7, 0)): clip(n + ".mp3", f"[0:a:0]atrim={a}:{a + s},asetpts=PTS-STARTPTS,pan=mono|c0=c{c},volume=-12dB,afade=t=in:d=0.05[o]")
