"""Shows that two video files hold the same picture and sound, bit for bit. Written to be read.

    python3 same_streams.py 260265-I_RvD32ZVKk.webm "BRINE 0-cSHu0M0jJRI.webm"

WHAT IT SHOWS. Ten videos of July 2016 have numbers for titles. Each is a BRINE video posted again.

HOW. A video file is a wrapping with two compressed streams in it, one of pictures and one of
sound. The wrapping may name the date or program. ffmpeg takes each stream out as it is, without
decoding it, and calculates its MD5, a number that differs if a single bit differs.

CONTROL. The streams of a third video, if it is given, must differ:
    python3 same_streams.py ONE.webm OTHER.webm THIRD.webm

EXPECTED. "same" for both streams. YouTube compresses each upload by itself, but always in the same
way, so that equal results mean that the same file was uploaded twice.

THE TEN PAIRS. 260265 and BRINE 0, 673624 and 1, 160096 and 2, 629096 and 3, 544105 and 4, 537539
and 6, 953125 and 7, 254167 and 8, 347862 and 9, 113450 and 10. The WebM copies of the archive of
2019 are to be used. Needs Python 3 and ffmpeg.
"""
import os
import shutil
import subprocess
import sys


def fingerprint(video, stream):
    """The MD5 of one stream: "v" the pictures, "a" the sound."""
    result = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map",
                             f"0:{stream}:0", "-c", "copy", "-f", "md5", "-"],
                            stdout=subprocess.PIPE, text=True)
    if result.returncode:
        sys.exit(f"ffmpeg could not read {video!r}.")
    return result.stdout.strip().removeprefix("MD5=")


def main(videos):
    first = [fingerprint(videos[0], stream) for stream in "va"]
    print(f"{os.path.basename(videos[0])}\n   pictures {first[0]}\n   sound    {first[1]}")
    for video in videos[1:]:
        print(os.path.basename(video))
        for name, stream, expected in zip(("pictures", "sound   "), "va", first):
            found = fingerprint(video, stream)
            print(f"   {name} {found}  {'same' if found == expected else 'DIFFERENT'}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or not all(os.path.isfile(name) for name in sys.argv[1:]):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    main(sys.argv[1:])
