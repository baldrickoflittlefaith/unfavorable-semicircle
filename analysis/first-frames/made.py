"""E and J of CHECKS.txt: numbered films made here, saved again at 30 (or 15) pictures a second by ffmpeg. Which picture does each saved frame show, and how many are there?
Run from the project folder:  nice PYTHON -B analysis/first-frames/made.py WORK > analysis/first-frames/made.txt
A film is uncompressed: 8 x 8 grey pixels hold the number in binary. 'late' = the film begins that many seconds after the sound (0 = together). Three ways of saving: "cfr" (constant rate at the end), "fps filter, near" and "fps filter, down"."""
import subprocess, sys, os, numpy as np
W = sys.argv[1]; print(subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.split("\n")[0])
def film(n): b = (np.arange(n)[:, None] >> np.arange(32)) & 1; f = np.repeat(b, 2, 1).astype(np.uint8) * 255; return f.reshape(n, 8, 8).tobytes()
def save(n, r, how, late=0., out=30, sound=None):
    raw = f"{W}/n{n}.gray"
    if not os.path.exists(raw): open(raw, "wb").write(film(n))
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-itsoffset", f"{late:.6f}", "-f", "rawvideo", "-pixel_format", "gray", "-video_size", "8x8", "-framerate", str(r), "-i", raw]
    if late or sound: c += ["-f", "lavfi", "-t", f"{n / float(eval(str(r))):.4f}", "-i", "anullsrc=r=44100:cl=mono"]
    c += {"cfr": ["-fps_mode", "cfr", "-r", str(out)], "near": ["-vf", f"fps={out}:round=near", "-fps_mode", "passthrough"], "down": ["-vf", f"fps={out}:round=down", "-fps_mode", "passthrough"]}[how] + ["-map", "0:v", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    x = np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.uint8).reshape(-1, 64)[:, ::2] > 127; return (x << np.arange(32)).sum(1)
T = 1024 / 44100; print("E. 300 pictures, 30 (15) a second, saved at the same rate, constant")
for r, late, what in ((30, 0, "film and sound together"), (30, T, "film 1,024 samples late"), (15, T, "15 a second, 1,024 samples late")): x = save(300, r, "cfr", late, r, True); print(f"   {what}: {len(x)} frames, first {x[:5].tolist()}, last {x[-3:].tolist()}")
G = [("BRINE", 10000, "111/2", 5407, "order 0 1 2 3 4 6 8 9 11 13 15 17 19"), ("BREADTH", 893712, "34", 788571, "-"), ("CLEAN", 32768, "31", 31714, "frames 0 and 1 the same"), ("BRILL 49999", 50000, "38", 39474, "0 1 2 3 5 .."), ("BROTHER 0", 8196, "23", 10690, "repeat first at frame 3"), ("FOND", 5700, "4", 42751, "changes at 8 16 23 31")]
print("J. count and first frames")
for t, n, r, want, how_ in G:
    print(f"{t}: {n} at {r}; wanted {want} frames, {how_}")
    for how in ("cfr", "near", "down"):
        for late, nm in ((0, "together"), (T, "1,024 samples late"), (1 / eval(r), "one picture late")):
            x = save(n, r, how, late); ch = (np.flatnonzero(np.diff(x[:60])) + 1)[:5].tolist(); print(f"   {how}, {nm}: {len(x)} frames{' = COUNT' if len(x) == want else ''} | {x[:13].tolist() if t != 'FOND' else 'changes at ' + str(ch)} | last {x[-2:].tolist()}", flush=True)
