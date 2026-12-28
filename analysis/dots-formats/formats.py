"""Could the MP4 format itself turn the dots of the accepted videos (many, dark and light) into those of the disputed ones (two or three, nearly all light)? The disputed videos with dots are held only as MP4, the accepted long ones mostly as WebM. This was not noticed when the dots were compared.   python3 -B analysis/dots-formats/formats.py
Rule for a dot: that of analysis/dots-survey/lead_check.py, unchanged (over 25 levels out, strongest of its 3 x 3; plain frames of brightness 90 to 170; each picture once).
Prediction, fixed before running. If the format makes the difference: the MP4s of DUAL 5 and 9 and BROAD 4, 6 and 9 have under 4 dots a picture and under 5% dark ones, where their WebM copies have more. If it does not: the MP4 has at least 10% dark ones as well, or no dots at all where compression removes them (as in BRING), in which case light and dark ones go together.
Also: PAIRED. For the same frame in both copies, the share of the WebM's dark dots and of its light dots that are still there (within 1 pixel) in the MP4. A format that spares light dots and removes dark ones would show here."""
import glob, os, subprocess, numpy as np
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
def info(f): 
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=codec_name,width,nb_read_packets:format=duration", "-of", "default=nw=1", f], capture_output=True, text=True).stdout; d = dict(l.split("=") for l in r.split()); n = int(d["nb_read_packets"])
    s = sum(int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=size", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.replace(",", "").split()); return d["codec_name"], n, s * 8 / n, float(d["duration"])
def frames(f, dur, parts=20, n=150):
    out = []
    for k in range(parts):
        t = dur * (k + .5) / parts; b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", f, "-map", "0:v:0", "-frames:v", str(n), "-fps_mode", "passthrough", "-vf", "scale=50:50:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout; out.append(np.frombuffer(b[:len(b) // 2500 * 2500], np.uint8).reshape(-1, 50, 50).astype(float))
    return out
def dots(y):
    g = np.median(y)
    if not 90 <= g <= 170 or np.mean(np.abs(y - g) < 12) < .97: return None
    e = np.pad(y - g, 1); a = np.abs(e); nb = np.max([np.roll(a, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0); m = (a > 25) & (a > nb); return g, (m & (e > 0))[1:-1, 1:-1], (m & (e < 0))[1:-1, 1:-1]
def table(name, f):
    c, n, bits, d = info(f); F = frames(f, d); seen = set(); N = L = D = 0; none = 0
    for y in (y for p in F for y in p):
        r = dots(y)
        if r is None: continue
        k = (r[0], r[1].tobytes(), r[2].tobytes())
        if k in seen: continue
        seen.add(k); N += 1; l, q = int(r[1].sum()), int(r[2].sum()); L += l; D += q; none += l + q == 0
    print(f"{name:12} {os.path.splitext(f)[1]:5} {c:5} {bits:7.0f} bits a frame | pictures {N:5} | dots {(L + D) / max(N, 1):5.2f} | dark {D / max(L + D, 1):.2f} of {L + D} | without a dot {none / max(N, 1):.2f}", flush=True); return F
near = lambda m: np.max([np.roll(m, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1)], 0)
print("ACCEPTED, both copies")
for n in ("DUAL 5", "DUAL 9", "BROAD 4", "BROAD 6", "BROAD 9"):
    W, M = (glob.glob(f"{A}*{n}-*.{x}")[0] for x in ("webm", "mp4")); a, b = table(n, W), table(n, M); s = np.zeros(4)
    for p, q in zip(a, b):
        for y, z in zip(p, q):
            r, t = dots(y), dots(z)
            if r is None or t is None or abs(r[0] - t[0]) > 2: continue
            s += [r[1].sum(), (r[1] & near(t[1])).sum(), r[2].sum(), (r[2] & near(t[2])).sum()]
    print(f"      same frames: of {int(s[0])} light dots in the WebM {s[1] / max(s[0], 1):.2f} are in the MP4, of {int(s[2])} dark ones {s[3] / max(s[2], 1):.2f}")
print("ACCEPTED, held as MP4 only"); [table(n, f) for n, f in (("574016", T + "Twitter/♐574016.mp4"), ("CULLET", glob.glob("one-offs/ot-channel/*CULLET*.mp4")[0]))]
print("DISPUTED"); [table(n, f) for n, f in [(x, f"{T}Third YouTube/♐{x}.mp4") for x in ("PORT", "RUN", "CFO")] + [("FORM 0", T + "Third YouTube/FORM series/♐FORM 0.mp4"), ("FMI", sorted(glob.glob(glob.escape(T) + "Twitter/FMI series/*.mp4"))[0]), ("REVI", T + "Twitter/♐REVI.mp4")]]
