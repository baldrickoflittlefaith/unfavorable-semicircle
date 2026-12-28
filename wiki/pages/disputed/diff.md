---
title: DIFF
family: "Third channel: text in colors"
families: [hidden-text]
tags: [text in colors, sound not explained, found by this project, first published by mnat, disputed author]
summary: "A video of forty-one seconds with flashing colors and an irregular beat. The colors spell out the Gettysburg Address, with about one letter in 22 damaged."
date: 2018-05-26
group: disputed
state: partly solved
shows: "Text: the Gettysburg Address, damaged"
channel: "[[third-channel|Third channel]] (disputed)"
length: "0:41"
sources: [DIFF]
evidence:
  - analysis/widths-and-delock/diff_text.txt | the errors, compared with the speech
  - analysis/widths-and-delock/diff_green.txt | the tests of the green channel
  - analysis/diff-colours/read.txt | the text and the green channel by both color rules
  - analysis/disputed-pages/facts.txt | frames, repeats and characters, measured again
---

DIFF is a video of 41 seconds, posted on May 26, 2018, 18 days after the last [[azo|AZO]]. Its 1,230 frames are plain colors that spell the beginning of the [Gettysburg Address](https://en.wikipedia.org/wiki/Gettysburg_Address). It is still at [youtube.com/watch?v=_GYQGUG8AR0](https://www.youtube.com/watch?v=_GYQGUG8AR0).

::video one-offs/diff

## The text

The text is read as in [[azo#reading-procedure|AZO]]: the repeated frames are left out, red gives the first half of each number and blue the second. In DIFF the repeats are the frames whose number leaves 5 when divided by 6. That leaves 1,025 frames [@1]. The first two are the same character, so there are 1,024 characters.

The text stops in the middle of a word, at "the unfinished work which they who fought here h". Its first line and a later one, with the wrong characters in bold:

> FFo**t**r score and **t**even yea**a**s **&#96;**go, our fath**u**rs brought forth
>
> It is altogether fitting and prop**f**r t**X**at w**f** should do this.

The file is labeled with the rule BT.709, but [[test-log-pictures#which-composites-on-the-wiki-differ-from-the-videos|was made by the older BT.601]]. By the label, about three letters in ten come out wrong or unreadable. It is therefore read by BT.601.

Compared with the speech, 977 of the 1,024 characters are right and 47 wrong, about one in 22 [@hidden-text-2]. Most errors come from colors that lie too far from the multiples of 16. In NEO and AZO the distance is typically 1 level, and here 3.4. Compression of the video is the likely cause, because a green channel that changes at random is harder to compress than an empty one. No pattern was found in the errors.

mnat found the same text independently, by the same rule, and published it on December 24, 2026, and a day later with details: 95.80% of the characters right ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `diff_gettysburg_address`). This project's count is 95.4%.

::evidence analysis/widths-and-delock/texts/diff.txt | the text as it comes out

The green channel does not take part in the text. Its values are spread evenly from 0 to 255 (mean 128.0, where an even spread gives 127.5). They show no link to the letters, to red or to blue beyond what chance gives, at any of 2,048 shifts (the letters added or subtracted, at 1,024 places each). They may be random numbers. An encrypted message would look the same, so the test cannot exclude one.

## The sound

Malcolm described it as music buried in interference, with a repeating beat. alexbassguy named the program that he thought had made it, Glitch2 by Illformed, a plugin with a recognizable rhythm: "I know EXACTLY how that audio was created, and it's very incongruous with 'real' UFSC." He made something similar by running it on simple sound and distorting the result. The two have not been compared. [[test-log-soundtracks#do-gen-coef-and-diff-hold-an-inverted-echo-as-run-does|No inverted echo]] like that of [[run|RUN]] was found in DIFF. One of 10% of the sound's height, 0.07 to 0.8 seconds later, would have been seen.

## Laid out as a picture

N25_CT13 laid the frames out in two ways before the text was known. As the frames are characters, there is no row length to find.

::image DIFF_36.png | The colors of DIFF in rows of 36, the nearest to a square

::image DIFF_6.png | The colors of DIFF in rows of 6. One pixel repeats before each new row, which is the repeat of every sixth frame

::cloud one-offs/diff | The colors of the frames as [[3d-composites|points in space]]. Because the colors are the letters of a text, the cloud shows which colors occur, and not an object

## Behavior in a player <span id="behaviour-in-a-player"></span>

DIFF and [[cfo|CFO]] both made the YouTube player on an Android phone stop at 0:10 ([video](https://www.youtube.com/watch?v=jka_w-QgG00)). The cause is unknown.
