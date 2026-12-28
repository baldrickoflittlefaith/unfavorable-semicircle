"""Were the missing clips of MUL and NIL online on April 11, 2016? Twitter's own count decides.

    python3 count_tweets.py 20160328060001_unfavorablesemi.html \\
                            20160411083711_unfavorablesemi.html mul-values.csv nil.txt

WHAT IT SHOWS. Two saved profile pages, of March 28 and April 11, 2016, each name the number of
tweets that the account had. A clip that was online is counted, even if nobody saved it. The program
compares the RISE between the pages with the number of clips KNOWN from the time between.

HOW. 1. It reads from each page the count and the newest tweet, whose number contains its time.
2. It counts the known clips: the saved clips of MUL after the newest on the first page, the
932 clips of April 10, and the characters of NIL up to the newest on the second page.
3. The rise less the known clips is the most that can have been online unseen.

COMPARISON. Had all missing clips been online, that number would equal the count of the missing.

NEEDED. Python 3 and the four files, which the wiki's page "Twitter" links. The count of 932 is
taken from the community's list. Nothing is downloaded here.

EXPECTED. A rise of 5,149 against 5,146 known clips: at most 3 of the 107 missing were online.
"""
import csv
import datetime
import os
import re
import sys

CLIPS_OF_10_APRIL = 932
SIZE_OF_MUL = 4096                              # its numbers are 0 to 4095


def time_of_tweet(number):
    """The upper bits of a tweet's number are thousandths of a second since November 4, 2010."""
    milliseconds = (number >> 22) + 1288834974657
    return datetime.datetime.fromtimestamp(milliseconds / 1000, datetime.timezone.utc)


def read_page(name):
    """(count of tweets, series and number of the newest tweet)"""
    with open(name, encoding="utf-8", errors="replace") as file:
        page = file.read()
    count = int(re.search(r"statuses_count&quot;:(\d+)", page)[1])
    series, number = re.search(r"(MUL|NIL) (\d+)", page).groups()
    time = time_of_tweet(int(re.search(r'data-tweet-id="(\d+)"', page)[1]))
    print(f"{count:,} tweets; the newest is {series} {number}, {time:%d %B, %H:%M:%S} UTC")
    return count, int(number)


def main(first_page, second_page, mul_list, nil_list):
    first_count, last_mul = read_page(first_page)
    second_count, last_nil = read_page(second_page)
    with open(mul_list, encoding="utf-8", newline="") as file:
        mul = sum(int(row["number"]) > last_mul for row in csv.DictReader(file))
    with open(nil_list, encoding="utf-8") as file:
        characters = "".join(file.read().split())[:last_nil + 1]
    nil = sum(character != "-" for character in characters)     # "-" stands for a missing clip
    known = mul + CLIPS_OF_10_APRIL + nil
    missing = (SIZE_OF_MUL - 1 - last_mul - mul) + (last_nil + 1 - nil)
    rise = second_count - first_count
    print(f"known clips: {mul:,} of MUL + {CLIPS_OF_10_APRIL} of April 10 + {nil:,} of NIL = "
          f"{known:,}")
    print(f"missing numbers of MUL and NIL: {missing}")
    print(f"the count rose by {rise:,}, which is {rise - known} more than the known clips")
    print(f"COMPARISON: had all missing clips been online, it would be {missing} more")
    print(f"At most {rise - known} of the {missing} were online when the page was saved.")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(print(__doc__))
    for path in sys.argv[1:]:
        if not os.path.isfile(path):
            sys.exit(f"There is no file {path!r}. Without arguments the program prints help.")
    main(*sys.argv[1:])
