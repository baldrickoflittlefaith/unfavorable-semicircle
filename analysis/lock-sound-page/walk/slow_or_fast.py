"""Why the files survive YouTube's sound compression: an experiment of this project, NOT taken from a video. 90,000 bytes of a program are turned into sound, one byte a height, at several speeds,
compressed with Opus at the rate of LOCK's soundtrack (189 kbit/s, stereo), and read back. Marks: none; a demonstration. Needs ffmpeg with libsoxr and libopus.
  nice python3 -B analysis/lock-sound-page/walk/slow_or_fast.py FILE > analysis/lock-sound-page/walk/slow_or_fast.txt      (FILE: any program of a megabyte or more; libpython3.14.so was used, with bytes from its middle)"""
import sys, subprocess, tempfile, os, numpy as np
raw = np.fromfile(sys.argv[1], np.uint8); a = len(raw) // 2; B = raw[a:a + 90000]; rnd = np.random.default_rng(1).integers(0, 256, 90000).astype(np.uint8); D = tempfile.mkdtemp()
run = lambda *c, i=None: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *c] if i is None else ["ffmpeg", "-v", "error", "-y", *c], input=i, capture_output=True, check=True).stdout
less = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
def trip(b, n, coded=True, kbit=189):
    x = ((b.astype(float) - 128) / 128 * .35).astype("<f4"); rate = 48000 // n; wav, op = D + "/a.wav", D + "/a.opus"
    st = np.repeat(x[:, None], 2, 1); st[:, 1] = 0; run("-f", "f32le", "-ar", str(rate), "-ac", "2", "-i", "-", "-af", "aresample=48000:resampler=soxr:precision=28", "-c:a", "pcm_f32le", wav, i=st.tobytes())
    if coded: run("-i", wav, "-c:a", "libopus", "-b:a", f"{kbit}k", op)
    y = np.frombuffer(run("-i", op if coded else wav, "-map", "0:a", "-ar", "48000", "-f", "f32le", "-"), "<f4").reshape(-1, 2)[:, 0].astype(float)
    best = (-9,)
    for lag in np.linspace(-n, n, 33 if n < 8 else 2 * n + 1):           # the value at the moment of each byte
        v = np.interp(np.arange(len(b)) * n + lag, np.arange(len(y)), y); r = np.corrcoef(less(v)[50:-50], less(b.astype(float))[50:-50])[0, 1]
        if r > best[0]: best = (r, v)
    r, v = best; k = np.polyfit(v, b, 1); e = np.abs(np.round(np.polyval(k, v)).clip(0, 255) - b); return r, (e == 0).mean(), np.median(e)
for name, b in (("bytes of a program", B), ("random bytes", rnd)):
    print(name, "| share of zeros", round(float((b == 0).mean()), 2))
    for n in (1, 2, 4, 8, 16, 32):
        o = [trip(b, n, False)] + [trip(b, n, True, k) for k in (189, 96)]
        print(f"  {n:2} samples a byte, {48000 // n:5} bytes a second: " + " | ".join(f"{w}: likeness {r:.3f}, exact {ex:.0%}, middle error {md:.0f}" for w, (r, ex, md) in zip(("not compressed", "189 kbit/s", "96 kbit/s"), o)))
