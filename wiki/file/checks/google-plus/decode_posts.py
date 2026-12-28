"""Decodes the four posts on the project's Google+ page. Written to be read.

    python3 decode_posts.py

The posts stand in the program, as the page of the wiki and its sources give them.

WHAT IT SHOWS. 1. In the post of March 14, 2016, every sign was replaced by the one three places
further on in the computer's table of signs. 2. A number in that post holds the time at which its
writer had opened a page of YouTube. 3. The two numbers in the post of September 2016 are the signs
of two channels, each followed by a date. 4. The last post is a list of accounts.

GIVEN. Post 1: the one line whose signs are known. The Reddit user who quoted it had already moved
its letters back, so they are moved forward again first. Time: that the first four bytes of the
number are a count of seconds since the beginning of 1970, with the lowest byte first; the page
tells how this was tried on saved pages of YouTube.

CONTROLS. Post 1: all other shifts from 1 to 9, with the number of words of page code that appear.
Time: the four bytes in the opposite order, and the share of all possible numbers that would give a
time between the posting of RELOCK (February 26, 2016) and the post. Dates: all other ways of
reading the digits are printed.

EXPECTED. A shift of 3 gives 6 of 6 words, and any other none. The time is March 13, 2016, 21:07:06
UTC; one number in about 2,900 would fall between the two dates. The dates are September 3 and 23,
2016; no other reading is a day on which both channels did something, as the page explains.

WHAT IT DOES NOT SHOW. Who wrote the posts, or that they are quoted correctly.

Needs Python 3 only.
"""
import base64
import datetime

QUOTED = "?link#itemprop@%url%#hrÝf@%http=22www1|Çutube1com2channel2UCLEBJ|qL4KKsKK}yaBqfPaQ%X"
WORDS = ("link", "itemprop", "url", "http", "channel", "com")
VISIT = "etblVoPnOo6B-QWe-J64CA"                 # YouTube's number for one visit to a page
RELOCK = datetime.datetime(2016, 2, 26, tzinfo=datetime.timezone.utc)
POST = datetime.datetime(2016, 3, 14, 1, 12, tzinfo=datetime.timezone.utc)
THIRD = "8853201639#98082016239"
LAST = """OR_UClZgZSNNQkhncRVj6lmNpWw TW_@unfavorablesemiUNTL91517 NE_UCLEBJyqL1KKsKKz_aBqfPaQ
          ST_UCEUj7apDhQq5hh87U8iP4-w OT_UCA2j2wFhXsQej79c9V4v_Lg GO_100522957117354193465
          LA_@unfavorablesem"""
ACCOUNTS = {"OR": "first YouTube channel", "TW": "first Twitter account",
            "NE": "second YouTube channel", "ST": "Stabilitory Newing, YouTube",
            "OT": "OT channel, YouTube", "GO": "this Google+ page", "LA": "new Twitter account"}


def letters_forward(text, places):
    """Moves the letters alone, within the alphabet, and leaves other signs as they are."""
    moved = ""
    for sign in text:
        first = "A" if "A" <= sign <= "Z" else "a" if "a" <= sign <= "z" else None
        moved += chr((ord(sign) - ord(first) + places) % 26 + ord(first)) if first else sign
    return moved


def back(text, places):
    """Moves every sign back in the computer's table. ? stands for one that leaves the keyboard:
    it had been put in place of another before the text was enciphered."""
    signs = (chr(ord(sign) - places) for sign in text)
    return "".join(sign if " " <= sign <= "~" else "?" for sign in signs)


def dates(digits):
    """Every way to read the digits after the year 2016."""
    found = []
    for cut in range(1, len(digits)):
        one, two = int(digits[:cut]), int(digits[cut:])
        for name, day, month in (("day, month", one, two), ("month, day", two, one)):
            try:
                found.append(f"{name}: {datetime.date(2016, month, day)}")
            except ValueError:
                pass                                              # there is no such date
    day = datetime.date(2016, 1, 1) + datetime.timedelta(int(digits) - 1)
    return "; ".join(found + [f"day of the year: {day}"])


def main():
    print("1. March 14, 2016")
    post = letters_forward(QUOTED, 3)
    print(f"   posted : {post}\n   decoded: {back(post, 3)}")
    counts = {places: sum(word in back(post, places) for word in WORDS) for places in range(1, 10)}
    print(f"   words of page code, of {len(WORDS)}, with a shift of 3: {counts.pop(3)}. CONTROL, highest "
          f"of the shifts 1 to 9 without 3: {max(counts.values())}")

    four = base64.urlsafe_b64decode(VISIT + "==")[:4]
    for name, order in (("time in the number", "little"), ("CONTROL, bytes in the other order", "big")):
        seconds = int.from_bytes(four, order)
        print(f"2. {name}: {datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc)}")
    print(f"   chance that a random number falls between RELOCK and the post: one in "
          f"{2 ** 32 / (POST - RELOCK).total_seconds():,.0f}")

    print("3. September 22, 2016")
    for part in THIRD.split("#"):
        print(f"   {part}: sign {part[:4]} is {chr(int(part[:4]))}, year {part[4:8]}, "
              f"{part[8:]} is {dates(part[8:])}")

    print("4. March 2019")
    for line in LAST.split():
        code, account = line.split("_", 1)
        print(f"   {ACCOUNTS[code]}: {account.replace('UNTL91517', ' until 9/15/17')}")


if __name__ == "__main__":
    main()
