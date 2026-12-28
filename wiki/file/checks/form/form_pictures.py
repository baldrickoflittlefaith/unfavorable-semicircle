"""Shows that the sound of FORM 2 is a computer file with one single picture and with animations at
several sizes. Written to be read.

    python3 form_pictures.py "♐FORM 2.mp4"

THE STRETCHING. The sound was made longer by a program that cuts it into pieces. Every 5,160
heights of the posted sound a new piece begins, and it begins about 1,219.8 heights further on in
the original. So every part of the original is heard about four times, and the original is 4.23
times shorter. Inside a piece the sound is unchanged.

STEP 1, without undoing anything. A picture without compression is stored row by row, and each row
is much like the one before. So the sound is like itself one row later. The program compares
heights with those up to 4,000 later, but only inside single pieces, where the distance is the
original one. It does this from 2:48 to 5:05 in steps of 20 seconds. Expected: from 3:07 to 4:48
the best distance of all from 1,000 to 4,000 is 2,048, which is 512 points of 4 bytes. CONTROL: the
best distance more than 8 away from it.

STEP 2, the number of rows. For every group of four pieces the program takes the likeness at 2,048
less the mean likeness at eight distances near it, 32 to 128 more or less, because other parts of
the file are alike at every multiple of 32. The two ends of the stretch are those that best divide
high from low values. Expected: 512 rows, give or take 4, which is one group of pieces at either
end.

STEP 3, the pieces are laid back over one another where they agree best, within 1,103 heights of
the expected place. This gives the original sound. It is done from 10:20 of the original to its end
at 14:57.

STEP 4, the animations. The pictures of an animation are alike, and games store each at several
sizes. A picture of half the width and height takes a quarter of the bytes. The program takes the
mean of every 64 heights and measures how much the original sound is like itself one picture later,
for pictures of 8,192, 32,768 and 131,072 bytes. CONTROL: the likeness at distances of three
quarters and of five quarters of a picture. A stretch is listed when the first exceeds the second
by 0.3 on average. Five values are averaged at a time, so a length is right to about one picture at
the two larger sizes and to about six at the smallest. Expected: 53, 48 and 48 pictures one after
the other, each picture four times as large as in the stretch before; then 57 and 52 and the
beginning of a third size, at which the video ends. The larger sizes give the numbers: 47 or 48,
twice, and 51 or 52.

NOT SHOWN. The two earlier animations, of 34 and 46 pictures: from 2:45 to 7:35 of the original
only 81 of 100 pieces are laid back well, and the lists of this program are broken there. Nor what
the pictures show, nor that the original is a texture file of a game. The colors are lost.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. Memory: about 2 GB.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
JOIN, ADVANCE = 5160, 1219.8                       # heights
BEGIN = 4688                                       # the first join in this video
START = 620                                        # seconds of the original, for steps 3 and 4
FADE, SEARCH = 352, 1103                           # the blend at a join, and the range of places


def without_deep_and_high(heights):
    """Only the pitches from 150 to 9,000 hertz, in which places can be told best."""
    times = np.arange(-400, 401)
    band = (18000 * np.sinc(18000 * times / RATE) - 300 * np.sinc(300 * times / RATE)) / RATE
    band *= np.hanning(len(times))
    size, long = 2 ** 18, 2 ** 18 - len(times) + 1
    band = np.fft.rfft(band, size)
    clear = np.zeros(len(heights) + size, "f4")
    for place in range(0, len(heights), long):     # part by part, to spare memory
        clear[place:place + size] += np.fft.irfft(np.fft.rfft(heights[place:place + long], size)
                                                  * band, size)
    return clear[400:400 + len(heights)]


def pieces_from(heights, first, count):
    """The pieces with these numbers, each without the blend at its beginning."""
    begin = BEGIN + FADE + JOIN * np.arange(first, first + count)
    return heights[begin[:, None] + np.arange(JOIN - FADE)]


# ------------------------------------------------------------------ Steps 1 and 2: rows

def like_later(pieces, distances):
    """The likeness of heights with those so much later in the same piece, for each distance."""
    size = 2 ** 14
    pieces = pieces - pieces.mean(axis=1, keepdims=True)
    products = np.fft.irfft((np.abs(np.fft.rfft(pieces, size)) ** 2).sum(axis=0), size)
    energy = np.r_[0, np.cumsum((pieces ** 2).sum(axis=0))]
    length = pieces.shape[1]
    first, second = energy[length - distances], energy[-1] - energy[distances]
    return products[distances] / np.sqrt(first * second + 1e-12)


def rows(heights):
    distances = np.arange(1000, 4001)
    print("1. The most alike distance inside the pieces, for 20 seconds of the video from:")
    for second in range(168, 306, 20):
        fits = like_later(pieces_from(heights, second * RATE // JOIN, 20 * RATE // JOIN), distances)
        best = int(fits.argmax())
        far = np.abs(distances - distances[best]) > 8
        print(f"   {second // 60}:{second % 60:02}  {distances[best]:5,} heights, likeness "
              f"{fits[best]:.2f}; CONTROL, best other {fits[far].max():.2f}")
    first, last = 150 * RATE // JOIN, 320 * RATE // JOIN
    row = 2048 + 32 * np.arange(-4, 5)
    alike = []
    for k in range(first, last, 4):
        fits = like_later(pieces_from(heights, k, 4), row)
        alike.append(fits[4] - np.delete(fits, 4).mean())
    alike = np.array(alike)
    begin, end = best_stretch(alike)
    long = 4 * (end - begin) * ADVANCE
    print(f"2. More alike at 2,048 than near it from {(first + 4 * begin) * JOIN / RATE:.1f} to "
          f"{(first + 4 * end) * JOIN / RATE:.1f} s of the video, "
          f"{alike[begin:end].mean():.2f} on average and {np.r_[alike[:begin], alike[end:]].mean():.2f} "
          f"outside: {long / 2048:.0f} rows")


def best_stretch(values):
    """The two ends that best divide the row of values into a high stretch and low sides."""
    sums, many = np.r_[0, np.cumsum(values - values.mean())], len(values)
    best = (0, 0, many)
    for begin in range(many):
        ends = np.arange(begin + 3, many + 1)
        long = ends - begin
        high = (sums[ends] - sums[begin]) / np.sqrt(long * (1 - long / (many + 1)))
        if len(ends) and high.max() > best[0]:
            best = (high.max(), begin, int(ends[high.argmax()]))
    return best[1:]


# ------------------------------------------------------------------ Steps 3 and 4: pictures

def lay_back(heights, first, count):
    """The original sound from piece `first` on: each piece goes where it agrees best with what is
    already laid."""
    clear = without_deep_and_high(heights)
    long = JOIN - FADE
    length = int(count * ADVANCE) + SEARCH + 2 * long
    guide, whole, times = np.zeros(length), np.zeros(length), np.zeros(length)
    size = 2 ** 13
    good = []
    for k in range(count):
        begin = BEGIN + FADE + JOIN * (first + k)
        piece, seen = heights[begin:begin + long], clear[begin:begin + long]
        around = int(round(k * ADVANCE))
        place = around + SEARCH // 2
        if k:
            there = times[around:around + SEARCH + long]
            laid = guide[around:around + SEARCH + long] / np.maximum(there, 1)
            known = (there > 0).astype(float)
            turned = np.conj(np.fft.rfft(seen, size))
            square = np.conj(np.fft.rfft(seen ** 2, size))
            products = np.fft.irfft(np.fft.rfft(laid, size) * turned, size)[:SEARCH]
            own = np.fft.irfft(np.fft.rfft(known, size) * square, size)[:SEARCH]
            energy = np.r_[0, np.cumsum(laid ** 2)]
            theirs = energy[long:long + SEARCH] - energy[:SEARCH]
            fits = products / np.sqrt(np.maximum(own * theirs, 1e-9))
            place = around + int(fits.argmax())
            good.append(fits.max())
        guide[place:place + long] += seen
        whole[place:place + long] += piece
        times[place:place + long] += 1
    good = np.array(good)
    print(f"3. {count:,} pieces laid back: {np.mean(good > 0.8):.0%} agree with 0.8 or more, "
          f"{np.median(good):.2f} in the middle case")
    return whole / np.maximum(times, 1)


def like_at(means, distance):
    """For every 128 means (8,192 heights): the likeness with those so much later."""
    count = (len(means) - distance) // 128
    first = means[:count * 128].reshape(count, 128)
    second = means[distance:distance + count * 128].reshape(count, 128)
    first = first - first.mean(axis=1, keepdims=True)
    second = second - second.mean(axis=1, keepdims=True)
    size = np.sqrt((first ** 2).sum(axis=1) * (second ** 2).sum(axis=1))
    return (first * second).sum(axis=1) / (size + 1e-9)


def animations(original, start):
    means = original[:len(original) // 64 * 64].reshape(-1, 64).mean(axis=1)
    for picture in (8192, 32768, 131072):
        distance = picture // 64
        alike = like_at(means, distance)
        less, more = like_at(means, distance * 3 // 4), like_at(means, distance * 5 // 4)
        count = min(len(alike), len(less), len(more))
        other = np.maximum(less[:count], more[:count])
        lead = np.convolve(alike[:count] - other, np.ones(5) / 5, "same") > 0.15
        place = 0
        while place < count:
            end = place
            while end < count and lead[end:end + max(6, picture // 8192)].any():
                end += 1
            pictures = (end - place) * 8192 / picture + 1
            if pictures >= 4 and alike[place:end].mean() - other[place:end].mean() > 0.3:
                begin = start + place * 8192 / RATE
                print(f"   pictures of {picture:7,} bytes: {pictures:4.0f}, from "
                      f"{int(begin) // 60}:{begin % 60:04.1f} of the original; likeness "
                      f"{alike[place:end].mean():.2f}; CONTROL {other[place:end].mean():.2f}")
            place = max(end, place + 1)


def main(video):
    rows(sound(video, RATE, 0, 0, 340))
    first = int(START * RATE / ADVANCE)
    heights = sound(video, RATE, 0, first * JOIN / RATE, 280 * JOIN / ADVANCE).astype("f4")
    count = (len(heights) - BEGIN) // JOIN - 1
    original = lay_back(heights, 0, count)
    print("4. Animations from 10:20 of the original:")
    animations(original[:int(count * ADVANCE)], START)


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
