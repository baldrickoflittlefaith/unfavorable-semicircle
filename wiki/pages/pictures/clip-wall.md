---
title: Wall of clips
names: [clips, short clips]
also: {pictures: }
tags: [one pixel per clip, interactive]
order: 4
section: series
wide: true
summary: "Every short clip held by this project as a separate file, 100,246 in all, as one square each in rows of any width. Pressing a square plays the clip."
evidence:
  - viewer/timeline.py | puts the clips in order with their colors and marks the missing numbers
  - viewer/wall.py | adds times, YouTube addresses, dots, the straightened order and the lost BRILL frames
  - analysis/lost-frames/recover.txt | the test of the lost frames against 200 saved videos
  - analysis/original-series/parts.tsv | the seasons and the row length of each
  - tools/clip_thumbs.py | makes the small picture of each clip
---

Unfavorable Semicircle posted many series of clips that last a few seconds each and are filled with one main color. On this wall one square is one clip, in that color. In the order of posting or of number, some series form a picture, a [[composites|composite]].

The wall opens on [[season-17|season 17]] of the original series, 95 clips to a row: dark shapes on pale blue. With another number of clips in a row the picture slants or breaks up.

::wall

## Example views

- [Everything, 100 to a row](/wiki/clip-wall#all&w=100), one series below another
- [Season 4 of the original series, 68 to a row](/wiki/clip-wall#season-4&w=68), the width as posted. With the missing videos [[missing-videos#new-alignment|the row is longer]]
- [The same season at 69, where the picture slants](/wiki/clip-wall#season-4&w=69)
- [Season 16, 100 to a row](/wiki/clip-wall#season-16&w=100)
- [BRILL, 1,000 to a row](/wiki/clip-wall#brill&w=1000&cell=2), with the numbers lost in 2016 at the bottom, and [the same with the lost clips' colors taken from longer videos](/wiki/clip-wall#brill&w=1000&made=1)
- [Season 17, the clips that say 7](/wiki/clip-wall#season-17&w=95&says=7)
- [MUL, 64 to a row](/wiki/clip-wall#mul&w=64)
- [April 10, 2016, in the order of its picture, 100 to a row](/wiki/clip-wall#april-10&w=100), and [the same clips by title](/wiki/clip-wall#april-10&w=100&order=title)
- [Season 23, 10 to a row](/wiki/clip-wall#season-23&w=10&cell=25), with the clips' own pictures

## Controls

| Control | Effect |
| --- | --- |
| Show | One series, one season, or everything |
| Order | The original series: as posted, by number, or [straightened](#straightened) for seasons 4, 5, 7, 16 and 17. BRILL and Twitter: by number or by time of posting. [[april-10|April 10, 2016]]: as posted, which is also the order of the picture, by number, or by time |
| Clips in a row | The width of the picture. The line below says how the width is known, and a button returns to it |
| + and − | The size of a square, up to 50 pixels. Two fingers do the same on a touch screen. From 12 pixels up, each square shows a small picture from the clip instead of one color |
| Fit | The largest size at which a whole row fits |
| Fill the window | The wall takes the whole window. Escape returns |
| Space for missing numbers | Under the same line. Untick to close the gaps |
| Show lost BRILL clips from longer videos | Fills numbers not held with [colors and dots from other videos](#lost-clips) |
| Characters on the squares | Under the same line. Writes the spoken character on each square of 16 pixels or more. Gray characters are [calculated](#calculated-characters) |
| Find | A number such as 551530, a title such as BRILL 12345, or a YouTube address or its 11 characters. Numbers of the original series can occur more than once. Lost videos are found where their address is known |
| Highlight | Under "Highlight clips, and other options". Darkens the clips that do not match by character, number of dots or color. The buttons ◀ and ▶ go through the matches |
| Press a square | Plays the clip and gives its time, sound, color, dots and YouTube address |
| Save as PNG | The whole series as shown, without marks |

With the wall selected, the arrow keys choose a clip, Enter plays it, and Escape closes it. The address of the page records the view.

## Sources and order

- **Original series.** The colors are those measured by the community for each video. The order within a season is that of posting, as in the composites on [[original-series|its page]]. The three hatched squares, one each in seasons 4, 7 and 22, are videos listed in the community's old database that nobody saved.
- **BRILL and the Twitter series.** The order is by number, and hatched squares are numbers not held. The color is the average measured for the composites.
- **Calculated characters.** <span id="calculated-characters"></span>In [[el|EL]], [[ria|RIA]], [[lee|LEE]], [[nil|NIL]], [[point|POINT]] and the April 10 series a [[posting-machine#random-numbers|random number generator]] selected the spoken character of every clip, and its results can be calculated. A hatched square therefore shows its calculated character when it is pointed at or pressed. This does not mean that the clip was ever online. At 155 numbers of EL and RIA the generator gives a sound file of unknown content. An example is [NIL 100](/wiki/clip-wall#nil&w=1000&at=100).
- **Lost clips.** <span id="lost-clips"></span>The first channel was closed on February 25, 2016, and no copy is known of most BRILL videos from 29274 on. The long video [[brill-49999|BRILL 49999]] shows the frames of 8,643 of the 10,947 numbers from 29274 to 40220, one after another, and this project has put them together again. Of the 116 numbers missing before 29274 it gives 76, and [[n-brill|N* BRILL]] the 18 below 5000. [[brine|BRINE]] gives the color alone of 1,254. The squares are hatched, or have an orange corner when large, because they are not copies of the clips. In a test on 200 saved videos, 99.5% of the colors were within 8 of 256 levels, 59% of the dots were found, and 9% of the dots given were false. Two of the three criteria set before that test were not met: 70% of the dots were to be found, and 95% of the colors were to lie within 4 levels, where 88% did. The criterion for false dots, at most 15%, was met. The frames are therefore incomplete, and a missing dot means nothing. The sound is not recovered. Numbers 40221 to 49998, never posted singly, are not on the wall.
- **Straightened order.** <span id="straightened"></span>Videos missing from a season bend its picture. A program moved the clips and left places empty so that the rows fit together ([[original-series-seasons#straightened|method and tests]]). The places are estimates. Season 4 failed the stricter test, and season 16 is undecided.
- **Times.** The time comes with its source, which for most first-channel clips is the community's database or the saved file. Many Twitter clips have no recorded time, and theirs is estimated from their neighbors.
- **Dots.** They are counted for BRILL and the original series. In the original series a clip has one dark dot at most, and none is found where the clip is black.
- **[[fmi|FMI]], BRILL 37067 and BRILL 50000 to 50099.** No composite colors exist, so the color is the average of the clip's small picture.
- **[[april-10|April 10, 2016]].** Its numbers are random and give no order. The clips therefore lie [[april-10#order|as they were posted]], which is also their order in the picture of [[nil|NIL]]. Hatched squares are the 19 places from 0 to 948 for which no clip is known. The last two squares are ♐521512 and ♐531315, which have no place of their own. In the picture all 949 places lie in one row of 1,000, so rows of 100 cut it into pieces. 

## Limits

- One color stands for a clip. The dots, lines and movement inside it are lost until the square is large enough to show its small picture, taken half a second into the clip.
- Most row lengths for the seasons are estimates. [[original-series|The original series]] says which were measured. For FMI and BRILL 50000 on, the starting width is only the nearest square.
- [[depth|DEPTH]] is not included, because its clips survive only joined together. The longer videos are in the [[composite-gallery|gallery]].
