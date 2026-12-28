"""Shows that the signs scattered around the poem are in the same cipher as a Google+ post and a tweet
of March 2016, and come from the same list. Written to be read.

    python3 scattered_signs.py table.tsv

BACKGROUND. The sound of FEND 12 and two other videos holds a page of text: the poem, which
read_poem.py reads, and among it 1,147 scattered characters. 675 of these take two or three bytes.
Computers write signs beyond the English keyboard in this way (UTF-8). table.tsv lists the bytes as
they were measured in the three videos, with fractions, because they are heights of a wave
(analysis/poem-scatter/read_page.py). The page is stored three below the true bytes.

The Google+ post of March 14, 2016, and the tweet of March 19, 2016, were enciphered: every sign
was replaced by the one three places further on in the computer's table of signs. The unusual signs
in both stand below, as Reddit and the Internet Archive kept them.

THE LIST. Windows-1252 is a table of 256 signs that Windows used for western languages. It has 123
signs beyond the keyboard. Some of them, such as the euro sign, stand at quite different places of the
large table that computers use now.

TEST 1, for the post and the tweet. How many of their unusual signs are in the list, once moved back
three places?
TEST 2, for the poem's page. The list is moved up by 0 to 8 places. For each measured sign the
program looks whether its bytes, less three, agree with a sign of the moved list to within 0.75.
Only the right move should fit all signs.
TEST 3. How many of the signs in the post and in the tweet does the page have as well?

GIVEN. That the page is stored three below the true bytes. The shift of the cipher is not given in
test 2.

CONTROLS. In test 2 the other moves, and 200 lists of the same length drawn at random from the
neighborhood of the signs. In test 3 the number to be expected if the signs were drawn from the
list without any connection.

EXPECTED. 1: 43 of 45 and 15 of 15. Of the two others one becomes }, a sign of the keyboard, and one
the invisible mark with which some text files begin (U+FEFF). 2: a move of three places fits 99% of the signs,
any other 92% at most, random lists 68%. 3: all signs of the post that can be compared, and all 15 of the tweet.

Needs Python 3 and numpy.
"""
import csv
import math
import os
import sys

import numpy as np

# https://web.archive.org/web/20230606130817/https://www.reddit.com/r/UnfavorableSemicircle/
#     comments/4ae3kh/strange_garbled_text_on_ufsc_g/
POST = ("\x80\xa7\xa8\xa9\xac\xaf\xb4\xb5\xb9\xc1\xc3\xc7\xc8\xca\xcb\xcd\xcf\xd2\xd3\xd7\xd9\xda"
        "\xdd\xe0\xe2\xe3\xe4\xea\xec\xed\xee\xf3\xf5\xf8\xfd\xfe\xff\u0100\u0155\u0164\u2016"
        "\u201b\u20af\u2125\uff02")
# https://web.archive.org/web/20160622013702/https://twitter.com/unfavorablesemi/status/
#     711024340754669568
TWEET = "\xa9\xb4\xb9\xc8\xcb\xcd\xe4\xed\xf5\xf8\xfe\u2016\u2029\u20af\u2125"
SHIFT, STORED = 3, 3
UNUSED = (0x81, 0x8D, 0x8F, 0x90, 0x9D)                 # places of the list that hold no sign
LIST = [bytes([place]).decode("cp1252") for place in range(128, 256) if place not in UNUSED]
KEYBOARD = list("{|}~\x7f")                             # they pass 127 when they are moved


def moved(sign, places):
    return chr(ord(sign) + places)


def nearest(signs, measured):
    """For each measured sign the nearest of the signs, and how far its worst byte is away."""
    by_length = {}
    for sign in signs:
        by_length.setdefault(len(sign.encode()), []).append(sign)
    result = []
    for values in measured:
        same = by_length.get(len(values), [])
        if not same:
            result.append(("", 99))
            continue
        true = np.array([list(sign.encode()) for sign in same], float)
        away = np.abs(true - STORED - values).max(axis=1)
        result.append((same[int(away.argmin())], away.min()))
    return result


def fits(signs, measured):
    return np.mean([away < 0.75 for _, away in nearest(signs, measured)])


def main(table):
    print("1. signs that are in the list, once moved back three places")
    for name, signs in (("post", POST), ("tweet", TWEET)):
        known = [moved(sign, -SHIFT) for sign in signs if moved(sign, -SHIFT) in LIST]
        print(f"   {name}: {len(known)} of {len(signs)}: {''.join(known)}")

    with open(table, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))
    measured = [np.array(row["measured"].split(), float) for row in rows if row["bytes"] in "23"]
    print(f"2. {len(measured)} signs of two or three bytes on the page. Share that fits the list, "
          "moved up by")
    for places in range(9):
        print(f"   {places} places: {fits([moved(s, places) for s in LIST + KEYBOARD], measured):.1%}")
    random = np.random.default_rng(1)
    near = [moved(sign, places) for sign in LIST for places in range(-40, 41)
            if ord(sign) + places > 127]
    chance = max(fits(random.choice(near, len(LIST), replace=False), measured)
                 for _ in range(200))
    print(f"   CONTROL, the best of 200 random lists: {chance:.1%}")

    page = {moved(sign, -SHIFT)
            for sign, away in nearest([moved(s, SHIFT) for s in LIST + KEYBOARD], measured)
            if away < 0.75} & set(LIST)
    print(f"3. the page has {len(page)} different signs of the {len(LIST)} in the list")
    for name, signs in (("post", POST), ("tweet", TWEET)):
        own = {moved(sign, -SHIFT) for sign in signs} & set(LIST)
        both = len(own & page)
        # The chance to meet so many when as many signs are drawn from the list blindly
        chance = sum(math.comb(len(page), k) * math.comb(len(LIST) - len(page), len(own) - k)
                     for k in range(both, len(own) + 1)) / math.comb(len(LIST), len(own))
        print(f"   {name}: {both} of its {len(own)} signs are on the page as well; missing: "
              f"{''.join(sorted(own - page)) or 'none'}. CONTROL, by luck "
              f"{len(own) * len(page) / len(LIST):.0f} of {len(own)}; chance {chance:.0e}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
