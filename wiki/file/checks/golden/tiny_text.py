"""Reads the line of tiny marks in GOLDEN as "THERE IS ALWAYS MORE", drawn in the typeface Verdana.
Written to be read.

    python3 tiny_text.py "GOLDEN-c2kTtzjAtf8.webm" VERDANA.TTF

THE TYPEFACE. Verdana belongs to Microsoft and is not offered here. It is on every computer with
Windows (C:/Windows/Fonts/verdana.ttf) or macOS (/System/Library/Fonts/Supplemental/Verdana.ttf),
and in Microsoft's "core fonts for the web".

WHAT IS IN THE PICTURE. Gray marks stand in rows 361 to 369 of GOLDEN's 769, from column 388 on.
They repeat every 51 columns. The mean of all repeats is one round of 51 columns.

HOW. A phrase is drawn 4 pixels high. The width of each letter is rounded to whole pixels, and a
pixel that the letter only touches counts as letter. Only the outline is kept: the pixels beside a
letter. The phrase must be 51 columns wide with no space after its end, because it follows itself.
LIKENESS is 1 for equal and 0 for unrelated patterns; the mean of each row is taken off first, so
that the two strong rows alone give nothing. Each phrase may be moved to its best place.

CONTROLS
  1. The length of a round: all lengths from 20 to 100 columns.
  2. 1,200 other phrases of four words with the same numbers of letters and the same width, made
     from the lists of common words below.
  3. Phrases with one word exchanged. Some of them give the same outline.

EXPECTED. 51 columns are the best length. The phrase reaches 0.922, and the best of 1,200 others
0.563. THREE or THEME for THERE, and NONE for MORE, give exactly the same outline.

WHAT IT DOES NOT SHOW. At this size some letters look alike. The marks alone cannot tell THERE from
THREE or THEME, or MORE from NONE. The words are certain only together with the sound of DUAL, which
holds the phrase as text (dual_sentence.py). This program does not search other pictures for such lines.

Needs Python 3, numpy, Pillow, ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from video_steps import check_files, colours

SIDE = 769
ROWS, FROM = slice(361, 370), 388
ROUND = 51
HEIGHT = 4
PHRASE = "THERE IS ALWAYS MORE"
OTHERS = 1200
WORDS = (
    "ABOUT ABOVE AFTER AGAIN ALONG BEGIN BELOW BLACK BREAK BRING CARRY CAUSE CHILD CLEAN CLEAR CLOSE "
    "COLOR COULD EARLY EARTH EVERY FIELD FINAL FIRST FOUND FRONT GREAT GREEN GROUP HEARD HEART HORSE "
    "HOUSE LARGE LATER LEARN LEAVE LIGHT MIGHT MONEY MUSIC NEVER NIGHT NORTH OFTEN ORDER OTHER PAPER "
    "PLACE PLANT POINT POWER QUICK RIGHT RIVER ROUND SHORT SMALL SOUND SOUTH SPACE STAND START STATE "
    "STILL STORY STUDY TABLE THEIR THESE THING THINK THOSE TODAY UNDER UNTIL VOICE WATCH WATER WHERE "
    "WHICH WHITE WHOLE WOMAN WORLD WOULD WRITE YOUNG",
    "AM AN AS AT BE BY DO GO HE IF IN IT ME MY NO OF ON OR SO TO UP US WE",
    "ACROSS ALMOST ANIMAL ANSWER APPEAR BEFORE BEHIND BETTER CANNOT CHANGE CIRCLE COURSE DURING "
    "ENOUGH FAMILY FATHER FIGURE FOLLOW FRIEND GROUND HAPPEN ISLAND LETTER LISTEN LITTLE MOTHER "
    "NOTICE NUMBER PEOPLE PERSON PLEASE RATHER REALLY RECORD SCHOOL SECOND SHOULD SIMPLE SINGLE "
    "SPRING STREET STRONG SUMMER SYSTEM TOWARD TRAVEL VOWELS WINDOW WINTER WONDER YELLOW",
    "ALSO AREA AWAY BACK BASE BEEN BEST BLUE BOOK BOTH CALL CAME CITY COLD COME DARK DEEP DOOR DOWN "
    "DRAW EACH EASY EVEN FACE FACT FALL FARM FAST FIND FIRE FISH FIVE FOOD FOOT FOUR FREE FROM GAVE "
    "GIRL GIVE GOLD GOOD HAND HARD HAVE HEAR HELP HERE HIGH HOLD HOME IDEA INTO JUST KEEP KING KNOW "
    "LAND LAST LEFT LESS LIFE LINE LIST LIVE LONG LOOK MAKE MANY MARK MIND MOON MOST MOVE MUCH NAME "
    "NEAR NEXT ONCE ONLY OPEN OVER PAGE PART PLAN REST ROAD ROCK SAME SEEM SHIP SHOW SIDE SNOW SOME "
    "SONG SOON STAR STAY STEP STOP SURE TAKE TALK TELL THAT THEM THEN THEY THIS TIME TREE TRUE TURN "
    "UNIT VERY WAIT WALK WANT WARM WEEK WELL WENT WERE WHAT WHEN WILL WIND WITH WOOD WORD WORK YEAR",
)


def read_marks(video):
    """1 for a gray mark, 0 for black, and nothing where the second picture stands."""
    picture = colours(video)[:SIDE * SIDE].reshape(SIDE, SIDE, 3)[ROWS, FROM:]
    high, low = picture.max(axis=2), picture.min(axis=2)
    return np.where(high < 16, 0.0, np.where(high - low < 16, 1.0, np.nan))


def one_round(marks, length):
    """The mean of all rounds of this length."""
    known = np.isfinite(marks)
    return np.array([[marks[row, start::length][known[row, start::length]].mean()
                      if known[row, start::length].any() else 0 for start in range(length)]
                     for row in range(len(marks))])


def test_the_length(marks):
    """How much of the spread of the marks a round of each length explains, on rounds not used for
    the mean: the odd rounds are compared with the even ones."""
    scores = {}
    for length in range(20, 101):
        turn = np.arange(marks.shape[1]) // length % 2
        halves = []
        for which in (0, 1):
            part = np.where(turn == which, marks, np.nan)
            halves.append(one_round(part, length))
        scores[length] = (evened(halves[0]) * evened(halves[1])).sum()
    best = sorted(scores, key=scores.get, reverse=True)[:3]
    print("1. LENGTH OF A ROUND, likeness of the odd and the even rounds")
    print("   best: " + ", ".join(f"{length} columns ({scores[length]:.2f})" for length in best))


def evened(pattern):
    pattern = pattern - pattern.mean(axis=1, keepdims=True)
    return pattern / (np.sqrt((pattern ** 2).sum()) + 1e-9)


class Typeface:
    def __init__(self, name):
        self.small, self.large = (
            ImageFont.truetype(name, size, layout_engine=ImageFont.Layout.BASIC)
            for size in (HEIGHT, 1000))

    def width(self, text):
        return sum(int(self.large.getlength(c) * HEIGHT / 1000 + 0.5) for c in text)

    def outline(self, text):
        """20 rows and one round of columns: what is beside a letter and no letter itself."""
        letters, place = np.zeros((20, ROUND), bool), 0
        for c in text:
            paper = Image.new("L", (24, 20))
            ImageDraw.Draw(paper).text((8, 6), c, 255, font=self.small)
            for row, column in zip(*np.nonzero(np.asarray(paper) > 2)):
                letters[row, (place + column - 8) % ROUND] = True
            place += self.width(c)
        beside = np.roll(letters, 1, 1) | np.roll(letters, -1, 1)
        beside[1:] |= letters[:-1]
        beside[:-1] |= letters[1:]
        return (beside & ~letters).astype(float)


def best_likeness(outline, target):
    rows = len(target)
    best = -1
    for top in range(len(outline) - rows + 1):
        part = evened(outline[top:top + rows])
        best = max(best, max((np.roll(part, move, axis=1) * target).sum()
                             for move in range(ROUND)))
    return best


def main(video, name):
    marks, typeface = read_marks(video), Typeface(name)
    test_the_length(marks)
    mean = one_round(marks, ROUND)
    print("\n   one round of 51 columns, the mean of all:")
    for row in mean:
        print("   " + "".join("#" if value > 0.5 else "." for value in row))
    target = evened(mean)

    print(f"\n2. THE PHRASE. Its width in this typeface: {typeface.width(PHRASE)} columns")
    if typeface.width(PHRASE) != ROUND:
        sys.exit("This typeface is not Verdana: the phrase would not repeat after 51 columns.")
    print(f"   {best_likeness(typeface.outline(PHRASE), target):.3f}  {PHRASE}")
    chance, lists, others = np.random.default_rng(1), [part.split() for part in WORDS], {}
    while len(others) < OTHERS:
        text = " ".join(chance.choice(words) for words in lists)
        if text not in others and typeface.width(text) == ROUND:
            others[text] = best_likeness(typeface.outline(text), target)
    order = sorted(others, key=others.get, reverse=True)
    print(f"   CONTROL, {OTHERS:,} other phrases: {others[order[0]]:.3f} at most ({order[0]}), "
          f"{np.median(list(others.values())):.3f} in the middle case")
    print("\n3. ONE WORD EXCHANGED")
    for text in ("THREE IS ALWAYS MORE", "THEME IS ALWAYS MORE", "THERE IS ALWAYS NONE",
                 "THERE IS ALWAYS LESS", "THERE IS NOTHING MORE"):
        if typeface.width(text) == ROUND:
            print(f"   {best_likeness(typeface.outline(text), target):.3f}  {text}")
        else:
            print(f"   does not fit: {typeface.width(text)} columns  {text}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    check_files(sys.argv[1:])
    main(*sys.argv[1:])
