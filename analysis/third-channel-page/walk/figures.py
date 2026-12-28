"""Draws the time line and the pair of frames, and cuts the two handshakes, for the page on the third channel. From the project folder:
nice python3 -B analysis/third-channel-page/walk/figures.py
Pair of frames: each shows the average number of dots of its video, to the nearest whole number (5 and 3), and is the first such frame after the 100th that the rule of dots_short.py accepts and that keeps its video's usual share of dark dots, to the nearest whole dot (3 of 5, 0 of 3)."""
import subprocess, sys; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
W = "analysis/third-channel-page/walk/"; A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
R = [("Jul 2015", "", "LOCK posted, with files\nin its sound", BLUE), ("Apr 2016", "Frames are the pixels\nof a picture", "", INK), ("May 2016", "Handshake; light and\nsome black dots", "", INK), ("Sep 2017", "", "Accepted accounts\nclosed", BLUE), ("Nov 2017", "", "Second Twitter\naccount made", ORANGE), ("Dec 2017", "", "Third channel made;\nfirst video", ORANGE), ("Mar 2019", "", "List of real accounts,\nwithout the channel", BLUE), ("Jan 2020", "", "FORM, its last series,\nwith a file as sound", ORANGE), ("Jun 2022", "", "Answers, without\nthe channel", BLUE), ("Dec 2023", "Pictures found in\nLOCK's sound", "", INK), ("Dec 2026", "Dots counted; books\nread in the colors", "", INK)]
H = 112; im, d = sheet(100 + H * len(R)); words(d, 8, 44, "Publicly known", INK, 40); words(d, 610, 44, "Posted or done", INK, 40); d.line([500, 70, 500, 90 + H * len(R)], fill="#44444a", width=4)
for i, (t, l, r, c) in enumerate(R):
    y = 100 + H * i + H // 2 - 6; words(d, 500, y, t, DIM, 0 or 34, "mm"); side = l or r; x = 8 if l else 610
    for k, s in enumerate(side.split("\n")): words(d, x, y - 6 + k * 42, s, c, 34)
im.save(W + "timeline.png", optimize=True)

def pair(f, n, dark):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:v:0", "-vf", "scale=50:50:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; F = np.frombuffer(b, np.uint8).reshape(-1, 50, 50, 3)
    for k in range(100, len(F)):
        y = F[k].astype(float) @ (.299, .587, .114); a = y - np.median(y)
        if not 90 <= np.median(y) <= 170 or (abs(a) < 12).mean() < .97: continue
        s = np.pad(abs(a), 1); nb = np.max([np.roll(s, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0); m = ((s > 25) & (s > nb))[1:-1, 1:-1]
        if m.sum() == n and (m & (a < 0)).sum() == dark: print(f.split("/")[-1], "frame", k, "background", F[k][25, 25]); return F[k], m, a
im, d = sheet(560)
for x, t, c, (f, m, a) in ((10, "574016, accepted", INK, pair(A + "Twitter/♐574016.mp4", 5, 3)), (520, "COEF, third channel", ORANGE, pair(A + "Third YouTube/♐COEF.mp4", 3, 0))):
    words(d, x, 48, t, c, 38); put(im, f, x, 76, 470, 470)
    for v, u in zip(*np.nonzero(m)): ring(d, x + (u + .5) * 9.4, 76 + (v + .5) * 9.4, 18, "#ffffff" if a[v, u] > 0 else "#000000", 5)
im.save(W + "pair.png", optimize=True)
for n, f, s, ch in (("zufcho", "one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm", 2.78, "pan=mono|c0=c1"), ("run", A + "Third YouTube/♐RUN.mp4", .15, "pan=mono|c0=c0")):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(s), "-t", "1.1", "-i", f, "-vn", "-af", ch + ",volume=-14dB,afade=t=in:d=0.02,afade=t=out:st=1.05:d=0.05", "-b:a", "160k", W + f"handshake-{n}.mp3"])
