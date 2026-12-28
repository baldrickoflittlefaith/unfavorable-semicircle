---
title: Timeline viewer
tags: [dates, interactive]
order: 5
section: series
wide: true
summary: "Every known upload placed by time, from years down to seconds. Any stretch can be linked, and the videos held by this project open from their marks."
sources: [Timeline]
evidence:
  - viewer/timeline.py | collects the uploads and their times, and says where each time comes from
  - analysis/timeline-tools/counts.txt | how many uploads each source dates
  - analysis/original-series/upload_times.txt | the times of saved files against the community's database
  - analysis/original-series/database_zone.txt | that database's times are UTC
---

Each row is one channel or account, and each color one series. A bar counts the videos of one stretch of time. Closer in, each video is a square that can be opened. All times are [[timeline#time-zones-and-corrections|UTC]].

::timeline

## Marks

- **Rows.** A row shrinks to a line when its account has nothing in the stretch on show.
- **Squares.** When a row has few videos in each step of time, each video is one square, stacked above its time. A full square stands for a video held by this project, and an outline for one that is not. A dark point in the square means that its time was calculated from its title and not recorded.
- **Bars.** When there are too many for squares, each bar counts the videos of a round length of time, from one second to 112 days, counted in UTC. Its height grows with the logarithm of the number. The end of the row gives the number in the highest bar. The colors show the share of each series, and paler parts are numbers not held.
- **Events.** The three lines of short marks above the rows are the dated events of the [[timeline|written timeline]]: full marks for the accounts, gray outlines for the community and the press, and blue outlines for this project. Five events are named and drawn in orange: the first pause, the suspension of the first channel, the closing of the accounts in 2017, the list of real accounts in 2019 and the [[answers|2022 answers]].
- **Pauses.** A stretch of 14 days or more between two known uploads in a row is labeled with its length.

The table under the drawing counts the videos of the stretch shown. "Most in one hour" is the largest number within any 60 minutes, and uses only videos whose time is known. "Longest pause" is the longest time between two marks in a row, and includes marks spaced evenly for want of a time.

## Example views

- [The first burst, April 2015](/wiki/timeline-viewer#2015-04-04/2015-04-24)
- [August 10, 2015: four OR videos, then the start of season 15](/wiki/timeline-viewer#2015-08-10T17:50/2015-08-10T18:20)
- [The last hours of the first channel, February 25, 2016](/wiki/timeline-viewer#2016-02-25T14:30/2016-02-26T05:00)
- [Two minutes of season 4, with nine videos](/wiki/timeline-viewer#2015-04-08T17:50/2015-04-08T17:52)
- [April 10, 2016, from 06:20 to 09:40, where most times are calculated](/wiki/timeline-viewer#2016-04-10T06:20/2016-04-10T09:40&only=april-10)
- [DEPTH and its pause of four months](/wiki/timeline-viewer#2016-06-10/2016-12-01&only=depth,harvest)

## Controls

| Control | Effect |
| --- | --- |
| + and −, two fingers, Ctrl or ⌘ with the wheel | Zoom, from 12 years to 20 seconds. After a press on the drawing, the wheel alone zooms too |
| Drag, Shift and wheel, ◀ and ▶ | Move in time |
| The strip under the rows | Shows the whole period. The orange frame is the part on show, and pressing elsewhere moves it |
| Press a square | Gives the title, the time, the source of the time and links to the video |
| Press a bar | Zooms in on it |
| Press a mark above the rows | Gives the text from the written timeline |
| Press a date in the list of events | Moves to that date and marks the event |
| Choose series | Limits the drawing, the numbers and the saved list to the checked channels or series. Pressing a name moves to it |
| Title, number or date | Finds a video, such as "BRILL 40220" or "980708", or a date, such as "2016-02-25" or "2016-02-25 15:49" |

With the drawing selected, the arrow keys move, + and − zoom, and 0 shows all twelve years, whereas the opening view ends in January 2020. Enter selects the video nearest the middle, Shift with an arrow key selects the one before or after it, and Escape closes it. The address of the page records the view, and the Back button of the browser returns to the view before a jump.

## Sources of the times

The viewer holds 189,400 numbers in 113 series, on accepted and disputed accounts together, including numbers never posted. Of these, 100,581 are held as separate videos: the 100,246 short clips of the [[clip-wall|wall of clips]] and 335 longer videos. Clips that survive only joined in one video, such as 6,621 of [[depth|DEPTH]], count as not held here, but as held on the other pages. [[channels#totals|One table]] divides the numbers into videos that were online, held and lost, for each account. Each has one of these sources:

| Source | Numbers | Precision |
| --- | --- | --- |
| The community's two old video databases, saved in 2016 | 49,520 | One second |
| The time stored with the saved file (BRILL) | 28,715 | Usually a few seconds |
| The number of a tweet, which contains the time it was sent | 26,695 | One second here |
| The name of the saved file (POINT only) | 3,250 | One second |
| YouTube itself, asked in December 2026 (third channel) | 17 | One second |
| Notes by the community | 7 | About a minute |
| A date only | 24 | One day |
| None: spaced evenly between the known times around it | 80,909 | From seconds to weeks |
| Calculated from the title, not recorded ([[april-10#the-numbers|April 10, 2016]] only) | 263 | About 3 seconds |

For the numbered series of the first channel, 48,259 videos have both a file time and a database time. The file is usually one to eight seconds earlier. In 322 cases the two differ by more than ten minutes, so the viewer uses the database for all of them. This also corrects three videos of season 10 (♐925040, ♐638378 and ♐248752), whose files say June 10, 2015: they were uploaded on May 29.

## Limits

- **Missing numbers are not all lost videos.** An outline marks a number of which no separate copy is held. Some of these numbers were posted and lost, such as BRILL 29274 to 40220, and others were [[posting-machine|failed uploads]] that nobody ever saw.
- **Hatching marks stretches without exact times.** The marks there are spaced evenly in order of number. Any pauses or bursts inside a hatched stretch are therefore invisible. The longest is NIL 6424 to 26518, between April 15 and May 2, 2016. For [[lee|LEE]], numbers were also posted out of order, so its times up to March 21 are only approximate.
- **Dates without a time may be United States dates.** Such a video lies between 00:00 UTC on that date and 08:00 UTC on the next. This applies to most of the second channel after May 21, 2016.
- **263 times are calculated.** Of the 932 clips of [[april-10|April 10, 2016]], 668 have a time in the old database. For 263 others the viewer uses the moment calculated from the title and marks the square with a dark point. For 664 clips that have both, the two differ by less than 3 seconds. No time is known for ♐521512, whose mark stands in the middle of the day; the hatching there is due to this one clip.
- The copies and tributes by other people are not included.
