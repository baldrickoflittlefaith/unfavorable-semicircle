"""Shows that the sound of HULL is a computer file played as sound, and finds the same file in the
clip 150399, posted a year and a half earlier. Written to be read.

    python3 hull_file.py HULL_VIDEO                test 1 and 2, with the video HULL (0.3 MB)
    python3 hull_file.py OTHER_VIDEO               the same with another video, as a control
    python3 hull_file.py HULL_VIDEO CLIP_150399    all three tests
    python3 hull_file.py download                  fetches HULL from the Internet Archive first

The clip 150399 (0.1 MB) is in the archive of 2023, in "First Youtube/original unnamed
series/100000". The wiki's page about downloading says how a single file is taken out of that
archive.

THE IDEA. A computer file is a row of numbers from 0 to 255, its bytes. A sound program that opens
any file as sound makes each byte into one height of the wave: 0 is the lowest and 255 the
highest.

TEST 1, KNOWN WORDS. This is the evidence that the sound is a file. Files of the Unreal Engine 4, a
program for making games, store the words K2Node, Target and Target one after the other, each with
its length before it and a zero after it. The program turns these 31 bytes into a wave and looks
for it in HULL. It does the same with a sentence that the engine writes into its files. CONTROLS:
the same bytes in 100 random orders, and other videos, in which the words must not be found.

TEST 2, THE RATE. If the sound holds bytes, how many follow in a second? The wave moves fast
between two bytes that differ, so the moments of fast movement must beat steadily. The program
measures every rate from 300 to 4,200 a second. CONTROL: the same movements in random order. This
gives the rate ONLY AND IS NO EVIDENCE OF BYTES, because many harsh sounds have such a beat. FOLD
and UPRIGHT, in which no file was found, have one too, 29.3 and 13.8 times stronger than its
surroundings.

TEST 3, THE SAME FILE. The wave of 150399 has one byte in every sample, 44,100 a second. HULL is
read at its clock, 1,829.725 a second, and laid on every place of 150399. This is done with two
pieces of HULL: 0:00.85 to 0:12.1, and 0:15.95 to the end. Each piece is also cut into four
quarters, and each looks for its place alone. CONTROL: the piece backward, and the best other
place.

EXPECTED. 1: the words at 14 places with a likeness of 0.93 to 0.94, other orders 0.63 at most; the
sentence at 2 places with 0.97 to 0.98, other orders 0.32 at most; "not found" for FOLD (0.85
and 0.27 at best) and UPRIGHT (0.46 and 0.29). The 0.85 comes from slow waves in FOLD, which rise
three times as the three words do. The sentence has no such simple shape and is the stronger
evidence. 2: 1,829.7 a second, 29 and 16 times stronger than its surroundings. 3: likeness 0.61 and
0.68 at one place each, elsewhere 0.13 at most; all four quarters agree. Likeness is 0 for unrelated
and 1 for identical waves. Test 3 stays far from 1 because both videos were compressed. 150399 plays
the file 24 times faster, so most of its detail was lost.

NOT SHOWN: who made the file, and what the pictures of HULL are. The pictures are not used here.
Needs Python 3, numpy and ffmpeg.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

SAMPLES = 44100  # heights of the wave in a second
RATE = 1829.725  # bytes a second in HULL, as the wiki gives it. Test 2 finds it anew
ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
HULL = "\u2650HULL-td2T8X1V8P4.webm"
SHA1 = "7f2dd796f45fb99601708306060cb7113d2c8e23"  # the checksum that the Internet Archive states


# ------------------------------------------------ Helpers


def wave_of(file):
    """The sound of a video, one height from -1 to 1 for each sample. The channels of HULL are
    almost equal."""
    sound = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            file,
            "-vn",
            "-ac",
            "1",
            "-ar",
            str(SAMPLES),
            "-f",
            "f32le",
            "-",
        ],
        stdout=subprocess.PIPE,
    ).stdout
    if not sound:
        sys.exit(f"ffmpeg found no sound in {file!r}.")
    return np.frombuffer(sound, "<f4").astype(float)


def likeness_at_every_place(long, short):
    """Slides the short wave along the long one and returns the correlation at each place. The
    Fourier transform does all places at once."""
    size = 1 << (len(long) + len(short)).bit_length()
    short = short - short.mean()
    products = np.fft.irfft(np.fft.rfft(long, size) * np.conj(np.fft.rfft(short, size)), size)
    sums = np.concatenate([[0], np.cumsum(long)])
    squares = np.concatenate([[0], np.cumsum(long**2)])
    n = len(short)
    spread = (squares[n:] - squares[:-n]) - (sums[n:] - sums[:-n]) ** 2 / n
    return products[: len(long) - n + 1] / np.sqrt(np.maximum(spread, 1e-6) * (short @ short))


def best_places(likeness, limit, apart):
    """The places with a likeness over the limit, the best first, and the best likeness that is
    left."""
    likeness, places = likeness.copy(), []
    while len(likeness) and likeness.max() > limit:
        place = int(likeness.argmax())
        places.append(place)
        likeness[max(0, place - apart) : place + apart] = -1
    return places, likeness.max()


# ------------------------------------------------ Test 2: the rate


def strongest_rate(movement):
    """Returns the rate that stands out most from the rates around it, and how many times stronger
    it is."""
    size = 1 << 21
    strength = np.abs(np.fft.rfft((movement - movement.mean()) * np.blackman(len(movement)), size))
    rates = np.arange(len(strength)) * SAMPLES / size
    centres = np.arange(200, 4400, 100)  # the usual strength within 100 of each centre
    usual = [np.median(strength[np.abs(rates - centre) < 100]) for centre in centres]
    wanted = (rates > 300) & (rates < 4200)
    stands_out = np.where(wanted, strength / np.interp(rates, centres, usual), 0)
    return rates[stands_out.argmax()], stands_out.max()


def test_the_rate(wave):
    print("\n2. THE RATE of the movements of the wave. Many harsh sounds have one, so it is no "
          "evidence of bytes")
    for begin, end in ((0.85, 12.1), (15.95, 20.3)):
        movement = np.diff(wave[int(begin * SAMPLES) : int(end * SAMPLES)]) ** 2
        if len(movement) < SAMPLES or not movement.any():
            print(f"   {begin:5.2f} to {end:5.2f} s: not found, too little sound there")
            continue
        rate, times = strongest_rate(movement)
        shuffled = np.random.default_rng(0).permutation(movement)
        other_rate, other_times = strongest_rate(shuffled)
        print(
            f"   {begin:5.2f} to {end:5.2f} s: {rate:8.2f} a second, {times:.1f} times "
            "stronger than its "
            f"surroundings\n      CONTROL, movements shuffled: "
            f"{other_rate:8.2f} a second, {other_times:.1f} times"
        )


# ------------------------------------------------ Test 1: known words


def stored(word):
    """A word as the engine stores it: its length with the closing zero, in four bytes; the word;
    the zero."""
    return (len(word) + 1).to_bytes(4, "little") + word.encode() + b"\0"


def played(data, louder=1.0):
    """The wave that these bytes give at the rate of HULL. Between two bytes the wave runs
    smoothly, by the usual formula for changing the rate of a sound (sinc). Heights beyond -1 and
    1 are cut off."""
    heights = (np.frombuffer(data, np.uint8) / 128 - 1) * louder
    heights = np.pad(heights, 24, mode="edge")
    time = np.arange(24, len(heights) - 24, RATE / SAMPLES)  # in bytes
    distance = time[:, None] - np.arange(len(heights))[None]
    weights = np.sinc(distance) * np.cos(np.pi * np.clip(distance / 24, -0.5, 0.5)) ** 2
    return np.clip(weights @ heights, -1, 1)


def test_the_words(wave):
    print("\n1. KNOWN WORDS of the Unreal Engine 4")
    words = stored("K2Node") + stored("Target") + stored("Target")
    sentence = (
        b"This node is disabled and will not be called. Drag off pins to build functionality."
    )
    chance = np.random.default_rng(1)
    for name, data, louder in (
        ("K2Node, Target, Target", words, 1.0),
        ("the sentence", sentence, 2.85),
    ):
        likeness = likeness_at_every_place(wave, played(data, louder))
        places, left = best_places(likeness, 0.9, 400)
        others = [
            likeness_at_every_place(
                wave, played(bytes(chance.permutation(list(data))), louder)
            ).max()
            for _ in range(100)
        ]
        if places:
            print(
                f"   {name}: {len(places)} places with a likeness of "
                f"{likeness[places].min():.2f} to {likeness.max():.2f}; next best {left:.2f}"
            )
            print(
                "      at",
                ", ".join(f"{place / SAMPLES:.2f}" for place in sorted(places)),
                "seconds",
            )
        else:
            print(f"   {name}: NOT FOUND. No place reaches 0.90; the best has {left:.2f}")
        print(f"      CONTROL, the same bytes in 100 random orders: {max(others):.2f} at most")


# ------------------------------------------------ Test 3: the same file in 150399


def read_at_the_clock(wave, begin, end):
    """The height of the wave once for each byte. The clock can start at any moment. The right one
    is where the heights differ most, because between two bytes the wave passes through middle
    values."""
    count = int((end - begin) * RATE)
    readings = []
    for start in np.arange(0, 1, 0.05):
        moments = (begin + (np.arange(count) + start) / RATE) * SAMPLES
        readings.append(np.interp(moments, np.arange(len(wave)), wave))
    return max(readings, key=np.std)


def test_the_file(wave, clip):
    print("\n3. THE SAME FILE in 150399")
    # Most bytes of the file are 0. There the compression has left ripples, which are levelled out
    clip = np.maximum(clip, np.median(clip))
    for name, begin, end in (("first piece", 0.85, 12.1), ("second piece", 15.95, 20.3)):
        piece = read_at_the_clock(wave, begin, end)
        likeness = likeness_at_every_place(clip, piece)
        place = int(likeness.argmax())
        _, elsewhere = best_places(likeness, likeness.max() - 1e-9, 200)
        quarter = len(piece) // 4
        alone = [
            int(likeness_at_every_place(clip, piece[k * quarter : (k + 1) * quarter]).argmax())
            - k * quarter
            for k in range(4)
        ]
        backwards = likeness_at_every_place(clip, piece[::-1]).max()
        print(
            f"   {name}, {len(piece):,} bytes: likeness {likeness[place]:.2f} "
            f"at sample {place:,}, "
            f"next best place {elsewhere:.2f}"
        )
        print(
            "      its four quarters, each alone, put its beginning at",
            ", ".join(f"{a:,}" for a in alone),
        )
        print(f"      CONTROL, backward: {backwards:.2f} at most")
    print(
        "   Both pieces come from the end of the file, one after the other. "
        "The wiki counts the places from the"
        "\n   first byte that is heard, about 1,600 samples after the start of the clip's sound."
    )


def main(hull, clip=None):
    wave = wave_of(hull)
    print(f"{os.path.basename(hull)}: {len(wave) / SAMPLES:.2f} seconds of sound")
    if len(wave) < SAMPLES:
        sys.exit("Not found: the sound is shorter than one second.")
    test_the_words(wave)
    test_the_rate(wave)
    if clip:
        test_the_file(wave, wave_of(clip))
    else:
        print(
            "\n3. Left out. It needs the clip 150399 as a second file. "
            "The first lines of this program say"
            "\n   where it is."
        )


def download():
    if not os.path.exists(HULL):
        address = ADDRESS + urllib.parse.quote(HULL)
        print("downloading", address, flush=True)
        try:
            urllib.request.urlretrieve(address, HULL + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe file can be saved by hand from there.")
        os.rename(HULL + ".part", HULL)
    with open(HULL, "rb") as file:
        if hashlib.file_digest(file, "sha1").hexdigest() != SHA1:
            sys.exit(f"{HULL} is not the file expected. Delete it and try again.")
    return HULL


if __name__ == "__main__":
    words = sys.argv[1:]
    if not 1 <= len(words) <= 2 or words[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit(
            "This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org"
        )
    if words[0] == "download":
        words[0] = download()
    for word in words:
        if not os.path.isfile(word):
            sys.exit(
                f"There is no file {word!r} here. Run the program without words for help."
            )
    main(*words)
