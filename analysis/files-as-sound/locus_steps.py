"""Follows one sentence of LOCUS 2 through the four steps, and tests whether every second value really is turned over. Writes locus_steps.txt beside this script.
Run from the project folder: nice python3 -B analysis/files-as-sound/locus_steps.py VDIR
VDIR holds LOCUS2.npy and LOCUS2.aac.npy, the values of YouTube's two copies at 360 a second, made by analysis/locus-values/read.py.
Steps, in ordinary arithmetic: a file byte b is opened as plain 8-bit sound (128 is the middle), so its height is (b - 128) x 256 in 16 bits.
A WAV file stores that number as two bytes, the low one first: 0 and b with its top bit turned.
In the video the low byte is not always 0 but between -2 and 5, as if the saving program had added a little rounding noise. When it is below 0, the high byte is one lower. Both are then heights of A-law (ITU-T G.711).
Turning the top bit of a byte turns the sign of its A-law height. That is why every second value looked "turned over" in analysis/locus-values.
The test: the 44 bytes in front of the sound in a WAV file are not sound, so nothing turned their top bits. If the whole sound had been turned over at every second value, they would be turned too."""
import os, struct, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../locus-values"); from decode import law, load; from tofile import piece
V = sys.argv[1]; L = law("alaw"); out = []; say = lambda *a: (out.append(" ".join(map(str, a))), print(*a))
assert all(L[b ^ 128] == -L[b] for b in range(256))
T = b"This program cannot be run in DOS mode."; P = b"\x0e\x1f\xba\x0e\x00\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21"; FIRST = 186   # the value that holds the first byte of P, byte 64 of the file (analysis/locus-values/sentences.txt)
x, _, _ = piece(load(V, "LOCUS2", 1, 13, 13 + 16384)); x[1::2] *= -1   # heights as they are in the video, with the lost slow drift put back; x[0] is value 13
say("One sentence of LOCUS 2, step by step. Heights in units of 1/128 of full height.")
say("character | byte | as 8-bit sound, in 16 bits, with the noise | the two bytes in the WAV file | their heights in A-law | the two heights read in the video")
miss = []; NOISE = [0, 1, 2, 3, 4, 5, -1, -2]
for i, c in enumerate(T):
    k = FIRST + 2 * (len(P) + i) - 13; n = NOISE[np.abs(x[k - 1] - L[[v & 255 for v in NOISE]]).argmin()]   # the noise, read from the low byte alone
    v = max((c - 128) * 256 + n, -32768); lo, hi = struct.pack("<h", v); miss.append(x[k] - L[hi])
    say(repr(chr(c)), "|", c, "|", v, "|", lo, hi, "|", round(L[lo], 1), round(L[hi], 1), "|", round(x[k - 1], 1), round(x[k], 1))
say("typical miss of the", len(T), "characters:", round(float(np.sqrt(np.mean(np.square(miss)))), 2)); low = x[FIRST - 13 + 2 * len(P) - 1:][:2 * len(T):2]; say("low bytes: lowest", round(float(low.min()), 1), "highest", round(float(low.max()), 1))
raw = (np.load(V + "/LOCUS2.npy", mmap_mode="r")[:2000].astype("f8") + np.load(V + "/LOCUS2.aac.npy", mmap_mode="r")[:2000]) * 64
h = b"RIFF" + bytes(4) + b"WAVEfmt " + struct.pack("<IHH", 16, 1, 1) + bytes(8) + struct.pack("<HH", 2, 16) + b"data" + bytes(4); assert len(h) == 44
fixed = np.array([i for i in range(44) if not (4 <= i < 8 or 24 <= i < 32 or 40 <= i)]); q = L[np.frombuffer(h, "u1")]   # sizes and speeds are left out, since they are not known
def like(a, b): a, b = a - a.mean(), b - b.mean(); return float(a @ b / np.sqrt((a @ a) * (b @ b)))
s = (-1.) ** np.arange(44)
for name, w in (("as it is", q), ("every second value turned over", q * s)):
    r = np.array([like(raw[p:p + 44][fixed], w[fixed]) for p in range(1900)]); o = r.copy(); o[13] = 0
    say(f"\nheader of a WAV file, one channel, 16 bits, {len(fixed)} of its 44 bytes, {name}: likeness {r[13]:.3f} at value 13, which is 44 before the first value of the sound; elsewhere in the first 1,900 values {o.min():.3f} to {o.max():.3f}")
open(H + "/locus_steps.txt", "w").write("\n".join(out) + "\n")
