"""Calculates the low bytes of LOCUS's WAV file from one starting number and compares them with the videos. Needs only the videos: no libcef.dll and no file of the game.
   nice python3 -B analysis/locus-page/v2/follow.py FOLDER_WITH_THE_VIDEOS > analysis/locus-page/v2/follow.txt
For each soundtrack: the sound from its beginning to the first multiple of 220,500 values of the WAV file, and 14,000 values more, read 360 times a second.
The file's own bytes are read from every second value (analysis/locus-values/tofile.py). Audacity's published rule then gives the noise, and the noise the low byte.
FIRST is the number, in the WAV file, of the value that holds the first byte read of each soundtrack (value 14 or 15 of the sound). Nine come from the places in libcef.dll plus 18,296,400, three from analysis/locus-dither/game_follow.txt.
Printed: the likeness of calculated and heard heights and the share of low bytes read as calculated (all negative n count as one, since they sound alike). Then the same with the soundtrack 1 or 2 bytes beside its place, with the random numbers one draw late, and for the best of 20 other starting numbers.
The likeness stays well under 1 because the bytes come from the sound and not from the file: a wrong byte changes the last digit of a 32-bit sum, and so now and then the rounding of n by one. The calculation then goes astray for some hundred values and falls in again by itself.
With the bytes of the public libcef.dll it does not (analysis/locus-dither/follow_all.txt)."""
import glob, os, subprocess, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../../locus-values"); from decode import law; from tofile import piece
SEED, LIB, BLOCK, F = 1479098033, 18296400, 220500, np.float32; COEF = [F(q) for q in (2.033, -2.165, 1.959, -1.590, .6149)]; L = law("alaw")
PLACE = {3: 1810548, 1: 6527445, 15: 11244341, 12: 15961237, 8: 20678133, 0: 28143578, 13: 42294341, 4: 47011237, 9: 56445030}
FIRST = {n: LIB + p for n, p in PLACE.items()}; HIGH = {3: 14, 1: 15, 15: 15, 12: 14, 8: 14, 0: 14, 13: 15, 4: 14, 9: 15}   # align.txt: the value of the sound that holds that byte
FIRST |= {2: -22, 14: 4716948, 6: 9433845}; HIGH |= {2: None, 14: None, 6: None}   # "first high byte": the first high byte from value 14 on
def ahead(s, n):
    a, c, A, C = 1, 0, 214013, 2531011; n %= 1 << 32
    while n: a, c = (a * A & 0xffffffff, c * A + C & 0xffffffff) if n & 1 else (a, c); A, C = A * A & 0xffffffff, C * A + C & 0xffffffff; n >>= 1
    return a * s + c & 0xffffffff
def noise(b, first, seed=SEED, late=0, beside=0):
    """n of the values first, first+1 ... (first = the start of a block), for the file bytes b: 16-bit value = (b - 128) x 256 + n"""
    s = ahead(seed, 2 * (first + beside) + late); e = [F(0)] * 5; out = np.empty(len(b), int)
    for i, c in enumerate(b.tolist()):
        s = s * 214013 + 2531011 & 0xffffffff; p = s >> 16 & 32767; s = s * 214013 + 2531011 & 0xffffffff; q = s >> 16 & 32767; v = (c - 128) * 256; x = F(v)
        for k, z in zip(COEF, e): x = x + z * k
        o = int(np.rint(x + ((F(p) / F(32767) - F(.5)) + (F(q) / F(32767) - F(.5))))); e = [x - F(o)] + e[:4]; out[i] = max(o, -32768) - v
    return out
def heard(folder, n, k0, count):
    """count values of LOCUS n from value k0 on, at the best of 24 moments within a value; high bytes with their sign turned"""
    f = glob.glob(f"{folder}/♐LOCUS {n}-*.webm")[0]; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-t", str((k0 + count) / 360 + 1), "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0,aresample=8640:filter_size=128:cutoff=0.99",  "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4")
    ku = lambda v: ((v - v.mean()) ** 4).mean() / v.var() ** 2; cut = lambda p, m: x[p + 24 * k0::24][:m].astype("f8") * 128
    def scatter(p):   # how far the low bytes lie from the heights that they can have
        z = cut(p, 16384); z[1::2] *= -1; z = piece(z)[0][1024:15360:2]; return np.minimum((z[:, None] - L[[0, 1, 2, 3, 4, 5, 255]]) ** 2, 9).min(1).mean()
    p = min(sorted(range(24), key=lambda p: -ku(cut(p, count)))[:7], key=scatter); return cut(p, count), p   # the seven sharpest moments, then the one with the least scatter
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
before = 2384
def one(folder, n, count=16384):
    f = FIRST[n]; h = HIGH[n]; r = None
    for h in ([h] if h else [14, 15]):   # LOCUS 2, 14 and 6: both are tried, since their list does not say which
        w = -(-max(f + 1, 1) // BLOCK) * BLOCK; w = w if w - f > before // 2 + 10 else w + BLOCK; k = h + 2 * (w - f) - 1 - before   # w: first value of a block; k: its low byte, less a lead
        y, p = heard(folder, n, k, count); y[1::2] *= -1; x, _, _ = piece(y); lo, hi = x[before::2], x[before + 1::2]; b = np.abs(hi[:, None] - L).argmin(1); b = b + (np.abs(lo - 3.5) < 4) & 255; q = noise(b, w); a = like(L[q & 255], lo)
        if r is None or a > r[0]: r = (a, h, p, w, b, lo, x, q, k)
    return r
if __name__ == "__main__":
    rng = np.random.default_rng(1); print("One starting number for all: 1479098033 before value 0 of the WAV file. Likeness: 1 = identical, 0 = unrelated")
    for n in (2, 14, 6, 3, 1, 15, 12, 8, 0, 13, 4, 9):
        a, h, p, w, b, lo, x, q, k = one(sys.argv[1], n); cls = lambda v: np.where((v & 255) > 127, -1, v & 255); right = np.abs(lo[:, None] - L[[0, 1, 2, 3, 4, 5, 6, 7, 255]]).argmin(1); right = np.array([0, 1, 2, 3, 4, 5, 6, 7, -1])[right]
        run = lambda **k: noise(b, w, **k); score = lambda z: (like(L[z & 255], lo), float(np.mean(cls(z) == right)))
        beside = max(score(run(beside=d)) for d in (-2, -1, 1, 2)); late = score(run(late=1)); other = max(score(run(seed=s)) for s in [SEED - 1, SEED + 1] + rng.integers(1, 2 ** 31, 18).tolist()); a = score(q)
        say = lambda t: f"likeness {t[0]:.3f}, right {t[1]:.3f}"
        print(f"LOCUS {n:2d}: from value {w:,} of the WAV file, {(k + before) / 360:.1f} s into the video, {len(b)} low bytes: {say(a)} | 1 or 2 bytes beside: {say(beside)} | one draw late: {say(late)} | best of 20 other numbers: {say(other)}", flush=True)
