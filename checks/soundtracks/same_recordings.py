"""Counts how many different sounds a series of videos has. Written to be read.

    python3 same_recordings.py "♐BROTHER 0-CZhfDh5QtAM.webm" ...     all videos of one series

It counts twice. 1. SOUND FILES. The compressed sound of each video is copied out unchanged, and a
number is calculated from all of it (MD5). Two videos with the same number hold the same sound
file, bit for bit. 2. RECORDINGS. From each different sound file three pieces of eight seconds
are taken, at a quarter, half and three quarters of what is not silent, and laid on every place of
each other sound file. The measure is the likeness (correlation): 1 is the same wave, 0 unrelated.
Two files hold one recording if all three pieces are found at more than 0.9 and at the
same distance in time.

GIVEN. Nothing but the videos.

CONTROL. The same pieces played backward, which have the same pitches and loudness.

EXPECTED. BROTHER, 32 videos: 18 sound files, 10 recordings. MOTH, 54 videos with sound: 4 sound
files, 1 recording. A video without sound is named and left out. MOTH's videos last nine hours
each, so they need about ten minutes.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files

RATE = 4000                                        # heights a second
PIECE = 8 * RATE
BLOCK = 2 ** 18                                    # heights held at a time
ENOUGH = 0.9
SILENCE = 1e-10                                    # power of a height


def sound_file(video):
    """The MD5 of the compressed sound, or None if the video has no sound."""
    result = subprocess.run(["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:a:0",
                             "-c", "copy", "-f", "md5", "-"], stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL)
    return result.stdout.decode().strip() or None


def short(video):
    """The name without the sign in front and the code of YouTube behind it."""
    return video[1:].rsplit(".", 1)[0][:10].split("-")[0]


def in_blocks(video):
    """The sound, 65 seconds at a time, so that a video of nine hours does not fill the memory.
    Each block repeats the last eight seconds of the one before. With each comes its place."""
    command = ["ffmpeg", "-nostdin", "-v", "fatal", "-i", video, "-map", "0:a:0", "-ac", "1",
               "-ar", str(RATE), "-f", "f32le", "-"]
    place, block = 0, np.zeros(0, np.float32)
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while data := process.stdout.read(4 * (BLOCK - len(block))):
            block = np.concatenate([block, np.frombuffer(data, "<f4")])
            yield place, block
            place, block = place + max(0, len(block) - PIECE + 1), block[-(PIECE - 1):]


def sounding(video):
    """The beginnings of all pieces of eight seconds that are not silent."""
    found = []
    for place, block in in_blocks(video):
        for start in range(0, len(block) - PIECE + 1, PIECE):
            if block[start:start + PIECE].std() > 0.01:
                found.append(place + start)
    return found


def take(video, starts):
    """The pieces that begin at these places."""
    pieces = {}
    for place, block in in_blocks(video):
        for start in starts:
            if start not in pieces and place <= start and start + PIECE <= place + len(block):
                pieces[start] = block[start - place:][:PIECE].astype(float)
    return [pieces[start] for start in starts]


def three_pieces(video):
    """Three pieces at a quarter, half and three quarters of what is not silent, and where they
    begin. Some sounds are silent for hours."""
    places = sounding(video)
    if len(places) < 4:
        sys.exit(f"The sound of {video!r} is silent or too short.")
    starts = [places[len(places) * part // 4] for part in (1, 2, 3)]
    return starts, take(video, starts)


def best_places(pieces, video):
    """For each piece the highest likeness with any place of the sound, and that place."""
    size = 2 * BLOCK
    pieces = [piece - piece.mean() for piece in pieces]
    spectra = [np.conj(np.fft.rfft(piece, size)) for piece in pieces]
    powers = [max(piece @ piece, 1e-12) for piece in pieces]
    best = [(-1.0, 0)] * len(pieces)
    for place, block in in_blocks(video):
        if len(block) < PIECE:
            continue
        wave = block.astype(float)
        sums, squares = np.r_[0, np.cumsum(wave)], np.r_[0, np.cumsum(wave ** 2)]
        power = squares[PIECE:] - squares[:-PIECE] - (sums[PIECE:] - sums[:-PIECE]) ** 2 / PIECE
        quiet = power < PIECE * SILENCE            # silence resembles nothing
        spectrum = np.fft.rfft(wave, size)
        for k, (own, strength) in enumerate(zip(spectra, powers)):
            products = np.fft.irfft(spectrum * own, size)[:len(power)]
            scores = np.where(quiet, 0, products / np.sqrt(np.maximum(power, 1e-12) * strength))
            highest = int(scores.argmax())
            best[k] = max(best[k], (float(scores[highest]), place + highest))
    return best


def main(videos):
    files = {}
    for video in videos:
        number = sound_file(video)
        if number:
            files.setdefault(number, []).append(video)
        else:
            print(f"   {short(video)} has no sound")
    groups = list(files.values())
    print(f"{sum(map(len, groups))} videos with sound, {len(groups)} different sound files")
    recording = list(range(len(groups)))           # the first file with the same recording
    later, highest_other, lowest_same, control = [0.0] * len(groups), 0.0, 1.0, 0.0
    for j in range(len(groups)):
        starts, pieces = three_pieces(groups[j][0])
        for i in range(j):
            if recording[i] != i:
                continue
            # The three pieces, and after them the same three backwards
            found = best_places(pieces + [piece[::-1] for piece in pieces], groups[i][0])
            control = max(control, *(score for score, _ in found[3:]))
            found = found[:3]
            distance = [start - place for start, (_, place) in zip(starts, found)]
            lowest = min(score for score, _ in found)
            if lowest > ENOUGH and max(distance) - min(distance) <= 2:
                recording[j], later[j] = i, float(np.median(distance)) / RATE
                lowest_same = min(lowest_same, lowest)
                break
            highest_other = max(highest_other, lowest)
    kinds = sorted(set(recording))
    print(f"{len(kinds)} different recordings:")
    for kind in kinds:
        print("   " + "; ".join(
            ", ".join(short(video) for video in groups[j])
            + (f" ({later[j]:+.3f} s)" if j != kind else "")
            for j in range(len(groups)) if recording[j] == kind))
    print("   In parentheses: how much later the recording begins than in the first file of the line")
    print(f"lowest likeness within a recording {lowest_same:.4f}; between two recordings, "
          f"{highest_other:.3f} at most for the weakest of three pieces")
    print(f"CONTROL, pieces played backward: {control:.3f} at most for any piece")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, least=2)
    main(sys.argv[1:])
