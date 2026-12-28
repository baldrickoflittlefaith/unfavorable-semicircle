---
title: NEO
family: "Third channel: text in colors"
families: [hidden-text]
tags: [text in colors, sound not explained, found by this project, first published by mnat, disputed author]
summary: "A video of nearly eight hours that contains the whole of Pride and Prejudice, one character per frame."
date: 2018-04-29
group: disputed
state: solved
shows: "Text: all of Pride and Prejudice, one character per frame"
channel: "[[third-channel|Third channel]] (disputed)"
length: "7:58:24"
sources: [NEO]
evidence:
  - analysis/piece-lengths/lead_check.txt | the joins in NEO and FORM 0, measured with a second program
  - analysis/piece-lengths/table.txt | the lengths that 17 rules give
  - analysis/disputed-pages/read_text.py | reads the book from the video file
  - analysis/disputed-pages/read_text.txt | the comparison with the first reading
  - analysis/widths-and-delock/compare_books.txt | the comparison with Project Gutenberg's file
  - analysis/widths-and-delock/text.txt | how exactly the colors lie on the steps
  - analysis/stretching/undo.txt | the joins in the sound and the change of speed
  - analysis/disputed-pages/sounds.txt | where the sound ends
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
  - analysis/diagrams-words/neo_letters.py | draws the first letters
  - analysis/diagrams-sound/stretch.py | draws five pieces of the sound, before and after stretching
---

NEO is a video of 7 hours 58 minutes 24 seconds, posted on April 29, 2018, a month after [[coef]] and five days before [[azo]]. Each of its 717,614 frames is one plain color, and each color is one character of *[Pride and Prejudice](https://en.wikipedia.org/wiki/Pride_and_Prejudice)*. It is still at [youtu.be/vSrHlxNw180](https://youtu.be/vSrHlxNw180).

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Statement | Certainty |
| --- | --- |
| Every frame is one character, and together they are the whole book | Proven. All 717,614 characters agree with the published text, except the last line break |
| The sound is about 30 seconds long and was stretched by laying short pieces of it anew | Very likely. The program that did this is not proven |
| Who made the video, why this book was chosen, and what the 30 seconds of sound are | Unknown. The maker is [[third-channel#authorship|disputed]] |

::video one-offs/neo

## The text

The first frames say: "The Project Gutenberg EBook of Pride and Prejudice, by Jane Austen".

::image analysis/diagrams-words/neo-letters.png | Calculation of a letter from the color of a frame, with the first frame of NEO as the example

::evidence analysis/widths-and-delock/texts/neo.txt | the whole text, read from the video

### Reading procedure

The same procedure, with one more step, reads [[azo|AZO]] and [[diff|DIFF]].

1. Take one color per frame by averaging all 2,500 points of the frame. The first frame of NEO is about 80 red, 63 green and 0 blue. Programs differ here by a level or two.
2. Divide red and green by 16 and round to the nearest whole number. The first frame gives 5 and 4. The colors lie close to multiples of 16: the larger of the two distances is typically 1.0 level, where evenly spread colors would give 5.7. Blue is not used, and stays between 0 and 1.
3. Multiply the first number by 16 and add the second. In the example, 5 × 16 + 4 = 84.
4. Look the number up in the table of characters. 84 is T.

::evidence analysis/disputed-pages/read_text.py | the procedure as a program: `python3 read_text.py letters VIDEO`. [[repeat#two-further-programs|Where to get the video]]

A character is stored as a number from 0 to 255. A color channel has the same range, so one channel would be enough. Video compression changes colors by a level or two, however, which would turn one letter into its neighbor. In steps of 16 such an error does no harm.

### Comparison with the published file

The text was compared with [Project Gutenberg's file](https://www.gutenberg.org/ebooks/1342) of the book. Every character agrees, and the only difference is that the final line break is missing [@hidden-text-1]. The file is the edition "Last Updated: March 10, 2018", seven weeks older than the video, and its opening notice and closing license are included.

mnat's program, published on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `azo_and_neo_are_five_gutenberg_books`), gives the same 717,614 bytes.

No message was added to the book. If there is one, it lies in the choice of the book.

### Earlier work

kingrodian counted the 717,614 frames, which is the number of characters, and found almost nothing in the blue channel. Tohwil counted 6,136 different colors in a [[composites|composite]]. After averaging each frame, as above, 97 remain, for 86 different characters. twig proposed in 2021 to compare the counts of colors with those of letters. [[hidden-text|Hidden text in colors]] gives the history and the other videos.

Every row length up to 3,000 was tried before the text was found, and none gave a picture, because there is none. The weak repeat that mnat reports at 72 and 144 frames is the length of the book's lines: they are most often 72 characters long, and the repeat remains when the letters are shuffled within each line.

::cloud one-offs/neo | The colors of NEO as points in space, which lie on a flat sheet in rows of small clumps. Each clump is one character. The community wiki compares the shape to a tree and to a keyboard

## The sound

The sound is a quick sputter of about 8.5 bursts a second. The last few bursts get shorter, and it stops at [7:29.8](/wiki/sound-viewer#one-offs/neo&t=440&s=14&f=0-16000). The rest of the video is silent. Nothing is left above about 15,000 Hz. ben's fractals thinks that this comes only from saving in a compressed format, which has not been tested.

::image Neo_frequency_analysis.png | Spectrum of NEO's sound with the cut-off, by unfavorablist

### Slowed by cutting and repeating <span id="how-it-was-slowed"></span>

The sound was made about 14.9 times longer [@1]. In November 2025 ben's fractals said that it looks like the low-quality method of the program Audacity, down to the size of the blocks. [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|A test by this project agrees]].

- **The method.** The sound is cut into short overlapping pieces, and most of each piece is played again. In Audacity from 2.0.6 to 3.2.0 a new piece starts every 5,160 samples if the sound has 44,100 samples a second, and every 5,616 if it has 48,000. [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|SoundTouch 1.4 to 1.9.2]], the part of Audacity that does this, is in other programs too.
- **The measurement.** NEO's joins lie 5,159.70 samples apart, from start to end. This equals 5,616 samples at 48,000 a second, converted to the 44,100 of the video. The sound was therefore stretched at 48,000. Where the pieces overlap they agree at 0.95 (1 is identical). At the worst other place they agree at 0.76.
- **The amount.** Each piece starts on average 346.2 samples further on in the original than the one before. The sound was therefore stretched by a factor of 5,159.7 ÷ 346.2 = 14.90, which as a change of tempo is −93.29%. When this is undone, 449.5 seconds become 30.3.
- **The end.** At 7:29 the pieces run off the end of the original sound, which shortens the last bursts. A recorded speech followed by silence ends in the same way when it is stretched.

::image analysis/diagrams-sound/stretch.png | Five pieces of NEO's sound from 1:49, each drawn where it starts in the original, and as the video plays them one after another (bottom). The orange part is one moment of the original, which the video plays five times

::image analysis/stretching/marks.png | Marks of stretching in ordinary sounds stretched by this project (left) and in the videos (right). The top two rows are about NEO

Other programs use the same method, so Audacity is not proven. [[form|FORM]] was stretched in the same way, about 4.2 times. Among the accepted videos, [[golden#the-sound|GOLDEN]] has pieces of the same original length, [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|5,160 samples]], which fits Audacity's change of pitch. Many people use Audacity, so this is weak evidence of one maker. [[harvest|HARVEST]], [[limit|LIMIT]] and [[clean|CLEAN]] were tested and were slowed by other means.

### The 30 seconds

[[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|The restored sound]] resembles an ordinary recording, made so loud that it distorts. Its quiet parts hold a hum at 50 Hz and its multiples, the frequency of mains electricity in much of the world. A borrowed recording could come from anywhere. Between the hums are louder sounds, strongest near 1,000 Hz. No copy of it was found in 556 other soundtracks, [[test-log-soundtracks#is-neos-restored-sound-in-another-soundtrack-at-another-speed|at 1/8 to 8 times the speed]], forward or backward.

::sound analysis/unstretched/neo-restored-whole.mp3 | NEO's sound with the stretching undone, a loud and harsh passage of 30 seconds

## The name

The name may be the prefix meaning new, the hero of *The Matrix*, or an anagram of "one". Nothing in it points to the book.
