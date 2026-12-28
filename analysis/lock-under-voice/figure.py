"""figure.py : the picture beneath-the-letters.png. Loudness of both sides from 25 to 35 s in 20 ms steps, the clips laid end to end, and in blue what the clips alone would give at the loudness of the letters."""
import sys; sys.path.insert(0, "analysis/shorter-pages"); from kit import sheet, words, INK, DIM, ORANGE, BLUE; from common import *; import json
D = json.load(open(W+"place.json"))["letters"]; L = dec(LOCK, 2, 0, 40); x = dec(READ, 1); im, d = sheet(970); X = lambda t: 110+(t-25)/10*880; n = SR//50; g = [2.4, 12.1]
S = {c: CUT[c][0]+D[c]["lag"]/SR for c in "LOCK"}; E = {c: CUT[c][1]+D[c]["lag"]/SR for c in "LOCK"}
for s, (nm, y0) in enumerate((("Left side", 150), ("Right side", 560))):
    Y = lambda v: y0+(0-max(-70, min(0, v)))/70*300; words(d, 110, y0-22, nm)
    for v in (0, -20, -40, -60): d.line([110, Y(v), 990, Y(v)], fill="#2c2c2c", width=2); words(d, 100, Y(v), str(v), DIM, 30, "rm")
    for c in "LOCK":
        d.line([X(S[c]), y0, X(S[c]), y0+300], fill="#6a6a6a", width=2); a, b = int(CUT[c][0]*SR), int(CUT[c][1]*SR); q = [(X(S[c]+(k-a+n/2)/SR), Y(db(rms(x[k:k+n]))+g[s])) for k in range(a, b-n, n)]; q = [(u, v) for u, v in q if u < X(33.875)]; d.line(q, fill=BLUE, width=3)
        if s == 0: words(d, X((S[c]+min(E[c], 33.875))/2)+30, 60, c, INK, 44, "mm")
    d.line([X(33.875), y0, X(33.875), y0+300], fill="#6a6a6a", width=2)
    d.line([(X((k+n/2)/SR), Y(db(rms(L[k:k+n, s])))) for k in range(25*SR, 35*SR-n, n)], fill=ORANGE, width=3)
for t in (26, 28, 30, 32, 34): words(d, X(t), 895, f"0:{t}", DIM, 30, "mm")
words(d, 10, 955, "Orange: LOCK, loudness in dB.  Blue: the voice clips alone", INK, 32); im.save("analysis/lock-under-voice/beneath-the-letters.png", optimize=True); print(im.size)
