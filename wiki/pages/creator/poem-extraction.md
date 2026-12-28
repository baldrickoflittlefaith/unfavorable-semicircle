---
title: Extracting the poem
order: 9
section: sound
tags: [text in the sound, the poem, found by this project, first published by mnat, method]
summary: "How the text of the poem is recovered from the sound of FEND, FOND and MAX TEND: the program to run, its eight steps, the checks, and the layout of the page that holds the text."
sources: [FEND, FOND]
evidence:
  - analysis/poem-page/read_poem.py | the program described on this page
  - analysis/poem-page/read_poem.txt | what it prints
  - analysis/poem-pages-split/example.py | follows single characters through the program, for the examples
  - analysis/poem-pages-split/example.txt | its output
  - analysis/poem-pages-split/figures.py | draws the smear and the blocks of blanks
  - analysis/poem-page/fresh-reader/one_letter.py | a second program for the eight steps, written from this page, which follows the m of "moon"
  - analysis/poem-page/fresh-reader/one_letter.txt | its output
  - analysis/poem-page/fresh-reader/literal.txt | its output when both pages are measured from one blank and the limits in steps 2 and 6 are left out: the letters come out three places too high
  - analysis/text-pages/score.py | counts the letters it gives as in the corrected text
  - analysis/text-pages/trials.txt | the four versions of the program that were compared
  - analysis/poem-page/read_one.py | a short program for one copy, which takes its scale from the poem's first line. It agrees with the first reading in 563 of 619 characters for FEND 12, 574 for FOND 0 and 565 for MAX TEND
  - analysis/poem-page/read_one.txt | its output for FEND 12
  - analysis/poem-page/facts.py | measures all three copies and compares them
  - analysis/poem-page/facts.txt | its output, with the figures on this page about letters and layout
  - analysis/poem-page/sound_checks.txt | times, levels, frequencies and identical copies
  - analysis/poem-page/one-account/run.txt | the run of the program on December 25, 2026: output, time and memory
  - analysis/poem-page/page_ends.txt | where each page of text begins and ends
  - analysis/poem-page/characters.tsv | every character of the poem, with its place and its value in each copy
  - analysis/poem-page/figures.py | draws the wave, the scale and the page
  - analysis/poem-blocks/pieces.txt | the rule of pieces, its exceptions and rival rules
  - analysis/poem-blocks/coordinator_check.txt | the same rule, counted by a second program
  - analysis/poem-blocks/steps_table.tsv | all 609 steps
  - analysis/poem-scatter/lead_check.txt | the blocks of 235 blanks, and the spaces compared with HOLDOUT's
  - analysis/poem-scatter/tests.txt | the 33 tests of the scattered marks
  - analysis/poem-page/alphabet_shift.py | measures whether the alphabet page is stored three places higher, as the poem page is
  - analysis/poem-page/alphabet_shift.txt | its output for seven alphabet pages
---
The text of [[poem|the poem]] is stored in the sound of the videos [[fend|FEND]], [[fond|FOND]] and [[max-tend|MAX TEND]], in which each character of a text file was used as one height of the sound wave. The method below recovers it from the public video files and assumes no knowledge of sound processing.

One program performs the extraction. It is given no word of the poem, and prints 565 of its 570 letters and punctuation marks as in the corrected text[@poem-1]. The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

## Principle <span id="encoding"></span>

### From character to level

A computer stores text as **bytes**, numbers from 0 to 255. In the common code [ASCII](https://en.wikipedia.org/wiki/ASCII) a space is 32, a is 97, b is 98 and z is 122. A digital sound is also a list of numbers. Each of them, a **sample**, is the height of the wave at one moment. In the simplest format, 8-bit sound, a sample is one byte, and silence is 128. A text file opened as such a sound therefore becomes a wave, in which each character is one height ([[audio-composites#how-a-file-becomes-sound|the conversion of any text can be tried there]]):

> height = (byte − 128) ÷ 128, on a scale from −1 to 1

This page mostly uses the **level**, the same height on the scale of bytes: 128 + 128 × height. If nothing had changed the sound, the level would be the byte itself. The poem was stored [three places higher](#three-places) than this code, a blank as 35 and an a as 100, and saving the video added small errors.

A page of text that is mostly blank gives a wave that rests [[dc-offset|far below the middle]], at the level of a space. The letters stand out as peaks above it. In FEND 12 a blank rests at a height of −0.73, and a to z reach −0.22 to −0.02. A line end is stored as two bytes, 13 and 10, which dip below the resting level.

::image analysis/poem-page/wave.png | The word "square" in FEND 12. The dots are the sampling instants, one hundredth of a second apart. The last two rows give the byte, once the disturbance by neighboring characters has been removed ([step 4](#step-4)) and the scale applied ([step 7](#step-7)), and the character

### The alphabet page and the speed <span id="the-alphabet-page"></span><span id="speed"></span>

[[poem#location-of-the-text|Some of the videos]] contain a second page of text, without any part of the poem. It holds the letters a to z and the digits 1 to 9 and 0, one below the other. The first letter, a, is cut off. The other 35 characters appear as 35 peaks at equal distances of 2.36 seconds, from which three quantities follow:

- **The speed.** A list of 100 values a second cannot produce a pitch above 50 Hz (swings a second), and the sound breaks off just below that, at about 47 Hz. The speed is therefore about 100 characters a second. At exactly 100, each character fills 441 of the 44,100 samples that the videos' sound has in a second.
- **The width of a row.** At this speed the peaks lie 236 characters apart. The measured distance divided by 236 is 440.999 to 441.002 samples in all copies, which confirms both figures.
- **The scale.** The first 25 peaks are read as b to z. This is an assumption, which the blanks and the digits [confirm](#checking-the-result).

::image analysis/fond-page/walk/alphabet.png | The beginning of the alphabet page in FOND. Each peak is one character, slightly higher than the one before, because each byte is one higher

<details class="data" markdown="1"><summary>The test of the reading as b to z, and the letter that is cut off</summary>

A straight line from the heights of the 25 peaks to the numbers of b to z, 98 to 122, puts a blank at 32.5, where 32 is right, and the ten digits within 1.1 of their numbers. If the letters were a to y, every letter of the poem would be one letter off, and [[holdout|HOLDOUT]], a later video that spells the same poem in another way, would disagree.

In the later copies in FOND the sound begins exactly one row before b. There it jumps from silence to about the level of an a and falls, so the page was cut through that letter.

</details>

## Extraction procedure

The program `read_poem.py` performs the whole extraction from the public files. It needs Python 3 with numpy, [ffmpeg](https://ffmpeg.org), and about 2 GB of free memory. In an empty folder:

```
python3 -m venv env
env/bin/python -m pip install numpy
env/bin/python read_poem.py
```

::evidence analysis/poem-page/read_poem.py | the program, with a comment on each step
::evidence analysis/poem-page/read_poem.txt | what it prints

It downloads three copies of the text from the [Internet Archive](https://archive.org/details/unfavorablesemicircle_201912), 53 MB in all: FEND 12, FOND 0 and MAX TEND. It checks each file against the SHA-1, a fingerprint of the file, published there. Files that are already in the folder are not downloaded again. The reading then takes about a minute. The last 19 lines printed are the poem. [[repeat#first-program|Repeating the work]] explains how to install the two programs and run such a file. [[decoding#text-1|Decoding, step by step]] carries out the main steps in the browser, for the first four lines.

The program is given no word of the poem. Its three assumptions are 100 characters a second, rows of 236 characters, and that the first 25 peaks in FOND are the letters b to z. The thresholds in steps 4 and 5 and the costs in step 6 were set by trial while the poem was first being read.

| Step | Input | Output |
| --- | --- | --- |
| [1. Decode](#step-1) | Three video files | The sound as 44,100 levels a second |
| [2. Remove what is not text](#step-2) | The levels | The same sound, only its slow movements |
| [3. Take one height per character](#step-3) | 441 levels for each character | One size for each character |
| [4. Remove the smear](#step-4) | Sizes that disturb one another | A list of marks, each with its own size |
| [5. Lay out the page](#step-5) | The marks | The page, in 513 rows |
| [6. Follow the path](#step-6) | The page | The 610 marks of the poem, in order |
| [7. Find the scale](#step-7) | The size of each mark | The byte of each mark, in each copy |
| [8. Average and write](#step-8) | The bytes from three copies | The text |

A **mark** is any character that is not blank. The steps have the same numbers in the program. Steps 1 to 4 are carried out on each copy by itself, because the copies differ in volume. The page and the path of steps 5 and 6 are taken from FEND 12 and used for all three.

### Step 1. Decode the sound <span id="step-1"></span>

The program ffmpeg turns the compressed sound of the video into samples. FOND has two channels, left and right, and the poem is in the right one, so only this is kept. The other two videos have one channel.

### Step 2. Remove what is not text <span id="step-2"></span>

The wave is split into its pitches, and everything above 50 Hz is removed, because the text cannot produce it. This takes out noise from the compression and, in MAX TEND, the voice that speaks over the first alphabet page. The list is then cut where the sound first falls silent for a whole second, which is the end of the page.

### Step 3. Take one height per character <span id="step-3"></span>

One sample in 441 is kept. The program tries several of the 441 and keeps the one that leaves the least of the wave unexplained in step 4.

The levels are then shifted and stretched so that a blank is 0 and silence is 96, which cancels the different volumes. The result is called the **size** here:

> size = (level − level of a blank) × 96 ÷ (128 − level of a blank)

The level of a blank is the median of all levels, since most of the page is blank. In FEND 12 it is 34.30. The number 96 is the distance from the byte of a blank, 32, to that of silence, 128, so a size is roughly the byte minus 32.

FEND 12 begins with the poem page. It is slid along the other two copies to find the poem page there: at 87.31 s in FOND 0 and 87.35 s in MAX TEND.

### Step 4. Remove the smear <span id="step-4"></span><span id="shape-of-the-wave"></span>

When the text was stretched to 44,100 samples a second, its heights were joined by a smooth curve. A single character thereby became a peak with small ripples on both sides, the [sinc shape](https://en.wikipedia.org/wiki/Sinc_function) that the community member ben's fractals recognized in FEND. The ripples change the heights of neighboring characters by up to 5.6% of the peak. This is called the **smear** here.

::image analysis/poem-pages-split/smear.png | Effect of the smear in FEND 12. The first panel shows the measured shape of one lone character, the second the i of "Hidden" beside a tall symbol, as measured, and the third the same places after step 4

In the picture the i has a size of 83.8 instead of 75.3, because it stands beside a symbol more than twice as tall. On the scale of step 7, 83.8 is byte 113, which is q, and 75.3 is byte 105, which is i.

Most of the page is blank, so the marks can be found one by one. The tallest is noted, its known shape is subtracted, and the next tallest is looked for. When no mark remains, all sizes are corrected again until together they explain the measured wave. All other places are then exactly 0.

<details class="data" markdown="1"><summary>The origin and size of the smear</summary>

A program that raises the sample rate removes everything above half the old rate, here 50 Hz. In these videos the limit is a little lower, about 47.2 Hz, or 94.4% of 50. In FEND 12 the strength falls by 34 dB between 46 and 49 Hz. The missing part has two effects:

- One lone character reaches only about 95% of its height.
- Each character leaves a ripple of about 5% of its height, with alternating sign, on many of its neighbors.

The largest smear comes from the [symbols](#symbols-of-more-than-one-byte), which stand far higher than letters.

</details>

This step improves the reading more than any other. [[test-log-sound#does-mnats-recipe-read-the-poem-as-well-as-this-projects-program|A test]] added the steps one after another, beginning with FEND 5 alone, whose sound is identical to that of FEND 12[@1]:

| Steps carried out | Right, of 570 |
| --- | --- |
| Scale from the alphabet page, smear not removed | 220 |
| Smear removed | 461 |
| Scale refined as well (step 7) | 528 |
| Three copies averaged as well (step 8) | 565 |

### Step 5. Lay out the page <span id="step-5"></span>

The characters are written in rows of 236, as on a sheet of paper. Characters outside ASCII, called **symbols** here, are stored as two or three bytes and take one place. The result is a page of 513 rows with about 121,000 characters, of which 98.5% are blank.

::image analysis/poem-page/steps.png | The steps from the sound to the page. The upper part shows five rows of 2.36 seconds or slightly more, one under the other. The lower part shows all 513 rows, with the poem as the orange line

### Step 6. Follow the path <span id="step-6"></span>

The program looks for the longest chain of marks in which each lies a little below or to the right of the one before. Empty places on the way are allowed at a cost, and are kept as spaces. All chains are compared by calculation, so that no choice is made by eye.

The result is the **path**, the winding column of the poem. It has 610 marks: the 570 letters and punctuation marks, 36 for the 18 line ends, and four other characters that lie on spaces of the poem.

::image analysis/diagrams-words/poem-turn.png | The words "A synchronized system is well" on the page, enlarged. Gray characters are scattered ones, and ? stands for a symbol, printed as � in the text

### Step 7. Find the scale <span id="step-7"></span>

The size is converted to a byte with a straight line, byte = slope × size + offset. A first line is fitted to FOND's marks for b to z, and the other copies are fitted to FOND. For this first line the sizes of b to z are counted from the blanks of the alphabet page itself, which [lie three bytes lower](#three-places) than those of the poem page. Counted from the poem page's blanks, every letter of the poem would come out three places too high, with e for b. The line is then refined on the poem's own marks. Bytes are whole numbers, so the values are rounded, the line is fitted again to the rounded numbers, and so on until nothing changes.

For FOND the first line is 0.9606 × size + 32.46. The refined line for FEND 12 is 0.9685 × size + 32.02. The slope is below 1 because the blanks of the poem page [are stored as 35](#three-places), not 32: they lie 93 below silence, where step 3 assumed 96, and 93 ÷ 96 is 0.969.

<details class="data" markdown="1"><summary>How the scale for the letters was set and checked <span id="fold-the-resting-level-and-volume-of-each-copy-and-a-second-scale"></span></summary>

Silence is at level 128, or height 0. "Swing" is the standard deviation of the height, the typical distance from the average. "Byte" is the line from level to byte after the smear has been removed.

| Copy | Resting height | Resting level | Swing | Byte |
| --- | --- | --- | --- | --- |
| FEND 12 | −0.732 | 34.30 | 0.130 (−17.7 dB) | 0.9930 × (level − 34.30) + 31.94 |
| FOND 0, right | −0.694 | 39.24 | 0.124 (−18.2 dB) | 1.0460 × (level − 39.24) + 32.11 |
| MAX TEND | −0.331 | 85.70 | 0.059 (−24.6 dB) | 2.1971 × (level − 85.70) + 32.04 |

- The lines in the last column are not the lines of the program. They belong to the [[poem#the-text-without-corrections|uncorrected text on the poem's page]] and were fitted on 194 letters in 19 stretches of ordinary words.
- The resting level differs from 32 for two reasons: the blanks of the poem page are stored as 35, and each copy has its own volume. With the volumes that follow from the slopes, a blank stored as 35 would rest at 34.3, 39.1 and 85.7.
- Within each poem page the level stays constant to 0.03 of a byte, so no correction is needed.

::image analysis/poem-page/line.png | Bytes of the poem's 605 one-byte characters against the level measured in FEND 12. The "level" is here the size plus 32, so that a blank is 32, and the line drawn is the one fitted on ordinary words

</details>

### Step 8. Average and write <span id="step-8"></span>

The three values of each mark are averaged, with more weight for the more exact copies. The average is rounded to a whole number, and the character with that number is looked up.

### Example and settings <span id="example-three-letters-through-all-steps"></span>

The s of "square" in FEND 12, for instance, has a level of 115.70 in step 1, a size of 83.39 in step 3 and of 85.74 in step 4, and the byte 115.06 in step 7. The average of the three copies is 114.97, which is rounded to 115, an s.

<details class="data" markdown="1"><summary>Three letters through all steps</summary>

The table follows three letters in FEND 12. Only the last two rows give the average of the three copies. The effect of the smear is largest for the i.

| Step | s of "square" | r of "rock" | i of "Hidden" |
| --- | --- | --- | --- |
| Time in FEND 12 | 47.44 s | 168.73 s | 808.86 s |
| 1 and 2. Level | 115.70 | 117.05 | 116.06 |
| 3. Size | 83.39 | 84.78 | 83.77 |
| 4. Size without smear | 85.74 | 84.28 | 75.31 |
| 5. Row and place, [counted on the padded page](#padding) | 21, 2 | 72, 14 | 341, 153 |
| 6. Number on the path | 16 | 70 | 419 |
| 7. Byte on the first scale | 114.86 | 113.46 | 104.83 |
| 7. Byte on the refined scale | 115.06 | 113.65 | 104.96 |
| 8. Average of three copies | 114.97 | 113.69 | 104.94 |
| 8. Rounded, and its character | 115, s | 114, r | 105, i |

The [[poem#doubtful-characters|table on the poem's page]] gives 113.65 for the r, because it uses the scale fitted on ordinary words.

::evidence analysis/poem-pages-split/example.txt | the values of these letters in all three copies

</details>

<details class="data" markdown="1"><summary>The settings of steps 1 to 8</summary>

1. ffmpeg writes a single channel twice, so one command serves all three files. In doing so it multiplies a single channel by 0.707, which lowers FEND 12 and MAX TEND by 3 decibels. Step 3 cancels this, because it measures every copy from its own blank to silence. The levels given on this page are those of the recordings, without this reduction. Each sample is multiplied by 128, and 128 is added.
2. The filter is a [Fourier transform](https://en.wikipedia.org/wiki/Fourier_transform). It is applied to ten minutes at a time, with one minute more on both sides that is cut off again. Silent means within 8 of 128. The list ends two characters before the last sample that is not silent, so that the edge of the sound is not taken for marks.
3. Each starting sample is tried on the last 5,000 characters: every tenth sample first, then every sample near the best. For each, step 4 finds the marks. The result, counted from 0, is sample 434 of 441 in FEND 12 and FOND 0, and 223 in MAX TEND. Character *n* of FEND 12, counted from 0, is therefore read at (434 + 441 *n*) ÷ 44,100 seconds. The value 96 is the distance between bytes 32 and 128. In sliding, the start is the place where the products of the two sets of heights add up to the most: at character 8,731 of FOND 0 and 8,735 of MAX TEND.
4. The assumed shape of one lone character, *k* places from its center, is 0.944 × sinc(0.944 *k*), for *k* from −100 to 100, tapered at both ends (Kaiser window, 4). Here sinc(*x*) is sin(π*x*) ÷ π*x*.
    - The points furthest from 0, above or below, are noted as marks, and the shape is subtracted at that size. The size is the height divided by the value of the shape at its center. This repeats with smaller and smaller points until none beyond 6 remains.
    - All marks are gone over 40 times, and each is corrected by what its shape still leaves unexplained.
    - With the marks fixed, the 201 values of the shape that best rebuild the wave near them are found by least squares, the method that makes the sum of the squared errors smallest. The first two parts are then repeated with that shape.
5. A size below 118 is one byte. From 118 to 180 it begins a symbol of two bytes, and above that one of three.
6. For each mark in turn, the best chain that ends there is kept. A chain scores 1 for each character, less 0.45 for each place skipped. From one character to the next, the places down and right may add up to ten. A move down may also go left, by fewer places than it goes down, for a further 0.25, which the [exceptions in the layout](#layout-of-the-column) require. Where a move to the right alone and one down are equally good, down is preferred (0.02).
7. FOND's sizes for b to z are found on its first alphabet page alone, with the median of that page subtracted. The other copies are fitted to FOND on the 610 marks of the path. The copies are then averaged and the 569 ordinary characters on the path are rounded, which leaves out line ends and symbols. Each copy is fitted to the rounded numbers with a new line. The third line fitted is the last: 0.9685 × size + 32.02 for FEND 12, 0.9661 × size + 32.18 for FOND 0 and 0.9670 × size + 32.11 for MAX TEND.
8. The weight is 1 divided by the square of each copy's typical distance from the rounded numbers. This gives FEND 12 32%, FOND 0 39% and MAX TEND 29%.

</details>

## Checking the result <span id="checking-the-result-independently"></span>

The program gives 565 of the 570 letters and punctuation marks as in the corrected text. Four of the other five are letters that [[poem#doubtful-characters|another character replaces]] in all three copies. The fifth is the first a of "already", printed as b. It measures 97.501, on the border between a (97) and b (98). The scale of the poem's page, fitted on recognized words, moves it to 97.45.

A second program, written from the description on this page, prints the same 574 characters. For the m of "moon", for instance, the three copies give 109.27, 109.26 and 109.26, where 109 is right.

::evidence analysis/poem-page/fresh-reader/one_letter.txt | the second program's output, with the m of "moon" and the three letters of the example

Two checks use no word of the poem:

- **Known characters.** A blank and the ten digits of the alphabet page are not used in fitting the scale. The blank, for which 32 is right, comes out as 32.5 on the first scale and as 32.0, 32.2 and 32.1 on the refined scales of the three copies. The digits come out 0.3 too low to 1.1 too high on the first scale. This excludes a scale that is wrong by a whole letter.
- **Whole numbers.** The refined values lie close to whole numbers, as bytes should: the typical distance is 0.145, and would be 0.289 for numbers without meaning. The fit itself lowers this distance somewhat. A [[test-log-sound#do-the-letters-of-the-poem-sit-on-whole-bytes-without-any-known-word|measure published by mnat]], which needs no known letter, is highest at exactly the scale used here.

<span id="presence-of-the-poem"></span>The path cannot be explained as a chance alignment. It links 610 marks, and when these are taken out, the longest chain among the remaining, scattered marks has three. [[holdout|HOLDOUT]], a later video that spells [[poem#the-longer-version-in-holdout|the same words]] in noises, without any page or path, excludes chance as well.

<details class="data" markdown="1"><summary>Four versions of the program that were compared</summary>

Three changes to the first version were written down before any was scored, with the rule that the smallest distance from whole numbers decides:

| Version | Distance from a whole number | Letters as corrected |
| --- | --- | --- |
| First scale only | 0.167 | 556 |
| A mark must be in two of the three copies | 0.167 | 556 |
| Refined scale added, plain average | 0.146 | 566 |
| Weighted average added (**used**) | 0.145 | 565 |

The rule chose the last version, although the plain average happens to give one letter more. The requirement of two copies changed nothing and was left out of the program.

::evidence analysis/text-pages/trials.txt | their results

</details>

## Effect of YouTube's compression

YouTube's compression discards detail that is hard to hear. The text is preserved because its wave is very slow and simple. Neighboring bytes, such as those of a and b, differ by 1/128 of full scale. An error over half of this turns a letter into its neighbor in the alphabet, so that "drop" becomes "droq". This happens to 4 to 6% of the letters in a single copy, the four replaced ones not counted. The errors of the copies are only weakly alike, so the average of three is more exact.

<details class="data" markdown="1"><summary>How many errors each copy has, and why the text could still be read <span id="fold-the-errors-of-each-copy-and-the-reasons-for-the-preservation"></span></summary>

| Copy | Median error | Under 0.5 | Under 1 | Largest |
| --- | --- | --- | --- | --- |
| FEND 12 | 0.16 | 95.6% | 100% | 0.73 |
| FOND 0, right | 0.12 | 95.8% | 99.3% | 1.16 |
| MAX TEND | 0.18 | 94.0% | 100% | 0.96 |
| Average of the three | 0.09 | 100% | 100% | 0.48 |

The errors are distances, in bytes, from the byte of the letter in the corrected text, for the 566 letters that nothing has replaced, on the scale fitted on ordinary words. On the program's own scale one letter, the first a of "already", falls on the wrong side of the border. The 100% in the last row follows from this choice of letters, since a letter that rounded to another byte would be listed as a difference. The correlation between the errors of two copies is 0.21 to 0.32.

Pairs that can be confused are therefore neighbors in the code: p and q, n and o, r and s, comma (44) and hyphen (45). In the average of three, seven letters lie within 0.1 of a border, and all fall on the side of the corrected text.

One byte lasts 441 samples, and more than 99.9% of the energy lies below 48 Hz. The rate of the compressed sound (Vorbis) during the poem page is 15.6 kilobits a second in FEND 12 and 13.3 in MAX TEND, where the text itself amounts to 0.8.

</details>

## Page geometry

### Blocks of 235 blanks <span id="blocks-of-235"></span>

The column can be described more simply without rows, as one long string of characters. In that string the poem's characters stand in their normal order, spaces included, and blocks of exactly 235 blanks are pushed in between them.

::image analysis/poem-pages-split/blocks.png | A part of line 9, "system is w", as one string (top) and in rows (bottom). A block of 235 blanks and the next character fill 236 places, which is one row. The next character therefore stands directly below the last

All 609 steps from one character of the poem to the next are 1 or 2 places plus a whole number of these blocks. One place leads to the next character, and two places mean that a space was passed. [[test-log-sound#what-are-the-characters-scattered-around-the-poem|No other block length from 150 to 400 does this]], and the next best explains 81% of the steps[@2]. The width of 236 is then one character and one block, and need not be the width of any page.

The blocks very likely follow a rule of layout. The text is cut into pieces, with a block between any two. A piece is a single character, a run that ends with the next space or the end of the line, or a line end. In the picture above, "s" is a single character and "ystem" with its space is a run. The rule fits 599 of the 609 steps, whereas at least 107 steps break it in each of 200 trials with shuffled block counts[@3]. It was found by looking at the steps and not predicted. No rule was found for where a run begins. [[test-log-sound#by-which-rule-do-blocks-of-blanks-stand-between-the-poems-characters|The test log]] has the controls and the search for a second text.

<details class="data" markdown="1"><summary>The six kinds of step, and one line cut into its pieces</summary>

| Distance in the string | Consists of | On the page | Steps |
| --- | --- | --- | --- |
| 1 | The next character | One place right | 162 |
| 236 | One block and the next character | One down | 331 |
| 2 | A space and the next character | Two right | 2 |
| 237 | One block, a space and the next character | One down, one right | 56 |
| 472 | Two blocks, a space and the next character | Two down | 52 |
| 471, 706, 941 or 942 | Two to four blocks, with or without a space | Down and to the left | 6 |

Six of the 599 steps that fit have one to three blocks more than the rule gives. They are counted as fitting, because a block does stand between the pieces. Of the 508 pieces, 478 stand where either a single character or a run is possible, and 56 of these are runs. A constant chance is compatible with that.

Ordinary editing can give this layout, for example a cursor that puts in a block after each move by one character or by one word, but [[test-log-sound#does-an-ordinary-way-of-editing-give-the-blocks-of-blanks-in-the-poem|a comparison of editors]] could not name the method.

::image analysis/poem-blocks/pieces.png | Line 9 of the poem, one piece in each row, in which white pieces are single characters and orange ones run to the next space. The bars show how many of the 609 steps break this rule and two others

</details>

### Layout of the column

Inside a word each letter is either one place below the previous letter or one place to its right, with one exception, in "been". Once a word has turned right it does not turn down again: none of the 133 words does. The [picture in step 6](#step-6) shows two words that turn. When the same steps are placed at random, about 52 words do.

The layout fits a person placing letters down the page who sometimes finishes a word in the ordinary way, and equally well a program with that rule. The two explanations cannot be told apart from the page.

<details class="data" markdown="1"><summary>How the steps, words and gaps were counted <span id="fold-the-counts-of-steps-words-and-gaps-the-six-exceptions-and-th"></span></summary>

There are 437 steps inside words: 300 down, 136 right and one exception, in "been".

| Shape of the word | Words |
| --- | --- |
| All down | 78 |
| Down, then right to the end | 20 |
| All right | 24 |
| One letter | 11 |
| Right, then down again | 0 |

Examples of the second shape are "synchr/onized", "murk/iness" and "agg/regate", where / marks the turn. When the 136 right steps are placed at random among the 437, the lowest number of words that turn back in 10,000 tries is 37.

The empty place for the space between two words follows the same two moves. Of the 114 gaps between words of the same line, 58 are one place down and one right, 52 are two down, 2 are two right, and 2 belong to the exceptions below. The [table of distances](#blocks-of-235) has slightly different numbers, because it counts steps between marks. It includes the spaces before two line ends, and leaves out four gaps in which another character lies on the space. After a word that ended to the right, 27 of 30 gaps are one down and one right.

On the padded page the poem begins at the first place of row 2 and ends at place 212 of row 512. Its furthest place is 213 of 236.

Ten steps break the rule of pieces, and in five of them a line end is joined to the first letter of the next line. The six steps with additional blocks, which carry the column one or two places to the left for an unknown reason, are before the line ends of lines 7 and 18, between the line end of line 18 and the first letter of line 19, in "storm becomes" and "future has", and inside "been".

The missing character at the starting point has two explanations. Either a blank was lost from the start of the file, or the writer, a person or a program, put 235 blanks before each letter that goes down, the first one included. Both predict the same page. There is no sign of a missing letter, since the text begins with a capital "By".

::evidence analysis/poem-page/facts.txt | every count in this section

</details>

### Scattered marks <span id="symbols-of-more-than-one-byte"></span>

Of the 1,147 marks that do not belong to the poem, 477 are single bytes. The other 670 are **symbols**, characters outside ASCII, which are stored as two or three high bytes. Five more symbols lie on the path, which makes 675. [[test-log-sound#what-are-the-characters-scattered-around-the-poem|In 33 tests]] they behave like random filling, as if about one character in 105 of the finished page, blank or letter, had been replaced. They hold no words, no copy of the poem and no trace of HOLDOUT's extra words. Some characters are more frequent than chance allows, for an unknown reason.

<span id="three-places"></span>Computers keep all characters in one numbered table, [Unicode](https://en.wikipedia.org/wiki/Unicode). On the poem page every character, blanks and letters included, is very likely stored three places higher in that table than is meant[@4], a blank as 35 instead of 32, and an a as 100 instead of 97. The letters are read correctly all the same, because sizes are counted from the blank, which is moved as well. The alphabet page is not moved.

This is the cipher of [[google-plus#1-the-way-back-14-march-2016|the Google+ post]] of March 14, 2016. The post and a tweet of the same week use the same signs, with similar preferences. The page and the post were therefore very likely made with the same tool. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published the origin of the symbols](https://github.com/MaheshNat/unfavorable-semicircle) on December 24, 2026. Whether the choice of the signs carries a text is unknown.

<details class="data" markdown="1"><summary>The evidence for the shift by three places</summary>

- Moved three places back, [[test-log-sound#are-the-symbols-on-the-poems-page-in-the-cipher-of-the-google-post|674 of the 675 symbols]] become signs of Windows-1252, the character set of Western versions of Windows. Moved by any other number from 0 to 8, only 86 to 91% do.
- Silence is always the byte 128. On the scale on which the poem's letters are right it reads 125, so each letter is stored as its byte plus three.

The alphabet page is not moved: on the scale of its own letters silence reads 127.8 to 128.0 on all seven alphabet pages measured, in FEND 2, FOND 0 and MAX TEND.

::image analysis/poem-page/one-account/shifts.png | Share of the symbols that become signs of Windows-1252, for each number of places moved back

::evidence analysis/poem-page/alphabet_shift.txt | silence and blanks on the scale of each alphabet page

</details>

<details class="data" markdown="1"><summary>How the page was laid out, and what is missing from it <span id="fold-what-the-scattered-marks-are-the-size-of-the-page-and-its-mi"></span></summary>

The [[poem#whole-page|poem's page]] shows every character of the page, as a picture and as a text file. The squares in both are replaced signs, named in the table below.

- **The 610 marks of the path** are 605 single bytes and five symbols.
- **The 477 scattered single bytes** are 195 lower-case letters, 75 digits, one capital and 206 others. Two more, at the very start, are the edge of the sound. Another 24 marks are too faint for the program.
- Each symbol begins with a byte near 192 or near 223, which is followed by one or two more high bytes. This is the pattern of **[UTF-8](https://en.wikipedia.org/wiki/UTF-8)**, the usual code for characters outside ASCII. The page has 605 symbols of two bytes and 70 of three, those on the path included, and no high byte is left over. In true UTF-8 the first byte would be 194 or more, and 226 for many three-byte symbols. The measured averages are 191.8 and 222.8. Both are three too low, because the scale takes the stored blank, 35, for 32 ([above](#three-places)).
- **Distances in bytes.** From one letter to the one below it there are 236 to 243 bytes, because of the symbols between.
- **No stored rows.** The only line ends on the page are the 18 between the poem's lines, inside the column. None marks the end of a row. The rows are the way the text falls when written 236 to a line.
- The saved poem page has 121,786 bytes, which make 121,041 characters, or 512.9 rows. In all, 1,757 places are not blank, and two at the edge of the sound are doubtful.
- In FEND's saved sound 234 characters stand before the first letter, B. All but one are blank. One more was likely cut off at the start, as the letter a is from the alphabet page. FOND supports this: counted from the end of the alphabet page before it, B has 235 characters in front of it, and the poem page is 121,787 bytes long, one more than in FEND. Every later letter that lies below the last also has 235 characters between them.
- <span id="padding"></span>To these 235 characters this project adds one blank, for display only, which changes no letter. Without it the B stands in the last place of row 1 and the column continues at the left edge from "square". With it the B stands in the first place of row 2, and the column never crosses the edge. All rows and places on this page are counted from 1 on the padded page. The list of step 3 begins with the second of the 234 characters, because the first stands at the very edge of the sound. Character *n* of the page of step 5, counted from 0, therefore has the place *n* + 3 on the padded page: divided by 236, it gives the row less 1, and the remainder is the place less 1.

::data analysis/mnat-round2/links/cipher-signs.tsv | The 675 symbols, with their place on the page and the sign three places back
::evidence analysis/poem-page/page_ends.txt | where each page begins and ends

</details>

## Open questions <span id="what-is-unknown"></span>

- The reason why characters were scattered over the page, and the rule by which the signs were chosen.
- The reason for the blocks of 235 blanks between the pieces, and for the place at which a run begins. Whether the blocks were put in by moving a cursor, by typing and pasting, or by a program [[test-log-sound#does-an-ordinary-way-of-editing-give-the-blocks-of-blanks-in-the-poem|cannot be told]]. [[test-log-sound#by-which-rule-do-blocks-of-blanks-stand-between-the-poems-characters|No second text was found]] in the pattern of the blocks when it was read as ASCII, Baudot, Morse or letters by number. A cipher, or a text of about ten letters or fewer, is not excluded.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- The letters a to z were said to lie at heights from −0.24 to −0.05. This holds for a text stored without a shift. On the poem page they are stored three places higher, and lie at −0.22 to −0.02 in FEND 12.
- The digits of the alphabet page are at most 1.1 too high on the first scale, not 1.3. The largest is the digit 3, printed as 52.1 where 51 is right.
- Removed characters were named as a possible cause of the six places where the column moves left. The distances there are exact multiples of 235 plus one or two characters, as everywhere else, so the additional blocks describe them.
- The rule of pieces was given as one block between any two pieces, fitting 599 of 609 steps. In six of these 599 steps there are one to three blocks more than the rule gives.
- The cause of the resting level was given as unknown. The blanks of the poem page are stored as 35, not 32, and the volume of each copy accounts for the rest.

</details>
