---
title: All series compared
tags: [tables and lists, interactive]
order: 7
section: series
wide: true
summary: "The most technical of three lists: every series and every single long video in 107 rows, with what has been measured of each, such as size, speed, source, dots and sound. The text above the table states what the comparison shows. What each video shows is in [[series|Every series at a glance]]."
evidence:
  - analysis/compared-page/series.csv | the table as data
  - analysis/compared-page/make.py | makes the table; its first lines say where each column comes from
  - analysis/compared-page/facts.tsv | the facts read from the pages by hand, with the pages they were read from
  - analysis/compared-page/check.txt | 102 rows compared with the saved files
  - analysis/compared-page/count.txt | every count in this article, printed by count.py
  - analysis/compared-page/short_sound.tsv | the pitch of the short clips' sound, up to 12 clips a series
---
Each video or series of Unfavorable Semicircle has a page of its own on this wiki. The [table below](#the-table) puts them side by side: 107 rows, posted from April 2015 to January 2020. The [[original-series|unnamed videos of the first channel]] are divided into their 26 parts, called seasons, because the seasons differ from one another. The seasons are numbered 1 to 25, and season 7 consists of two runs, 7a and 7b.

Two other tables cover the same videos. [[series|Every series at a glance]] is shorter, and says what each one shows and how far it is recovered. [[coverage|What was tried on what]] gives what was tested on each.

Three groups of accounts are kept apart throughout:

- **Accepted**, 87 rows, 26 of them seasons: the first and second channels, Stabilitory Newing, and the first Twitter account.
- **OT**, two rows: [[loyal|LOYAL]] and [[cullet|CULLET]]. They were posted on [[ot-channel|a channel]] that the community took for a copy until the list of real accounts of March 2019 named it.
- **Disputed**, 18 rows: the second Twitter account and the [[third-channel|third channel]], which are not on that list.

The comparison has three main results:

- Series of short clips came first, in 2015. Longer videos with one color to a frame followed, then shapes in space, and last text in colors, which is known only from the disputed third channel.
- Nearly all frames that hold a single color are 50 × 50 pixels.
- Accepted and disputed accounts share these habits, but differ in the stray dots and in the speed at which the videos were made. The table does not show whether they have the same maker.

<span id="contents-counted"></span>The contents of the frames are proven or likely for 61 of the 107 rows. Of these, 46 are pictures (FOND and HARVEST, which also hold a shape, among them), ten are 3D models, one is a flat sheet, one is a set of slices through a solid, and three are texts in colors, all on disputed accounts. The four rows whose contents are only possible are pictures in seasons 4, 9, 15 and 16 of the [[original-series#pictures-from-the-colours|original series]].

## The table

- **Sorting:** a press on a heading sorts the table, and a second press reverses the order.
- **Filtering:** the button "Filters" shows or hides a box under each heading, which filters that column. A column of numbers accepts `>100`, `<100`, `100-200` or a time such as `>1:00:00`.
- **Columns:** the boxes under "Columns" add or remove groups of columns. Their [meanings](#what-the-columns-mean) are listed below.
- **One video:** the button "Details" opens everything measured of one video as a card.
- **Keeping a view:** the address of the page records the choice, so that a view can be linked to. "Save as TSV" writes the rows and columns shown to a file for a spreadsheet. The [whole table](/files/analysis/compared-page/series.csv) is a file too.

::compared analysis/compared-page/table.html

## How to read the results

The patterns described here were noticed in the finished table and have not been tested. A table of 107 rows and some thirty columns contains patterns by chance alone, and no odds are given for these. Three further limits apply:

- The rows are not independent. The 26 seasons come from one channel within ten months and are much alike, so counts that they would dominate are also given without them.
- An empty cell means "not measured", and not "absent". The words "none found" mean that the property was looked for. A property that is easily seen therefore appears more common than one that is hard to measure.
- Date and account cannot be separated. Every disputed row is later than every accepted one, so a difference between the two groups may equally be a change with time.

## Methods by date

::image analysis/compared-page/methods.png | Each mark is one row of the table, at the date it was first posted. The number in parentheses is the number of rows. Marks that fall close together overlap

| First posted | Rows | Source is a picture | Points or faces in space | Text | Source unknown | Usual voice | Series of short clips |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | 26 | 9 | 0 | 0 | 17 | 19 | 23 |
| 2016 | 48 | 26 | 5 | 0 | 17 | 15 | 11 |
| 2017 | 21 | 9 | 4 | 0 | 6 | 1 | 1 |
| 2018 | 10 | 5 | 0 | 3 | 1 | 1 | 0 |
| 2019 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2020 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

The kinds of source that are not in this table are one [[moth|color chart]] and one set of [[hull|pictures that can be stacked as slices]], both of 2017. The source of [[zoro|ZORO]], of which no copy is held, is not entered.

- Short clips came first. In 2015, 23 of 26 rows are series of clips of about four seconds, one color to a clip. The last series of short clips, [[point|POINT]], began in January 2017 and has 44 colors to a clip. From 2016 on, most rows are longer videos with one color to a frame.
- Points and faces in space come later than pictures. The first is [[fend|FEND]], of May 26, 2016, and none of 2015 is known. The alternative explanation is that some were missed, since 17 of the 26 rows of 2015 have no known source.
- Text in the colors is known from six rows, all on the disputed third channel and all posted between December 31, 2017, and May 26, 2018. In [three](/wiki/compared?source=text#the-table), [[neo|NEO]], [[azo|AZO]] and [[diff|DIFF]], the whole video is text. In [the other three](/wiki/compared?layer=words%20in%20the%20corner#the-table), [[port|PORT]], [[run|RUN]] and [[node|NODE]], a few words are written as black and white marks in the corner of a picture.
- Text in the sound is known from [ten rows](/wiki/compared?sound=text#the-table), from February 2016 to September 2017, and from no disputed row. In seven of them, the first of which is [[quot|QUOT]], [[text-in-sound|a text file is played as sound]]. [[crimp|CRIMP]] spells a word with pulses, and [[holdout|HOLDOUT]] and [[reset-strange-yd|RESET STRANGE YD]] spell a poem with noises. The static of [[cab|CAB]] and [[mul|MUL]], which [[sequence|spells bytes]], is counted as static and not as text.

## Properties that go together

The size of the frame goes with its contents. All 82 measured rows whose frames hold one color, or bars of color, have frames of 50 × 50 pixels [@1]. Of the 22 measured rows whose frames hold [a pattern](/wiki/compared?frame=pattern#the-table) or [a still picture](/wiki/compared?frame=still#the-table), only nine do. The other 13 are 16 × 16, 32 × 32, 52 × 52, 100 × 100 or 128 × 128, and the last of them was posted on September 23, 2016. After that date every measured video is 50 × 50, disputed ones included.

The contents of the frame also go with the knowledge of the source. A source is known or likely for 64 of the 83 rows with one color, four colors or bars to a frame, and for one of the 23 with a pattern or a still picture. This describes the methods of investigation as much as the videos. A sequence of single colors can be laid out in rows or in space and recognized, and no comparable method has been found for patterns. The patterned videos are also short: their pictures last from 3.3 seconds to 4 minutes and 31 seconds.

The voice goes with the short clips. The [[unknown-voice|usual voice]], a male voice that says one letter or digit in most of the clips, is in 26 of the 35 series of short clips. Without the seasons the count is seven of nine; the other two, [[cab|CAB]] and [[mul|MUL]], have static that spells out bytes in its place. Elsewhere the voice is in ten of 72 rows. The alternative explanation is the date: the voice and the clips both belong mainly to 2015 and early 2016, so the change to long videos and the change of sound may be two separate changes.

The order of sending depends on the kind of source. In every row whose source is a picture and whose order is known, the pixels were sent in rows. Three-dimensional shapes were sent as the corners of [faces](/wiki/compared?source=3D%20faces#the-table) in ten rows. The orders differ: box by box in most of [[fend|FEND]], after three charts in rows, and in [[dual|DUAL]], [[point|POINT]], [[slim|SLIM]], [[locus|LOCUS]] and its copy [[root|ROOT]]; one turned edge after another in [[breadth|BREADTH]]; in rows of small faces in [[stem|STEM]] and [[cullet|CULLET]]. [[diagonal|DIAGONAL]] [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|runs over its surface twice]] in one order, and the tool is not known. The first half of this is partly circular, since a picture is recognized by laying its pixels in rows. A picture sent in another order would be listed under "unknown".

Many pictures are square. Of the 23 pictures whose width and height are both proven, 13 are square. [[lock|LOCK]] and [[relock|RELOCK]] are not among them, because their exact size of 250 × 250 is [[lock#from-frames-to-picture|very likely and not proven]]. The likely sizes are left out, because some of them were preferred for being square.

## Habits found in every group

- Frames of 50 × 50 pixels: 73 of the 86 measured accepted rows, both OT rows, and all 16 measured disputed rows.
- One color to a frame, laid out in rows: 34 accepted rows (11 of them seasons), one OT row and 11 disputed rows have a picture as their source and send it this way. For four of the seasons (4, 9, 15 and 16) the picture is only possible: [[original-series#pictures-from-the-colours|their rows repeat or may repeat]], but no straightened picture is confirmed. The exceptions are the bars of Stabilitory Newing and the four colors of [[depth|DEPTH]].

These habits do not show that the accounts have one maker. The size of the frame and the single colors can be seen by anyone who opens a video, and people in the community [[making-composites|made videos]] in the same manner.

## Differences between the accepted and the disputed accounts

| Property | Accepted | OT | Disputed |
| --- | --- | --- | --- |
| Stray dots, where they can be judged | One black dot: 27 rows. About ten of mixed shades: 27. None: 3 | About ten: 1 row | Mostly up to five, nearly all light: 10 rows. None: 2. None seen, uncertain: 3 |
| Speed at which the video was made, where known | Ten speeds in 20 rows, from 1 to 55.5 a second, none of them 25 | 30 in both rows | 25 a second in 13 rows of 14, 30 in one |
| Second picture inside the first | 3 rows, and [[breadth#a-second-picture-in-the-hues|in the hues]] of BREADTH | None found in the one row examined | None found in the 7 rows examined |
| Text in the sound | 9 rows | 1 row | None known |
| Text in the colors | None known | None known | 6 rows |

Many of the single-color frames contain a few pixels of another shade, the stray dots, which are not part of the picture. Until February 5, 2016, there is one black dot to a frame. From February 14, 2016, there are about ten, dark and light, except in [three accepted rows that have none](/wiki/compared?dots=none&standing=accepted#the-table). The disputed accounts have [two to four light ones on average](/wiki/compared?dots=up%20to%20five%2C%20light#the-table), or none. In NODE, DIFF and GEN none is seen, but [[test-log-dots#does-the-video-format-change-the-dots-and-with-them-the-comparison-with-the-disputed-accounts|compression may have removed them]], as it did in one copy of BRING. The same doubt applies to POINT, which is held only in the format that lost BRING's dots. An [[third-channel#is-it-genuine|earlier comparison]] gave the same result, but it used the same videos and is therefore no independent confirmation.

The spread of the accepted speeds narrows with time. The nine known speeds before November 2016 are 1, 4, 14, 23, 38 and 55.5 a second; the eleven from November 2016 on, all accepted, are 15, 30, 31 and 34. The disputed accounts differ: 13 of their 14 known speeds are 25, which no accepted row has. [Twelve of them](/wiki/compared?made_fps=25&saved_fps=30#the-table) were saved at 30. LOCUS, STEM, MOTH and CULLET also repeat one color in six, but [[test-log-files#which-repeats-are-a-change-of-speed|with new dots each time]]: a corner of a square is sent twice. 25 is a common speed for video, and the one ffmpeg uses for still pictures when none is given, so it does not point to a particular maker. [Seven accepted rows](/wiki/compared?saved_fps=25&standing=accepted#the-table) are files of 25 frames a second, but none has a picture sent at a known speed. The difference is [[third-channel#speed|weak evidence]] against one maker.

Two explanations predict both differences: a different maker, and the same maker who changed methods again, as happened between February 5 and 14, 2016. The table does not decide between them. The [[test-log-files#do-the-disputed-accounts-share-the-accepted-ones-file-habits|test of file habits]], planned before its result was known, did not decide it either.

## Shared pictures

Eighteen accepted rows, seasons not counted, show the same picture or shape as another row, or a part of it. Seven of them belong to [[brill-family|the BRILL picture]]. Of the disputed rows three do. [[strand|STRAND]] 100 to 198 are clips of [[second|SECOND]] cut short, and [[root|ROOT]] is [[locus|LOCUS]] 12, unaltered except for a color label in the file. The names of the related rows are in the column "Same picture in", under "Sharing and state".

## What the table cannot show

- The sample rate of the sound is 44,100 or 48,000 a second in every row. It is a property of the copy that YouTube or Twitter made, and says little about the original.
- An unknown source is not an absent one. For 15 of the 26 seasons the source is entered as unknown, which means that no picture has been found in them, not that there is none.
- Nine rows have neither a known source nor a known sound, and are the least understood: season 12, [[per|PER]], [[wingset|WINGSET]], [[limit|LIMIT]], [[sqen|SQEN and RESQEN]], [[recover|RECOVER]], [[upright|UPRIGHT]], [[lanyard|LANYARD]] and [[bring|BRING]].

## What the columns mean

<details class="data" markdown="1"><summary>The meaning of each column</summary>

| Column | Meaning |
| --- | --- |
| First posted | The date by UTC, or the date given on the page where the time is not known. Such a date can be a day early for videos posted late in the evening in America |
| Videos | The number posted, as far as known. Not all are held |
| Length | Of the file, cut off to whole seconds, as on all pages. In several videos the picture ends before the sound: LIMIT's lasts 3.3 seconds of 59:44. The file `series.csv` gives both |
| A frame is | One color, four colors, bars of color, a pattern, or a still picture that does not change |
| Source | What the video was made from: a picture, points in space (3D points), the corners of the faces of a 3D shape (3D faces), text, a color chart, or slices through a solid (3D slices) |
| Source is, Size is, Sound is | How certain it is. "Proven" and "likely" are used as [[how-this-project-works#degrees-of-certainty|on every page]]; "likely" here includes "very likely" |
| True size | Width and height of the picture before frames were repeated or lost ([[true-sizes|method]]). "Wide" alone means that the height is not known |
| Second layer | A second picture, or marks or words laid over the picture. "None found" means that no second picture was found |
| Frames per video | As saved. For series of short clips, of up to 12 clips |
| Made at, saved at | Frames a second. "Made at" is worked out from the rhythm of the repeats, or from the picture |
| Repeats or losses | The share of saved frames that repeat the one before, or of the picture's pixels that were never saved |
| Stray dots | Dots that are not part of the picture, in frames of one color. Empty where frames have a pattern or where compression hides them ([[test-log-dots|how they were counted]]) |
| Sound | From [[soundtracks|What the sounds are]], which explains each kind. "Unidentified" means that there is a sound and its nature is not known |
| 99% below | The pitch below which 99% of the sound's energy lies. A range covers the videos measured |
| Same picture in, same sound in | Other rows with the same picture or sound, or part of it |
| State | Whether the picture or shape is recovered, as on the video's page |

</details>

## How the table was made

A script joined the headers of the wiki's pages with three surveys of the files. A second script opened one saved video for each of 102 rows, and size, speed, length and sound agreed in all of them.

<details class="data" markdown="1"><summary>How this table was made and checked <span id="fold-sources-the-check-and-what-it-does-not-cover"></span></summary>

A script, `make.py`, joins the headers of the wiki's pages, the tables of sounds, and the results of three surveys: [[test-log-files|files]], [[test-log-dots|dots]] and [[original-series|seasons]]. The kind of source, its order, the true size and the second layer have no such file. They were read from the pages by hand, and `facts.tsv` names the page behind each.

A second script, `check.py`, opened one saved video for each of 102 rows. It counted the frames and read the size, speed, length, sample rate and number of channels. All six agreed in all 102 rows. For [[depth|DEPTH]], [[second|SECOND]], [[strand|STRAND]], [[sern|SERN]] and [[zoro|ZORO]] there was no file it could use, and those rows rest on the pages alone. The check does not cover the facts read by hand.

Copies posted by other people are left out, and so is the short video titled [[brill-49999|BRILL 49999]], which belongs to BRILL.

</details>
