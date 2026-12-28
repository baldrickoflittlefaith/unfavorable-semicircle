"""Shows from the numbers of the tweets that one script posted them in a queue. Written to be read.

    python3 posting_waits.py nil.html
    python3 posting_waits.py nil.html depth.json

WHAT IT SHOWS. 1. The clips of the series NIL and DEPTH were posted in the order of their numbers,
one at a time. 2. After each post the script waited for a fixed time, which changed only a few
times. 3. If a number is missing, its turn passed and it was not tried again.

HOW. Twitter gives every tweet and every uploaded video a number that contains the time in
milliseconds: the number divided by 4,194,304 (2 to the power of 22) counts from November 4, 2010,
01:42:54.657 UTC. The number of the video tells when its upload began, that of the tweet when it was
posted. The wait is the time from one post to the beginning of the next upload.

THE FILES. nil.html is a list of the first 6,300 clips of NIL by tomasfra, saved by the Wayback
Machine from tomasf.se. It lies in analysis/tweets/ on this wiki. depth.json holds 13,805 tweets of
DEPTH as Twitter gave them out. Its size is 52 MB, and it is not offered on this wiki. The Wayback Machine
has it as https://web.archive.org/web/20250821112801id_/https://tomasf.se/projects/semi/depth_tweets.json

GIVEN. A new stretch begins where the middle of five waits differs by more than two seconds from
that of the waits before. Pauses of more than 250 seconds are counted as stops.

CONTROLS. If the posts followed a clock instead, the distance from post to post would be the steady
one, and the wait would vary with the duration of the upload. Both are measured. For the missing
numbers, clips that do exist are left out in the same way: their turn takes two waits and the time
of an upload.

EXPECTED. The numbers never fall and no number comes twice. Within a stretch the waits lie within
0.7 seconds of each other in nine of ten cases, with a middle of 0.6 to 0.8 seconds above a whole
number. Across one missing number the time is two waits and a second or so more.

Needs Python 3 and numpy.
"""
import json
import os
import re
import sys

import numpy as np

FIRST_MOMENT = 1288834974657                              # milliseconds after 1 January 1970
STOP = 250                                                # seconds


def seconds(number):
    return ((int(number) >> 22) + FIRST_MOMENT) / 1000


def read_nil(name):
    with open(name, encoding="utf-8") as file:
        page = file.read()
    # video number, number of the clip, tweet number
    rows = re.findall(r"ext_tw_video/(\d+)/[^<]*<div.*?</td><td>(\d+)</td>.*?status/(\d+)'", page)
    return [(seconds(tweet), int(clip), seconds(video)) for video, clip, tweet in rows]


def read_depth(name):
    with open(name, encoding="utf-8") as file:
        tweets = json.load(file)
    return [(seconds(tweet["id"]), int(re.search(r"(\d+)\s+http", tweet["text"])[1]),
             seconds(tweet["extended_entities"]["media"][0]["id"])) for tweet in tweets]


def find_stretches(waits):
    """Where the wait changes to another value and stays there."""
    begins = [0]
    for place in range(1, len(waits) - 5):
        middle = np.median(waits[place:place + 5])
        before = np.median(waits[max(begins[-1], place - 30):place])
        if (place - begins[-1] >= 5 and abs(middle - before) > 2
                and abs(waits[place] - middle) < 1.5):
            begins.append(place)
    return list(zip(begins, begins[1:] + [len(waits)]))


def spread(values):
    low, high = np.percentile(values, [5, 95])
    return high - low


def report(name, tweets):
    posted, clip, begun = (np.array(column) for column in zip(*sorted(tweets)))
    step = np.diff(clip)
    wait = begun[1:] - posted[:-1]
    print(f"{name}: {len(clip):,} clips, numbers {clip[0]} to {clip[-1]}")
    print(f"1. times that a number is lower than the one before or the same: {(step <= 0).sum()}")
    print(f"   uploads that began before the last post was finished: {(wait <= 0).sum()}")
    print(f"   an upload and its post took {np.median(posted - begun):.1f} s in the middle")

    usual = np.flatnonzero((step == 1) & (wait < STOP))
    distance = np.diff(posted)
    print("2. first number    waits   middle s   nine in ten within   CONTROL, from post to post")
    for begin, end in find_stretches(wait[usual]):
        part = usual[begin:end]
        print(f"   {clip[part[0]]:12,}   {len(part):6,}   {np.median(wait[part]):8.2f}   "
              f"{spread(wait[part]):16.2f} s   {spread(distance[part]):16.2f} s")

    # The turn of a missing number, against the waits of the ten clips on either side
    def extra(place, whole):
        near = [k for k in range(max(0, place - 10), min(len(step), place + 11))
                if step[k] == 1 and wait[k] < STOP]
        return whole - 2 * np.median(wait[near]) if near else np.nan

    single = [k for k in np.flatnonzero((step == 2) & (wait < STOP))]
    gaps = np.array([extra(k, wait[k]) for k in single])
    inside = [k for k in range(len(step) - 1) if step[k] == step[k + 1] == 1
              and wait[k] < 120 and wait[k + 1] < 120 and abs(wait[k] - wait[k + 1]) < 2]
    left_out = np.array([extra(k, begun[k + 2] - posted[k]) for k in inside])
    print(f"3. one number missing, {len(single)} times: the time is two waits and "
          f"{np.nanmedian(gaps):.1f} s in the middle")
    print(f"   CONTROL, a posted clip left out: two waits and {np.nanmedian(left_out):.1f} s\n")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    for file_name in sys.argv[1:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    report("NIL", read_nil(sys.argv[1]))
    if len(sys.argv) == 3:
        report("DEPTH", read_depth(sys.argv[2]))
