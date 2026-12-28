---
title: AZO
family: "Third channel: text in colors"
families: [hidden-text]
tags: [text in colors, silent, found by this project, first published by mnat, disputed author]
summary: "Five silent videos, posted on five consecutive days, each of which contains a whole book, one character per frame."
date: 2018-05-04
until: 2018-05-08
count: "5"
held: "all"
group: disputed
state: solved
shows: "Text: five whole books, one character per frame"
channel: "[[third-channel|Third channel]] (disputed)"
sources: [AZO]
evidence:
  - analysis/disputed-pages/read_text.py | reads the books from the video files
  - analysis/disputed-pages/facts.txt | frames, repeats and characters of all five
  - analysis/widths-and-delock/compare_books.txt | the comparison with Project Gutenberg's files
  - analysis/widths-and-delock/azo0_copies.txt | the two copies of AZO 0
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

AZO is a series of five silent videos, posted from May 4 to 8, 2018, by UTC, one a day. In New York it was still the evening before each time. It began five days after [[neo]] and was the first series on YouTube since [[reset-strange-yd|the accepted accounts were deleted]] in September 2017. Each frame is one plain color, and each video holds a whole book.

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Statement | Certainty |
| --- | --- |
| Each video is a whole book, one character per frame | Proven. All characters agree with published texts |
| The colors do not form a picture as well | None was found at any row length up to 3,000 |
| Who made the videos, and why these books were chosen | Unknown. The maker is [[third-channel#authorship|disputed]] |

::video one-offs/azo-0

## The books

| Video | Book | Posted (UTC) | Length | Frames | Characters |
|---|---|---|---|---|---|
| [AZO 0](https://www.youtube.com/watch?v=gZ5qUx1h9m8) | [*The Strange Case of Dr Jekyll and Mr Hyde*](/wiki/code/analysis/widths-and-delock/texts/azo-0.txt), Robert Louis Stevenson | May 4, 01:50 | 1:48:41 | 195,651 | 163,043 |
| [AZO 1](https://www.youtube.com/watch?v=-KE9J1KpUEM) | [*A Discourse on Method*](/wiki/code/analysis/widths-and-delock/texts/azo-1.txt), René Descartes | May 5, 03:26 | 1:40:20 | 180,615 | 150,513 |
| [AZO 2](https://www.youtube.com/watch?v=bHUAUa2mbLA) | [*Email 101*](/wiki/code/analysis/widths-and-delock/texts/azo-2.txt), John Goodwin | May 6, 03:18 | 1:39:23 | 178,910 | 149,092 |
| [AZO 3](https://www.youtube.com/watch?v=TTaNJGkTGxQ) | [*Tom Sawyer, Detective*](/wiki/code/analysis/widths-and-delock/texts/azo-3.txt), Mark Twain | May 7, 02:47 | 1:36:31 | 173,745 | 144,788 |
| [AZO 4](https://youtu.be/CHBKIHVsVoU) | [*A Child's Garden of Verses*](/wiki/code/analysis/widths-and-delock/texts/azo-4.txt), Robert Louis Stevenson | May 8, 02:35 | 49:14 | 88,623 | 73,853 |

The books explain why the videos have different lengths, which is unusual within one series. The community wiki says that they were posted at exactly the same time each day. The times differ by up to 96 minutes.

### Reading procedure

The procedure is that of [[neo#reading-procedure|NEO]], with two changes:

1. The repeats are left out. The videos were made at 25 pictures a second and saved at 30. The frames whose number, counted from 0, leaves 4 when divided by 6 repeat the one before [@1]. With them the first words read "The  Projeect Guutenbeerg".
2. Blue gives the second half of each number. NEO uses green, which is not used in AZO.

AZO 0's file is labeled with another rule for turning stored values into colors than the one used to store them. Read by its label, about one character in three comes out wrong. The older rule, BT.601, gives a clean text.

The five texts were compared with Project Gutenberg's files. Every character agrees, apart from the final line break, and one header line ("Character set encoding: ASCII") that AZO 1, 2 and 4 lack. No word is added, changed or missing [@hidden-text-1].

mnat decoded the videos independently and published the result on December 24, 2026, with details a day later ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `azo_and_neo_are_five_gutenberg_books`). mnat's program, run by this project, gives texts of AZO 1 to 4 and of NEO that are identical to those above in every byte.

## Two copies of AZO 0

The copy on archive.org runs at 29.97 frames a second in place of 30. It has 195,456 frames, 195 fewer than the one on the channel, and has lost 131 letters. In addition, its picture stands still for 161 frames, or 5.4 seconds, from 29:14, where 134 letters were sent. mnat published this standstill on December 24, 2026, with details a day later ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `azo_0_is_jekyll_and_hyde`), and it was confirmed here. This wiki uses the channel's own copy.

## The colors <span id="the-colours"></span>

There is no picture. kingrodian tried a width of 600, and this project every width up to 3,000. The colors resemble purple static, because only red and blue are used. kingrodian had found almost nothing in the green channel.

<span id="the-picture"></span>In three dimensions the colors fall on a grid of 16 by 16 clumps, as kingrodian observed, because each half of a number has 16 possible values. Between 83 and 90 of the 256 places are filled in each video, one for each character that the book uses.

::cloud one-offs/azo-0 | The points lie on a flat sheet, as in NEO | Facing the sheet @0,1.57 | Edge-on @0,0

::image Azo_grid.png | The sheet from the same side, with the grid drawn in by kingrodian

extra compared AZO 0, 1 and 2 and found much the same shape. AZO 4, the shortest, has it too:

::cloud one-offs/azo-4 | AZO 4

A [[video-scopes#lines-colours-that-are-text|video scope]], a graph of the brightness, shows the same few values as level lines.

pamkatherabbit saw frames with pixels beside the main image, which is unusual. The cause is unknown.

## The name

[Azo](https://en.wikipedia.org/wiki/Azo) has several meanings, none of them obviously connected.
