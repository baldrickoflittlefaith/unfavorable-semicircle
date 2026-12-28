---
title: CLEAN
finds: [greet, stabilitory]
family: Pictures
families: [text-in-sound]
tags: [one pixel per frame, text in the sound, found by this project, first published by mnat]
summary: "Eight videos that together make one picture of colored blocks with black steps. Both sound channels are text files played as sound. The right one opens with \"GREET\" and repeats \"stabilitory\" and \"hold\", with \"testing\" and \"no_results\" at regular places. The left one is mainly a list of the characters of MS-DOS, repeated at lower and lower speeds."
date: 2016-11-26
until: 2016-11-30
count: "8"
held: "all"
group: second
state: solved
shows: "Bright blocks with black steps, 512 × 512"
channel: "[[second-channel|Second channel]]"
length: "17:37 each"
sources: [CLEAN]
evidence:
  - analysis/mnat-repo/words/greet.txt | the opening word, with the timing taken from the list after it
  - analysis/mnat-repo/hold_gold.txt | "hold" against "gold" and the other letters, in two copies
  - analysis/clean-page/walk/read_right.py | the worked example, from the wave to the letters
  - analysis/fresh-reader/clean_by_hand.py | both channels read a second time from the steps on this page
  - analysis/fresh-reader/clean_by_hand.txt | its results
  - analysis/clean-page/walk/check.txt | the picture, the soundtracks and the end of the text, measured again
  - analysis/clean-left/held.txt | the left channel against the wave made from the list, and against other lists
  - analysis/clean-left/read2.txt | each line of the list: the byte measured and the byte predicted
  - analysis/clean-left/table.txt | how many lines agree, with this list and with others
  - analysis/clean-left/lead_check.txt | the list found by a second program with other tables
  - analysis/text-pages/clean_breaks.py | reads "testing" and "no_results"
  - analysis/text-pages/clean_breaks.txt | its output for all eight videos
  - analysis/sound-files/clean_read.txt | the values of the two words, in all eight videos
  - analysis/poem/check/clean_words.txt | the two words against 3,000 scrambled versions
  - analysis/speed-matches/clean.txt | the left channel compared with itself at other speeds
  - analysis/true-sizes-page/check.txt | the row length, measured again
---
CLEAN 0 to 7 were posted from November 26 to 30, 2016, between the videos [[crimp]] and [[fold]]. Each frame shows one color, and in order the frames of all eight videos make one picture, a [[composites|composite]]. The two sound channels hold two different texts, in each case a text file that was opened as if it were a recording.

::image analysis/frame-rule/clean-by-rule-double.png | Picture reconstructed from the eight videos at their likely [[true-sizes|true size]], 512 × 512. Black steps run down from the top, and the last column on the right is black in 96% of the rows. The 3% of the pixels that were lost in the videos are placed by [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|the rule of the program ffmpeg]] and filled with their left neighbor

| Part | Result | Certainty |
| --- | --- | --- |
| Picture | 512 rows of 512 pixels. Its subject is unknown | 495.5 saved frames to a row, measured. 512 × 512, likely[@1] |
| Right channel, opening | "GREET", 38 times, then the characters from 0 to Z | Proven, for [the reasons given below](#certainty-of-greet)[@9] |
| Right channel | "stabilitory", "hold", "testing", "no_results", in a fixed order | Proven. Every character of the four words rounds to the right number ([details](#certainty))[@8] |
| Left channel | The characters of MS-DOS, one to a line, at five or six speeds | Proven. [Ten lines](#lines-that-differ) differ from Microsoft's table[@11][@12] |
| Left channel, two short passages | The words "generation" and "hours", with lines of digits | [Very likely](#short-passages)[@14] |

::video series/clean-0

## The picture

Each frame is one pixel. In a single saved video a row is [[test-log-sizes#can-the-row-length-be-calculated-from-the-colours-alone|495.48 frames]] long. The eight videos joined need 495.53, because each begins about three frames late, or 495.55 in the community's measurement[@1]. Because a row of a picture has a whole number of pixels, frames must have been lost or repeated in saving. If they were made at 31 a second and saved at 30, one in 31 was lost, and 495.5 × 31 ÷ 30 gives a row of 512. The 253,712 saved frames make 512.03 rows of 495.5, 64 from each video.

The alternative is an original slower than 30 a second, whose frames would be repeated at a regular distance. [No such rhythm was found](/wiki/file/analysis/clean-page/walk/check.txt), while a test copy with repeats showed it clearly. At 512 to a row, with the lost pixels placed by [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|the rule of the program ffmpeg]], the last column is black in 96% of the rows[@3], which gives the picture a black edge one pixel wide. The speed is still inferred from the square shape, because [[test-log-sizes#checking-the-sizes-against-the-2022-pictures|a search]] could not find it from the video alone. The series [[brother]], which ended a week before, has the same size.

[The same check](/wiki/file/analysis/clean-page/walk/check.txt) shows that the picture above holds all eight videos, with its colors in the right order[@2].

::cloud all/clean | The colors of the eight videos as points in space

[[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A search for drawn letters]] found none 11 pixels high or more at full contrast. Smaller or fainter ones could have been missed.

## The text in the right channel

The right channel is a text file opened as sound, in which the number of each character (97 for a, 46 for a period) is [[how-it-was-made#text|one height of the wave]]. It has 300 characters a second:

> stabilitory...hold...stabilitory...hold... (96 times)<br>
> ...testing...<br>
> stabilitory...hold...stabilitory...hold... (96 times), and so on

The word "no_results" follows the first "...testing..." and every seventh one after it, directly before the next "stabilitory"[@4].

::image analysis/clean-page/walk/right.png | The right channel of CLEAN 0, with one dot for each character. The dots miss the exact numbers by a few units, because each character disturbs its neighbors

| Part | Characters | Time | How often |
| --- | --- | --- | --- |
| "stabilitory...hold..." | 21 | 0.07 s | 96 times in a row |
| The 96 rounds and "...testing..." | 2,016 + 13 = 2,029 | 6.76 s | 147 times |
| Seven of those and one "no_results" | 7 × 2,029 + 10 = 14,213 | 47.4 s | 21 times, the word first at 7.4 s |

The text begins at 0.68 seconds and has 299,069 characters. After the 147th "testing" the loop starts once more, and breaks off at 997.57 seconds (16:37) within a word, after "stabilit". These times are those of the WebM copies. All eight videos are held in this form, and all hold this text at the same times, with values that differ by 0.2 at most ([output](/wiki/file/analysis/text-pages/clean_breaks.txt)). This project read it on December 23, 2026, and the left channel a day later. The sound viewer shows [one "testing"](/wiki/sound-viewer#series/clean-0&t=13&s=2&f=0-400).

"Stabilitory" is half the name of the creator's other channel, [[stabilitory-newing|Stabilitory Newing]], which had started twelve weeks before. "Hold", "testing" and "no_results" resemble messages of a computer program, but no such program was looked for. mnat, [[investigation#mnat|a member of the community who works independently of this project]], published these words on December 24, 2026, and [the text in full](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) a day later[@5].

### Reading procedure

The program `clean_words.py`, in the box "[Check this page](#check-this-page)", reads the text from CLEAN 0 (WebM) without being given a word or a letter. Its steps are given here with the h of "hold" as the example:

1. Decode the right channel, and remove everything above 150 Hz with a [Fourier transform](https://en.wikipedia.org/wiki/Fourier_transform), because 300 characters a second cannot produce such pitches. Turn each height of the wave into a number by 128 + 128 × height.
2. Lay the sound over itself at every distance. It repeats after 21 characters, which is "stabilitory...hold...", and best after 14,213 characters, at a [[words#term-match-correlation-or-likeness|likeness]] of 0.9995. Average twenty of these long rounds.
3. List the places at which a height differs from those 21 characters before and after it. They are the interruptions, which hold the added words.
4. Calculate the numbers of the characters. A character is not one separate height, but a peak with ripples that reach its neighbors. Two properties of this shape are unknown: the exact moment of the peak, and the way in which the highest pitches, near 143 Hz, were weakened when the sample rate of the sound was raised. The program calculates all characters for 5,000 combinations of the two and keeps the one whose results lie nearest to whole numbers, because the number of a character is whole. The h becomes 104.1 in the loop[@8] and 104.0 in the interruption.
5. Round each number and look it up in the [ASCII code](https://en.wikipedia.org/wiki/ASCII), where 104 is an h and 103 a g.

The loop is printed as "tabilitory...hold...s", because the program begins it at an arbitrary place, and the longest interruption as ".hold..-...testing...no_resultss", in which the last s begins the next loop, and the hyphen (45) is a period (46) that reads 45.4.

An earlier program, [`clean_breaks.py`](/wiki/file/analysis/text-pages/clean_breaks.py), read the two added words from all breaks of a video. At 147 places the loop is interrupted and then goes on, after 13 added characters at 126 places and after 23 at 21. The breaks of each kind are averaged. The effect of the known loop on its neighbors is calculated and removed, and the added characters are those that leave the smallest error. No word is given to the program.

<details class="data" markdown="1"><summary>The simpler reading: the measured value of each character over the whole of CLEAN 0 <span id="fold-the-measured-value-of-each-character-over-the-whole-of-clean"></span></summary>

This reading was made before the shape of a character had been measured. The number in parentheses is the ASCII number of the adopted character. Four letters round to another one: the s and the r of "stabilitory", the h of "hold" and the n of "no_results".

- **stabilitory:** s 114.2 (115), t 116.2 (116), a 97.0 (97), b 97.9 (98), i 104.9 (105), l 107.9 (108), i 105.0 (105), t 115.6 (116), o 111.2 (111), r 113.47 (114), y 121.47 (121)
- **hold:** h 103.3 (104), o 111.1 (111), l 107.8 (108), d 100.2 (100)
- **The six marks of a round:** 45.5 to 46.1, 45.8 on average (a period is 46)
- **testing:** t 115.8 (116), e 100.9 (101), s 115.0 (115), t 116.0 (116), i 105.2 (105), n 109.6 (110), g 103.4 (103). The six marks before it: 45.4 to 46.3
- **no_results:** n 109.3 (110), o 111.3 (111), _ 94.9 (95), r 114.2 (114), e 101.2 (101), s 114.8 (115), u 117.2 (117), l 107.9 (108), t 116.1 (116), s 114.9 (115)

</details>

### Certainty

- **The whole text at once.** A second program makes the wave of the text and compares it with 975 seconds of CLEAN 0. The likeness is 0.996. If the added words are left out, the calculated wave falls out of step with the sound and the likeness drops to 0.00. One starting place serves for the whole. Because sound that was cut and joined would seldom stay in step, the added words were very likely in the file before it became sound.
- **"Hold", as opposed to "gold".** The two words differ by one step in one letter, 104 for h and 103 for g. With [[test-log-sound#can-the-letters-of-cleans-right-channel-be-read-without-the-sense-of-the-words|a measured pulse]], that is, the shape that a single character leaves in the wave, taken from the sound itself, the letter gives 103.90 to 103.99 in two WebM copies and 104.45 in the MP4 copies of the 2023 archive, which is h[@8]. If the weakened pitch of 142.9 Hz [[test-log-sound#is-the-second-word-in-clean-gold-or-hold|is left out]], "hold" also fits better than all 25 other letters at 8 of 8 places of CLEAN 0, with a miss of 0.23, where "gold" has 0.36[@7]. A second, noisier copy does not decide. The simpler reading gives 103.3, nearer to g, because it [restored that pitch by an estimate](#corrections). This project read "gold" until mnat published "hold" on December 24, 2026.
- **"Stabilitory".** In the simpler reading 9 of the 11 letters round to the right character. The first s (114.2) and the r (113.47) fall one short. With the measured pulse both round to the right character (114.56 to 114.71 and 113.64 to 113.70). In the middle of CLEAN 0 a separate, simpler program misses the words by 1.76 on average; the best of 3,000 random orders of its letters misses by 7.87. At two other places it loses its step.
- **"Testing".** All seven letters round correctly at the 126 plain breaks. The average miss is 0.20. Of 5,570 English words of seven letters the next is "setting", 0.42. At the 21 breaks with "no_results", "testing" and "setting" fit equally well.
- **"No_results".** In the simpler reading nine of the ten characters round correctly, and the first lies between m and n, slightly nearer to m. With the measured pulse it gives 109.66, which is n. "Results" misses by 0.16, the next word, "nervous", by 1.43.
- **Test on known text.** Given 23 characters of the plain loop as unknown, `clean_breaks.py` returned 18 correctly and five one step off. With the measured pulse 97.0 to 99.7% of such characters were right, where 95% was required.
- <span id="repetition-on-other-copies"></span>**Repetition on other copies.** The test with the measured pulse was [[test-log-sound#is-the-last-letter-of-cleans-opening-word-a-t-and-which-digits-stand-beside-hours|repeated without change]] on YouTube's MP4 copies of CLEAN 0 and 1, which were compressed separately. All characters of the four words round to the same numbers there. The calculated wave of the plain loop [misses the sound by 0.40 of a step](/wiki/file/analysis/clean-last/right_rar.txt), where 0.5 was the limit; in the first test this criterion [[test-log-sound#can-the-letters-of-cleans-right-channel-be-read-without-the-sense-of-the-words|had not been met]], with 0.65 to 0.76. Of the known characters, 96 to 98% were right in passages of 7 and 10 characters, but only 94 to 95% in passages of 13 and 91 to 92% in passages of 26. The four words have 4 to 11 characters.

### Beginning and end of the channel

The channel opens with the word GREET, 38 times. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published the word on December 24, 2026, and [[test-log-sound#how-does-clean-begin-and-what-fills-duals-block|this project confirmed it]] with a program of its own.

The passage before the main text has 500 characters a second. The measurement uses the MP4 copy of the [[archives|2023 archive]], in which it lasts from 0.07 to 0.71 seconds; the sound begins 0.03 seconds later there than in the WebM copy. After the last GREET come a line end and a list of the characters from 0 to Z, one to a line, which fixes the timing without any knowledge of the word. The five values are then 71.06, 82.06, 69.10, 69.09 and 84.00[@9]; the numbers of G, R, E, E and T are 71, 82, 69, 69 and 84. No other five capitals come within 0.25 on average[@9]. The sound begins on a G, and the line end follows a T, which shows that the word is GREET and not a part of the loop read from another place.

<span id="certainty-of-greet"></span>The word is graded proven because its five letters are read directly, to within a tenth of a step, by two programs of this project and a separate one by mnat. In the second test the last letter measures between 83.66 and 84.30 in all 24 solutions, from two copies that were compressed separately. One limit of that test, which concerns the list after the word and not the word itself, was not met.

<details class="data" markdown="1"><summary>The last letter of GREET in a second test</summary>

[[test-log-sound#is-the-last-letter-of-cleans-opening-word-a-t-and-which-digits-stand-beside-hours|The second test]] solved the five letters together from all 38 repeats, with the volume taken from the main text. The last one measures 84.03 in the MP4 and 83.84 in the WebM, where T is 84 and S is 83[@10]. An earlier reading of the WebM had pointed to S, because the list had been laid one line too late. The limit for the reading error of the whole list, 0.35 of a step, was not met, with 1.30 to 1.81, because its last six lines stand beside the cut to the main text. These lines were left out only after this had been seen. For the first 37 characters of the list the error is 0.17 to 0.23 in the MP4 and 1.04 to 1.09 in the WebM, so that the T rests on the MP4.

</details>

After the main text comes a short loop, from 997.57 to 998.00 seconds, whose text cannot be recovered. It is a pure tone of 83.33 Hz: a stretch of 0.012 seconds is repeated 35 times. What was in that stretch was lost when the sound was slowed. The loop was then already in one sound with the text before it, at 300 values a second, and such a sound keeps only the pitches under about 143 Hz. Of the loop, this leaves the tone and its average level. [[test-log-sound#can-the-text-of-the-loop-at-the-end-of-cleans-right-channel-be-recovered|A plain tone without any characters]] describes both edges of the loop better than any three or four characters do. In a test with loops made from known words, the right text of three to six characters came first in 35 to 72% of the cases. An earlier version of this page gave GAP as a possible reading. The three characters that fit best are A, G and P in the opposite order, and they fit worse than the plain tone. From 998.00 seconds to the end, at 17:37, the channel is silent.

## The left channel

The left channel is a text file, a list of the characters of [MS-DOS](https://en.wikipedia.org/wiki/MS-DOS), one to a line, from character 1 to character 254. MS-DOS, the system of early personal computers, numbered its characters from 0 to 255; the set used in the USA is [code page 437](https://en.wikipedia.org/wiki/Code_page_437). The first half has the usual letters, digits and marks, the second accented letters, frames and signs. Windows numbers the second half differently, in a set called [Windows-1252](https://en.wikipedia.org/wiki/Windows-1252). The list has the order of MS-DOS and the numbers of Windows, and signs that Windows lacks are replaced by similar ones or by a question mark (63), as in most of the lines 1 to 31 ([[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|test log]]).

::image analysis/clean-page/walk/left.png | Comparison of the left channel with the list. The upper part shows seven lines of the list in CLEAN 0, with white dots for the letters and gray ones for the line ends. The lower part shows the bytes predicted by Microsoft's conversion table and those measured

- **Reading.** The last stretch has 100 bytes a second, one height for every 441 samples. The heights alone give the letters A to Z to within 4, but é, â, ä and à 8 to 11 too low, because the pitches near 50 Hz were weakened and the wave was cut off at its lowest height. Both effects are removed by [a calculation](#reading-the-list) that uses the known line ends. A line has three bytes: the character, then 13 and 10, the line end. Three of the lines that differ from the table are shorter or longer. One round of the list has 767 bytes[@11].
- **Evidence for this list.** From A to Z the numbers rise one by one, as any rising tone would. The second half excludes a tone: é, â, ä and à follow each other in MS-DOS, and have the numbers 233, 226, 228 and 224 in Windows. The sound jumps in the same way. In all, 246 lines agree with the predicted byte to within 1.5, on the scale of 0 to 255[@11]. Of the last 95 lines this list fits all; those of MS-DOS for western and central Europe (850 and 852) fit 53 and 40. One limit of [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|a second check]] was not met, because another character set, laid backward over the quiet stretches, came as close.
- **Order of the rounds.** The first round stops after 701 bytes, in the middle of a line. Then 42 whole copies follow, and last the 66 bytes that the first lacked. This order results if the list is copied and pasted 42 times at that point of itself, but a program that inserted the copies would give the same order, and which of the two happened is unknown.
- <span id="lines-that-differ"></span>**Lines that differ.** Ten lines do not follow Microsoft's table place by place. Before the opening bracket the table has eight characters, the space and the marks `!` to `'`, whereas the list has seven lines. [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|They hold]] `!`, an opening curly double quote, `#`, `$`, nothing, `x%x` and an opening curly single quote[@12]. The line for the space is thus missing, `!`, `#` and `$` are the characters of the table, and the other four are not. After line 254 follow ™, ® and ©[@12]. Three WebM files and YouTube's MP4 files of CLEAN 0 and 1, which were compressed separately, give the same numbers. A word processor turns straight quotes into curly ones, and the use of one is possible but not shown. The program that wrote the list, and its purpose, are unknown.

<details class="data" markdown="1"><summary><span id="reading-the-list"></span>The reading of the list step by step, with five of its lines</summary>

The steps were carried out for this page on CLEAN 0 (WebM) with [a separate program](/wiki/file/analysis/fresh-reader/clean_by_hand.py) ([output](/wiki/file/analysis/fresh-reader/clean_by_hand.txt))[@15].

1. **Start.** The left channel is silent, at the height 128, until 725.38 seconds. The first byte of line 1 lies at sample 31,989,309 (44,100 a second), and each further byte 441 samples later. The number is again 128 + 128 × height.
2. **Place of a line.** Counted from 0, line n from 1 to 31 begins at byte 3 × (n − 1), and line n from 40 to 254 at byte 115 + 3 × (n − 40). The seven lines between them have 22 bytes together.
3. **One whole round.** The second round begins 701 bytes after the first and is followed by its own copies without a gap. It is therefore treated as a loop of 767 bytes.
4. **Solution.** The wave is the sum of 767 bytes, each contributing a pulse without pitches above 48 Hz, and a constant height. The line ends are set to 13 and 10. The other bytes are those that make the smallest error (least squares). Samples at the lowest height, 22.5% of the round, are left out, because the wave was cut off there. When they are kept, the error is 9.65 units of a byte in place of 3.59.

| Line | Character | Height alone | Solved, CLEAN 0 | First program, CLEAN 1 | Number in Windows |
| --- | --- | --- | --- | --- | --- |
| 65 | A | 63.8 | 64.9 | 64.9 | 65 |
| 130 | é | 225.0 | 233.4 | 232.9 | 233 |
| 131 | â | 216.4 | 226.2 | 225.8 | 226 |
| 132 | ä | 218.2 | 224.9 | 227.8 | 228 |
| 133 | à | 213.2 | 223.6 | 223.7 | 224 |

The separate program uses a single round, and all lines from 40 to 126 come within 2.5. The [first program](/wiki/file/analysis/clean-left/read2.txt) is more exact because it takes the middle value of 41 rounds. Its values are divided by 1.0058, the volume of the sound found in the same calculation.

</details>

::image analysis/mnat-round7/clean-odd-lines.png | The wave of CLEAN 0 at 100 bytes a second, with the characters of the ten lines that do not follow Microsoft's table place by place in orange

The list is repeated at lower and lower speeds, as two members of the community found in February 2026. Lukidot noticed that the start seems to play again, more slowly. N25_CT13 slowed one section to a quarter of its speed, and it matched the next, silence included, until a small noise in the middle.

| Starts at | Lasts | Bytes a second | Against the one before |
| --- | --- | --- | --- |
| 0.7 s | 0.66 s | 50,000 | The fastest |
| 2.7 s | 2.64 s | 12,500 | 4 times slower |
| 10.6 s | 10.55 s | 3,125 | 4 times slower |
| 42.2 s | 42.2 s | 781 | 4.0013 times slower |
| 168.8 s, in CLEAN 1 only | 169.1 s | 195 | 4.005 times slower |
| 725.4 s in CLEAN 0, 5 and 7; 720.6 s in 2, 3, 4 and 6; 667.8 s in 1 | 329.8 s | 100 | 7.81 times slower than the one at 42.2 s |

::image analysis/diagrams-sound/slower.png | The left channel of CLEAN 0, in which the list comes 43 times in each stretch (43 × 767 = 32,981 bytes)

From 50,000 to 195, each speed is a quarter of the one before, rounded down to a whole number: 3,125 ÷ 4 = 781.25, and 3,125 ÷ 781 = 4.0013. [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|Each stretch was slowed]] and laid over the next; the likeness is 0.88 to 1.00[@13]. For the stretch at 42.2 seconds it is 0.993 at 4.0013 times, and 0.16 or less at 3.95 and 4.05. The pitch falls with the speed, as on a slowed tape, which programs that keep the pitch would not give.

::sound analysis/speed-matches/clean-3rd-then-4th-sped-up-4.mp3 | The stretch at 10.6 seconds, then the one at 42.2 seconds played four times faster
::sound analysis/speed-matches/clean-4th-then-last-sped-up-7.8.mp3 | The stretch at 42.2 seconds, then the last one played 7.8 times faster

The sound viewer shows [the first 100 seconds](/wiki/sound-viewer#series/clean-0&t=0&s=100&f=0-4000). The wave [[dc-offset#rest-at-the-lowest-value|lies mostly low]] because the line ends, 13 and 10, are near the lowest height.

CLEAN 0, 5 and 7 share one soundtrack, bit for bit, and 2, 3, 4 and 6 another, while CLEAN 1 has its own. The three differ in the left channel. Only CLEAN 1 has the stretch at 168.8 seconds. <span id="short-passages"></span>The other seven have a short passage instead, also text, at 200 bytes a second. The words in it [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|were compared with English word lists]]:

- **CLEAN 2, 3, 4 and 6, at 4:45:** a word that is very likely "generation" ([[test-log-files#are-generation-and-hours-in-cleans-left-channel|it misses]] by 0.22 on average, the next word by 1.18[@14]), lines counting from 0 to 9, a colon and a semicolon, about 26 times, then the list of characters, and all of that three times.
- **CLEAN 0, 5 and 7, at 5:58:** a word that is very likely "hours" (it misses by 0.21, the next word by 0.61[@14]; the limit that had been set before the test was narrowly missed) and lines of digits. In the MP4 copy of the 2023 archive [[test-log-sound#is-the-last-letter-of-cleans-opening-word-a-t-and-which-digits-stand-beside-hours|39 of the 41 digits]] of a round are read: 4, 4, 5, 6, 684359, 3, 45, 6, 78, 4, 2, 1, 76, 7, 4, 3, 3, 4, 45, 7, 8 and 7?, then "hours" five times, then 0, 2, 3, 4, 59? and 23[@10]. A question mark stands beside a digit that is open. The 7 of 76 may be an 8. Between 20 and 22 of the 40 neighboring pairs [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|differ by one]], where a random order of the same digits gives 10. mnat published this on December 25, 2026, with a count of 23. What the numbers mean is unknown.

## Other observations

FesterCluck, a member of the community, named CLEAN among the videos that most reliably [[exploits|caused faults on Android phones]].

Mirrors: [0](https://youtu.be/RqJooF8SNL8), [1](https://youtu.be/hgFnQt3hP3k), [2](https://youtu.be/rfQ6McdcQUk), [3](https://youtu.be/j0FDie7dtos), [4](https://youtu.be/43F8Bn8FVJo), [5](https://youtu.be/shiQrJkkxZw), [6](https://youtu.be/T50f21xGrE8), [7](https://youtu.be/6txhBL0f5z0)

<span id="corrections"></span>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The reading procedure, December 26, 2026.** The page gave the steps of [a program of 20 lines](/wiki/file/analysis/clean-page/walk/read_right.py), whose [output](/wiki/file/analysis/clean-page/walk/read_right.txt) is "..-stabilitory...gold", with a wrong second word[@6]. It takes one height for every 147 samples (44,100 ÷ 300) of the first 7.1 seconds of CLEAN 0, from sample 129 on, and the median of each of the 21 places over 90 rounds, from the 243rd height on. In a loop of 21 characters one tone lies among the weakened pitches, with 10 turns in the 21 places (10 × 300 ÷ 21 = 142.9 Hz). A tone of this pitch was added, of the size and phase that make the two runs of three periods as level as possible. The first s, with the height −0.114, thereby rises from 113.4 to 114.5, between 114.3 and 114.5 if the 90 rounds begin elsewhere. The h of "hold" rises only to 103.4 in place of 104, because the tone was estimated from the periods alone.

- **The last loop, December 25, 2026.** The page gave GAP as a possible reading of the loop at the end of the right channel.
- **The opening word, December 25, 2026.** The page left the last letter of GREET open in the WebM copy.
- **Copies, December 25, 2026.** The page counted an MP4 file as a further copy that this project had itself made from the WebM.
- **Times in the right channel, December 25, 2026.** The page gave 0.71, 997.61 and 998.03 seconds without saying that they belong to an MP4 copy. In the WebM copies they are 0.68, 997.57 and 998.00.
- **The opening, December 25, 2026.** The page gave the values 73, 79 and 72 and called the passage unexplained. They came from reading 500 characters a second as 300.
- **"Hold", December 25, 2026.** The page gave the second word as "gold".
- **The left channel, December 24, 2026.** This page said that the pattern is not text.
- **The words, December 2026.** This page said that the right channel holds only two words, in unknown order.
- **The length, December 24, 2026.** The text was given as 298,473 characters. That is the part up to the last "testing"; 596 more follow.

</details>
