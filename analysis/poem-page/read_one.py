"""read_one.py VIDEO [START]: print the page of text in one soundtrack, and the poem on it.   Needs only numpy and ffmpeg.
  python3 analysis/poem-page/read_one.py "FEND 12-aHdHjDQxbOo.webm"          (or FEND 5, 7, 9, 14: the page starts at once)
  python3 analysis/poem-page/read_one.py "FOND 0-3a9LSIXuKNc.webm" 87.31     (last channel; the page starts at 87.31 s)
  python3 analysis/poem-page/read_one.py "♐MAX_TEND MALFORM-rc__oa08k4Q.webm" 87.35
Known in advance: the first line of the poem (for the scale), and 100 characters a second in rows of 236 (from the alphabet page)."""
import subprocess, sys, numpy as np
RATE, SR, WIDTH = 100, 4410, 236                      # characters a second; samples a second to decode to; characters in a row
PAD = 3                                               # places before the first one measured: one on the first sample, one cut off, one added for display
KNOWN = "By the swing of the square man"              # used only to fit the straight line from level to byte

def sound(video, start):
    """step 1 and 2: the last channel on the scale of an 8-bit sound file (silence = 128), without anything above 50 Hz"""
    out = lambda *a: subprocess.run(a, stdout=subprocess.PIPE, check=True).stdout
    ch = int(out("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", video).split(b",")[0])
    raw = out("ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-")
    w = np.frombuffer(raw, "<f4").reshape(-1, ch)[:, -1].astype(float) * 128 + 128
    F = np.fft.rfft(w); F[np.fft.rfftfreq(len(w), 1 / SR) > RATE / 2] = 0; w = np.fft.irfft(F, len(w))[int(start * SR):]
    silent = np.convolve(np.abs(w - 128) < 8, np.ones(SR // 5), "valid") >= SR // 5                # 0.2 s of silence ends the page
    return w, int(np.argmax(silent) * RATE / SR) - 1

k = np.arange(-100, 101); SMEAR = .944 * np.sinc(.944 * k) * np.kaiser(201, 4)     # what one character comes back as: the top 5.6% of the band is missing
def solve(w, shift, n, smear=SMEAR):
    """step 3 and 4: one level a character, scaled so that a blank is 32 and silence is 128, with the smear undone"""
    v = np.interp((np.arange(n) + shift) * SR / RATE, np.arange(len(w)), w); blank = np.median(v)
    v = (v - blank) * 96 / (128 - blank); left = np.pad(v, 100); x = np.zeros(len(left))
    for limit in (60, 40, 25, 15, 8, 6):              # find the marks: take away the largest first, then smaller ones
        for _ in range(60):
            a = np.abs(left); a[:100] = a[-100:] = 0; peak = np.flatnonzero((a >= limit) & (a >= np.roll(a, 1)) & (a >= np.roll(a, -1)))
            if not len(peak): break
            for p in peak: q = left[p] / smear[100]; x[p] += q; left[p - 100:p + 101] -= q * smear
    on = x != 0; back = lambda z: on * np.convolve(z, smear[::-1], "same")            # then their exact sizes, all together (least squares)
    g = back(left); d = g; size = g @ g
    for _ in range(100):
        e = np.convolve(d, smear, "same"); t = size / (e @ e + 1e-9); x += t * d; left -= t * e; g = back(left); size, old = g @ g, size; d = g + size / old * d
        if size < 1e-4: break
    return 32 + x[100:-100], left.std(), blank, v

def learn(level, v):
    """the smear as this copy really has it: the 201 weights that best rebuild the wave from the marks found so far (least squares)"""
    near = np.flatnonzero(np.convolve(level != 32, np.ones(5), "same"))
    return np.linalg.lstsq(np.lib.stride_tricks.sliding_window_view(np.pad(level - 32, 100), 201)[near][:, ::-1], v[near], rcond=None)[0]

def measure(w, count):
    """steps 3 and 4 in full: find the instant, solve, learn the smear, solve again"""
    s = instant(w); level, _, _, v = solve(w, s, count); return (s, *solve(w, s, count, learn(level, v)))

def instant(w):
    """the sampling instant, in characters after the start, that leaves the least unexplained"""
    s = min(np.arange(0, 1, .02), key=lambda s: solve(w, s, 5000)[1])
    return min(s + np.arange(-.02, .021, .0025), key=lambda s: solve(w, s, 20000)[1])

def characters(level):
    """step 5, UTF-8: a level near 194 begins a symbol of two bytes, one near 226 a symbol of three. {place on the page: byte number}"""
    page = {}; i = place = 0
    while i < len(level):
        if level[i] != 32: page[place] = i
        i += 1 if level[i] < 150 else 2 if level[i] < 212 else 3; place += 1
    return page

def track(page):
    """step 7: the longest chain in which each character is one place down or right of the last; a skipped place is a space"""
    best = {}
    for c in sorted(page):
        best[c] = (1., None, 1)
        for n in range(1, 11):
            for down in range(n + 1):
                for p in {c - down * WIDTH - (n - down), c - down * WIDTH + (n - down) * (down > n - down)}:
                    if p in best and p < c:
                        s = best[p][0] + 1 - .45 * (n - 1) - .02 * (down == 0) - .25 * (p > c - down * WIDTH)
                        if s > best[c][0]: best[c] = (s, p, n)
    c = max(best, key=lambda c: best[c][0]); path = []
    while c is not None: path.append((c, page[c], best[c][2])); c = best[c][1]
    return path[::-1]                                 # (place on the page, byte number, places moved)

def char(b): b = round(float(b)); return chr(b) if 32 < b < 127 else "\n" if 8 < b < 16 else "\ufffd"
def text(path, byte): return "".join(" " * (n - 1) * (j > 0) + char(byte[i]) for j, (_, i, n) in enumerate(path)).replace("\n\n", "\n")

if __name__ == "__main__":
    w, count = sound(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0.); shift, level, left, blank, _ = measure(w, count)
    print("%d bytes; sampled %.4f of a character in; a blank rests at %.2f; %d marks; left over %.3f" % (count, shift, blank, (level != 32).sum(), left))
    page = characters(level); path = track(page); known = [ord(q) for q in KNOWN if q != " "]
    slope, offset = np.polyfit(level[[i for _, i, _ in path[:len(known)]]], known, 1); byte = slope * level + offset      # step 6
    print("byte = %.4f x level %+.3f" % (slope, offset))
    for row in range(40): print("%3d |%s" % (row + 1, "".join(char(byte[page[q]]).replace("\n", "|") if q in page else " " for q in range(row * WIDTH - PAD, (row + 1) * WIDTH - PAD)).rstrip()))
    print(text(path, byte))
    try: table = [l.rstrip("\n").split("\t") for l in open("analysis/poem/letters.tsv", encoding="utf-8")][1:]
    except OSError: sys.exit()
    got = {i: char(byte[i]).replace("\n", "<line end>") for _, i, _ in path}
    print("agrees with letters.tsv in %d of %d characters; %d of those places are on the path" % (sum(got.get(int(r[6])) == r[5] for r in table), len(table), sum(int(r[6]) in got for r in table)))
