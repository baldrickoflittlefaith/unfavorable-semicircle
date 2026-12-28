"""page_ends.py: where each page of text begins and ends in the sound, to a hundredth of a character.
nice python3 -B analysis/poem-page/page_ends.py > analysis/poem-page/page_ends.txt      (from the project folder; numpy and ffmpeg; under 1 GB)
A page rests far from silence, so its first and last instants are where the wave crosses half way between its resting level and silence (0)."""
import glob, subprocess, numpy as np
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; SR = 44100; C = 441
F = {"FEND 2": glob.glob(A + "FEND 2-*")[0], "FEND 12": glob.glob(A + "FEND 12-*")[0], "FOND 0": glob.glob(A + "FOND 0-*")[0], "MAX TEND": glob.glob("one-offs/second-channel/*MAX_TEND*")[0]}
for n, f in F.items():
    c = 2 if n.startswith("FOND") else 1
    y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").reshape(-1, c)[:, -1]
    rest = np.median(y[100 * SR // 2:80 * SR]); k = len(y) // C; on = np.array([abs(np.median(y[i * C:i * C + C]) / rest) > .5 for i in range(k)])
    # a letter may lift one character above half way, so gaps shorter than a second are closed
    e = np.flatnonzero(np.diff(np.r_[0, on, 0])).reshape(-1, 2); runs = [list(e[0])]
    for a, b in e[1:]:
        if a - runs[-1][1] < 100: runs[-1][1] = b
        else: runs.append([a, b])
    print(n, "resting level %.4f" % rest)
    for a, b in runs:
        if b - a < 50: continue
        def cross(i):
            s = np.arange(max(0, (i - 2) * C), min(len(y), (i + 2) * C)); q = y[s] / rest > .5; d = np.flatnonzero(q[1:] != q[:-1]); return [round(float(s[0] + z + 1) / C, 2) for z in d]
        print("  characters %d to %d (%d) | crossings at the start %s, at the end %s" % (a, b, b - a, cross(a), cross(b)))
print("""
Reading of these figures. A character stands at a whole number, and its half-way crossings lie half a character to either side.
FEND 12: the last character stands at 121785 and the first at 0, so 121,786 characters are saved.
FOND 0: its first alphabet page ends with the character at 8729 (sound_checks.txt), so the poem page runs from 8730 to 130516: 121,787, one more than FEND.
The later alphabet pages hold 8,730 characters and begin abruptly at the place where the a belongs, one row before the b: the sound jumps from silence to about the level of an a and falls.""")
