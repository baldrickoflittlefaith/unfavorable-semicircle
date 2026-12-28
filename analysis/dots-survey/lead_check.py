"""The lead's own check of the two dot styles: 600 even places in each video, one frame each; frames that are one plain colour of middling brightness (90 to 170), kept once per colour. A dot stands more than 25 levels out
and is the strongest of its 3 x 3. Counts dots lighter and darker than the background, and dots that are close to pure white (over 215). python3 -B lead_check.py"""
import glob, subprocess, numpy as np
T = "archive-org/unfavorablesemicircle_201912/"
def one(*g):
    for q in g:
        f = sorted(glob.glob(q, recursive=True))
        if f: return f[0]
V = [("accepted", n, one(*g)) for n, *g in (("STEM", "one-offs/**/*STEM*"), ("MOTH 20", T + "youtube2/*MOTH 20-*"), ("DUAL", "**/youtube2/*DUAL*.webm", "one-offs/**/*DUAL*"), ("LOCUS", T + "youtube2/*LOCUS*"), ("BREADTH", T + "youtube2/*BREADTH*", "one-offs/**/*BREADTH*"), ("SLIM", T + "youtube2/*SLIM*"), ("FEND", T + "youtube2/*FEND*"), ("CULLET", "one-offs/ot-channel/*CULLET*"))] + \
    [("disputed", n, one(*g)) for n, *g in (("DDR DONE", "**/*DDR*DONE*.mp4", "**/*DDR_DONE*.webm"), ("FMI", "**/*♐FMI*.mp4"), ("REVI", "**/*REVI*.mp4", "**/*REVI*.webm"), ("PORT", "**/*♐PORT*.webm", "**/*PORT*.mp4"), ("RUN", "**/*♐RUN*.mp4", "**/*♐RUN*.webm"), ("COEF", "**/*COEF*.webm", "**/*COEF*.mp4"), ("CFO", "**/*♐CFO*.mp4", "**/*♐CFO*.webm"), ("FORM", "**/FORM series/*"))]
for kind, name, f in V:
    if not f: print(kind, name, "no file"); continue
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    n = 0; L = D = W = none = 0; seen = set()
    vf = "scale=50:50:flags=area,format=gray"
    if d < 200: b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v:0", "-vf", vf, "-f", "rawvideo", "-"], capture_output=True).stdout
    else: b = b"".join(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(d * (k + .5) / 30), "-i", f, "-map", "0:v:0", "-frames:v", "150", "-vf", vf, "-f", "rawvideo", "-"], capture_output=True).stdout for k in range(30))
    Y = np.frombuffer(b[:len(b) // 2500 * 2500], np.uint8).reshape(-1, 50, 50).astype(float)
    for y in Y:
        g = np.median(y)
        if not 90 <= g <= 170 or np.mean(np.abs(y - g) < 12) < .97: continue
        e = np.pad(y - g, 1); a = np.abs(e); nb = np.max([np.roll(a, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0); m = (a > 25) & (a > nb)
        key = (g, tuple(np.flatnonzero(m)))
        if key in seen: continue
        seen.add(key); n += 1; l = int((m & (e > 0)).sum()); k = int((m & (e < 0)).sum()); L += l; D += k; W += int((m & (e + g > 215)).sum()); none += l + k == 0
    print(f"{kind:9}{name:9} pictures {n:5}  dots per picture {(L+D)/max(n,1):5.2f}  darker {D:5}  lighter {L:5}  share darker {D/max(L+D,1):.2f}  close to white {W/max(L,1):.2f} of the lighter  no dot {none/max(n,1):.2f}   {f.split('/')[-1][:44]}")
