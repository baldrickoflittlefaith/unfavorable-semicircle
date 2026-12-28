"""Shows how much of a computer file is left after it was played as sound and compressed. Written to
be read.

    python3 bytes_survive.py jfxwebkit.dll        or any other file of 200,000 bytes or more

This is an experiment and not a measurement of a video. The file is read as numbers, never run.

HOW. 1. 90,000 bytes from the middle of the file become the heights of a wave, one byte each, at
several speeds. 2. ffmpeg brings the wave to 48,000 heights a second with the method that Audacity
uses, and compresses it with Opus, the format of LOCK's soundtrack, at the same rate of data (189
kbit/s) and at half of it. 3. The wave is read again at the moments of the bytes, and each height is
turned back into the nearest whole number from 0 to 255.

LIKENESS is 1 if the heights rise and fall as the bytes do, and 0 if they are unrelated. EXACT is
the share of the bytes that come back as they were. ERROR is the middle error, of 255.

CONTROLS. The same without compression, and random bytes in place of the file.

EXPECTED. With jfxwebkit.dll at 1,500 bytes a second, the speed in LOCK: likeness 0.97, and 22% of
the bytes exact, at both rates of data. Without compression it is 0.98 and 37%, so that much of the
loss comes from the slowing. How many bytes are exact depends on the file: random bytes 3%, and
libpython3.14.so, with which the experiment was first made, 7%.

NOT SHOWN. What YouTube's own encoder does, which is not the same program.

Needs Python 3, numpy and an ffmpeg with libsoxr and libopus.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

RATE = 48000
COUNT = 90000
SLOWER = (1, 2, 8, 32)                             # samples for each byte; LOCK has 32


def ffmpeg(*options, given=None):
    result = subprocess.run(["ffmpeg", "-v", "error", "-y", *options], input=given,
                            stdout=subprocess.PIPE)
    if result.returncode:
        sys.exit("This ffmpeg cannot do the experiment. It needs libsoxr and libopus.")
    return result.stdout


def without_slow_changes(numbers):
    return numbers - np.convolve(numbers, np.ones(9) / 9, "same")


def play_and_read(data, slower, rate_of_data, folder):
    """The bytes as sound, compressed unless rate_of_data is None, and read again."""
    wave = ((data.astype(float) - 128) / 128 * 0.35).astype("<f4")
    both = np.stack([wave, np.zeros_like(wave)], axis=1)       # the left side; the right is silent
    plain, coded = os.path.join(folder, "plain.wav"), os.path.join(folder, "coded.opus")
    ffmpeg("-f", "f32le", "-ar", str(RATE // slower), "-ac", "2", "-i", "-", "-af",
           f"aresample={RATE}:resampler=soxr:precision=28", "-c:a", "pcm_f32le", plain,
           given=both.tobytes())
    if rate_of_data:
        ffmpeg("-i", plain, "-c:a", "libopus", "-b:a", f"{rate_of_data}k", coded)
    heard = ffmpeg("-i", coded if rate_of_data else plain, "-ar", str(RATE), "-f", "f32le", "-")
    heard = np.frombuffer(heard, "<f4").reshape(-1, 2)[:, 0].astype(float)

    original, best = without_slow_changes(data.astype(float)), (-1, None)
    for shift in np.linspace(-slower, slower, max(33, 2 * slower + 1)):
        heights = np.interp(np.arange(len(data)) * slower + shift, np.arange(len(heard)), heard)
        alike = np.corrcoef(without_slow_changes(heights)[50:-50], original[50:-50])[0, 1]
        if alike > best[0]:
            best = alike, heights
    alike, heights = best
    read = np.round(np.polyval(np.polyfit(heights, data, 1), heights)).clip(0, 255)
    error = np.abs(read - data)
    return alike, (error == 0).mean(), np.median(error)


def main(name):
    data = np.fromfile(name, np.uint8)
    if len(data) < 2 * COUNT:
        sys.exit("The file is too short.")
    middle = data[len(data) // 2:][:COUNT]
    random = np.random.default_rng(1).integers(0, 256, COUNT).astype(np.uint8)
    with tempfile.TemporaryDirectory() as folder:
        for title, piece in (("the file", middle), ("CONTROL, random bytes", random)):
            print(f"{title}\n   bytes a second   data rate        likeness   exact   error")
            for slower in SLOWER:
                for rate_of_data in (None, 189, 96):
                    alike, exact, error = play_and_read(piece, slower, rate_of_data, folder)
                    how = f"{rate_of_data} kbit/s" if rate_of_data else "uncompressed"
                    print(f"   {RATE // slower:14,}   {how:12s}   {alike:10.2f}   {exact:5.0%}"
                          f"   {error:5.0f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}.")
    main(sys.argv[1])
