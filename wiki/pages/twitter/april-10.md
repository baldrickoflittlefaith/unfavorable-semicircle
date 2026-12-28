---
title: The April 10 series
names: [april 10 twitter series, 10 april]
finds: [.net, clock, random number generator]
family: One letter per clip
families: [brill-family]
tags: [BRILL picture, one pixel per clip, speech, voice says letters or numbers, found by the community, chosen at random, short clips]
summary: "932 clips posted in less than twelve hours, with random-looking numbers for names. They are a first attempt at the series NIL, and fill 930 of the first 949 places of the picture that NIL and BRILL share. The titles are random numbers calculated from the computer's clock, so each reveals when it was drawn."
date: 2016-04-10
count: "932"
held: "all"
group: twitter
state: solved
shows: "Most of the first row of the BRILL picture"
channel: "[[twitter|Twitter]]"
length: 3.134 seconds each
sources: [April_10_twitter_series, "https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl | mnat's list of findings: the records april10_is_the_first_row_of_the_brill_picture and april10_title_numbers_clock_seeded_rng"]
evidence:
  - analysis/mnat-repo/first/clock_titles.py | finds the clock behind the titles
  - analysis/mnat-repo/first/clock_titles.txt | its results, with the wrong settings and the shuffled titles
  - analysis/mnat-repo/first/clock_steps.txt | the same rule tried on the seasons of the first channel
  - analysis/mnat-repo/first/april_cells.py | places every clip in NIL by its letter and by the clock
  - analysis/mnat-repo/first/april_cells.txt | its results
  - analysis/twitter-pages/draw.py | sorts the listed clips by time and compares neighbors
  - analysis/twitter-pages/draw.txt | its results
  - analysis/twitter-pages/april-10-in-order.txt | the characters of the 668 listed clips, in posting order
---
On April 10, 2016, the [[twitter|Twitter account]] posted 932 clips without a series name. Each title is only a number, such as ♐531315. They are proven to be the beginning of the series [[nil|NIL]] under other names, and fill 930 of the first 949 places of the picture that NIL and [[brill|BRILL]] share [@1]. Each clip has one plain color, and the [[unknown-voice|unknown voice]] says one letter or digit, which [[posting-machine#random-numbers|a random number generator selected]]. The small stray dots of the older videos are absent.

::video april-10@531315

Every clip lasts 3.134 seconds, the same as in [[nil|NIL]], which began about an hour and a half after the last known clip.

## The clips are the first row of NIL <span id="order"></span>

::image analysis/mnat-repo/first/april-cells.png | The clips as upright stripes, each in the place that its letter and its title give (top), and the first 1,000 videos of BRILL (middle). The colors were not used for placing, and agree with BRILL. Places without a clip are dark gray. The lowest strip shows the clips with a listed time in blue, and those placed by their letter and title in orange

The community member [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026, with the places 0 to 948. In 2016 Tomas F (tomasfra) had written on Reddit that some numbered tweets seemed to show the structure of BRILL and NIL. This project repeated the result with its own program and two other means, letters and titles:

- **Letters.** In the order of posting, 656 of the 668 clips with a known time say the same characters as NIL, in unbroken runs of 6 to 101. The runs cover places 0 to 948. Between them NIL has places for which no timed clip exists.
- **Colors.** 99.3% of these clips are within 12 levels of 255 of the BRILL video in the same place. Moved by 20 places, 30% are.
- **The clips without a time.** For 264 clips no posting time was known. The clock in the titles (below) and the letters place 263 of them, all between 112 and 383, where the list has its long gap. Of these 98.1% agree in color. With the letters exchanged at random among the clips, the program finds at most 63 in one chain, where the right letters give 251.

One clip, ♐521512, has no place. ♐531315, the first of the day, has the letter of place 0. The next clip has it again, so the program likely started twice.

NIL then began again. It started at 0 under its own name at 17:09 UTC, an hour and a half after the last of these clips. The list of characters is the same, so it existed before the first of these clips was posted ([[posting-machine#nil-list|when it was drawn]]). Why the numbers in the titles were given up is unknown. A number that counts up shows the order, and a random one does not.

The [clip wall](/wiki/clip-wall#april-10&w=100) shows the clips in this order, with the empty places hatched. The [timeline viewer](/wiki/timeline-viewer#2016-04-10T04:00/2016-04-10T16:00&only=april-10) shows each at its time, and names the 263 calculated times as calculated.

::evidence analysis/mnat-repo/first/april-10-cells.tsv | the place, title, character and moment of each of the 930 clips

At 14 places where the transcript of NIL is blank, these clips have the character: [[nil#the-letters|the list]] is on NIL's page.

## The numbers are drawn from the clock <span id="the-numbers"></span>

The titles are proven to be random numbers calculated from the computer's clock, so each reveals when it was drawn [@posting-machine-10]. The calculation is `Random`, a function of [.NET](https://en.wikipedia.org/wiki/.NET), Microsoft's platform for Windows programs. In the .NET Framework it starts from the number of milliseconds since the computer was switched on. The same start always gives the same numbers, of which each title is the first.

mnat published on December 25, 2026, that a generator started from the clock predicts 444 of 446 titles, without naming the generator. This project identified it:

- **Test.** A number from 0 to 999,999 fits about 2,148 of the 2,147,483,647 possible starts. For each title these were compared with its posting time. The one unknown is when the computer's count began. It was found on every second title and tried on the others.
- **Result.** With a window of 4 seconds, 332 of the 334 titles used fit, and 331 of the 334 withheld. The same titles in a random order give 1. The second, third and fourth number of the generator fit at most 8 of the titles used and at most 2 of those withheld.

The numbers thus hold no message. [[posting-machine#random-numbers|How such a generator works]] is explained with NIL's characters, which come from the same one, started once and not anew for each clip. They also show that the program that posted these clips ran on .NET. The titles of the [[original-series|original series]] on YouTube do not come from this rule: neighboring titles share no usual step of the clock, where a pair of neighbors has 945 agreements on April 10 and at most 35 in any season of 100 videos or more. Steps over 200 seconds were not tried.

The list of tweets has two gaps. In the first, from 05:06 to 06:07, the places go on from 73 to 74, so the program stood still for an hour. In the second, from 06:31 to 09:28, it did not: the titles of the clips without a time were drawn in those hours, one every 39 seconds.

::image analysis/twitter-pages/april-10-order.png | The 668 clips with a listed time as narrow stripes, in three orders

The clips use only 52 different colors, and many neighbors are identical. Older pictures arrange them as a square, which is not their true layout:

::image April10square.png | Flat [[composites|composite]] of the clips as a square, which gives level stripes in gray and weak colors. Made by extra, a member of the community

## In 3D

Plotted as [[3d-composites|points in space]], the colors lie mostly along the line of grays, with a few branches:

::cloud clips/april-10 | The colors of the clips as points in space. The first 3D version was made by extra

Members of the community saw this as a first trial of the shapes in [[fend]], [[fond]] and [[breadth]]. The clips are [pixels of a flat picture](#order), which explains their colors without a shape. The community also singled out its [[video-scopes|video scopes]].

## The letters

Each clip was matched to one of the voice's 36 known sounds, cut from [[unknown-voice#why-we-say-it-is-one-recording|one recording of the alphabet]]. Every match scored 0.995 or more, and every other place of the recording at most 0.881 [@2]. J is the commonest with 36 clips and N the rarest with 17. The unevenness of all 36 counts is 31.6, where random picks give about 35.

No text can be read, and none is hidden: the characters are the first 949 of [[nil#the-letters|NIL]], which [[posting-machine#random-numbers|a random number generator selected]]. All 930 clips with a place agree with it.

::evidence transcripts/twitter/april-10.csv | each clip's number, character and match score, by the earlier program, which measures in another way
::evidence tools/transcribe.py | the script that made it

## The list of videos

The clips could be found only one at a time through Twitter's search. The partial list, in the saved community copy linked below, has these properties:

- The times run from 04:16:31 to 15:38:06 UTC, nearly always 38 to 40 seconds apart.
- It has two long gaps, from 05:06 to 06:07 and from 06:31 to 09:28. In the first the program paused, and the second holds clips that the list lacks ([above](#the-numbers)).
- One name, ♐742258, is listed twice, at 13:30 and 15:06.
- Most names have five or six digits. Of the 932, twelve have four.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The order, December 25, 2026.** This page said that the places of 264 clips were unknown and that no row length had been established. The clips are the first 949 places of a row of 1,000.

</details>
