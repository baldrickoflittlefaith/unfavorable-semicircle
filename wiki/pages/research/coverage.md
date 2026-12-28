---
title: What was tried on what
tags: [tables and lists, interactive]
order: 2
section: test-log
finds: [coverage, what was tried, techniques, never tried, not tried]
menu: What was tried on what
wide: true
summary: "One table of 107 videos and series against 52 techniques. Each cell says whether the technique was tried on the video, what came of it, and which test shows it. A list names the pairs that were never tried."
evidence:
  - analysis/coverage/coverage.tsv | one row for each pair with evidence
  - analysis/coverage/techniques.tsv | the 52 techniques, and what a video must have for each to apply
  - analysis/coverage/videos.tsv | the 107 videos and series, and what each has
  - analysis/coverage/promising.tsv | the pairs to try first, with the reason and the measurement
  - analysis/coverage/make.py | makes the table and the lists on this page, and warns about unknown pages and tests
  - analysis/coverage/counts.txt | the count of each state, for every technique and every video
---
The table on this page shows which technique was tried on which video of Unfavorable Semicircle, and what came of it. For example, the video LOCK has the entry "Found" under "Row width", because the number of pixels in one row of [[lock|its hidden picture]] was found: 250. Under "Colors read as characters" it has "Nothing found", because a search for text in its colors gave none.

The [[test-log]] lists the tests by question, so it does not show where a technique was never used. Such gaps have concealed results. mnat, [[investigation#mnat|a member of the community who works independently of this project]], found the [[fond#in-3d|surface in FOND]] and the [[dual#the-sentence-in-the-sound|sentence in DUAL's sound]] [@dual-9] with techniques that this project had already used, but on other videos.

Each such combination of one technique with one video or series is called a **pair** here. The table below counts the pairs by their state [@1].

<!-- counts: written by analysis/coverage/make.py -->

| State | Pairs | Meaning |
| --- | ---: | --- |
| Found | 422 | The technique brought something to light |
| Nothing found | 1,910 | It was tried and showed nothing, within the limit stated in its card |
| Undecided | 329 | It was tried, and the result does not settle the question |
| Not tried | 798 | No test is recorded, although the video has what the technique needs |
| Does not apply | 2,105 | The video lacks what the technique needs, such as a sound |

The table has 107 rows and 52 techniques, which makes 5,564 pairs.

<!-- end of counts -->

"Not tried" means that no test is recorded, although somebody may still have looked. A press on the heading of a column explains its technique, and other terms are in the [[words|glossary]]. The measurements of each video are given in [[compared]], and the contents of each in [[series|Every series at a glance]].

## The table

Each row is a video or a series, in the order of posting, and each column is a technique. The rows are those of [[compared]], and the thousands of numbered clips of the original series are divided there into [[original-series#seasons|seasons]], bursts of uploads that belong together.

- **A sign** opens a card with the part that was covered, the limit and the tests. With the keyboard, the arrow keys go from sign to sign.
- **A name at the left** opens everything tried on that video, for example [HARVEST](/wiki/coverage?row=HARVEST#the-table).
- **A heading** opens a description of the technique, where the rows can be reduced to one state or sorted. For example, [this view](/wiki/coverage?handshake=found#the-table) shows the videos in which [[handshake|the handshake]], a short sound that many videos share, was found.
- **Columns:** the boxes under "Columns" show or hide the seven groups of techniques. "Picture" and "3D shape" are shown when the page opens, on a phone only "Picture".
- **Words** writes the states out, with a filter under each heading. "Save as TSV" writes the rows and columns shown to a file for a spreadsheet, and the address of the page records the view.

::compared analysis/coverage/table.html

## Meaning of the states <span id="how-to-read-the-table"></span><span id="what-the-states-mean"></span>

"Nothing found" holds only within the limit of the test. A search for text that needs 200 characters says nothing about a single word. Where a test covered only some videos of a series, one side of a soundtrack or one panel of a picture, the card says which.

Where results differ, the strongest one counts. If one test found something in a part and another found nothing elsewhere, the table says "found" and the card names the part. A shared property counts as found in every video that shares it.

A technique applies only to a video that has what it needs, so that a silent video has no sound to test, and a black one no picture. [One file](/wiki/file/analysis/coverage/techniques.tsv) states what each technique needs. The seasons are not counted as finished flat pictures, because lost videos have left their pictures slanted. Techniques that need a complete picture, such as "Edges that join", therefore do not apply to them.

## Untried pairs <span id="never-tried"></span>

### Priorities <span id="first"></span><span id="the-pairs-to-try-first"></span>

At most twenty entries are listed. The order is a judgment of this project, in which pairs come first where the same technique succeeded on a similar video, and where the work is small. "Partly tried" marks a pair of which only one part was tested. <span id="first-9"></span>

<!-- first: written by analysis/coverage/make.py -->

1. <span id="first-1"></span>**Compared with public 3D models and drawings: [[harvest|HARVEST]]**. The two sheets that the dark bands of its picture form in space were found after those tests. *Proposed test:* make the comparison proposed for FOND, with the sheets treated as open surfaces and not as solids.
2. <span id="first-2"></span>**Overloaded layers taken apart: [[brill-49999|BRILL 49999 (long)]]**. Several files play at once, and three of them are named. *Proposed test:* subtract the bytes of the named files, and measure how much of the wave remains and at which rate it changes.
3. <span id="first-3"></span>**Overloaded layers taken apart: [[diagonal|DIAGONAL]], [[rate|⊕RATE]], [[belt|⊕BELT]]**. The wave of DIAGONAL stands at its highest or lowest value for 93 to 97% of the time, and in the other two several recordings are laid over each other. *Proposed test:* test each sound as the sum of two sounds that were cut off at full height, and count the samples that contradict this. For a true sum they stay under 2%, for a wrong one they reach 39% or more.
4. <span id="first-4"></span>**Compared with public pictures and maps: [[rapid|RAPID]], [[loyal|LOYAL]], [[clean|CLEAN]], [[broad|BROAD]]**. HARVEST's lowest panel is a satellite picture, and no search for a source of these four is recorded. *Proposed test:* lay them over the public satellite pictures and maps used for HARVEST, at every size and quarter turn, against mirrored maps.
5. <span id="first-5"></span>**Stray dots and too dark levels as data: [[fmi|FMI]], [[revi|REVI]], [[port|PORT]], [[run|RUN]], [[coef|COEF]], [[cfo|CFO]], [[form|FORM]], [[strand|STRAND]], [[second|SECOND]]**. They have up to five light dots in a frame, a kind that the accepted channels do not have, and the places of these dots were never tested. *Proposed test:* test whether the places are spread evenly over the frame, and whether two frames share places, against random places.
6. <span id="first-6"></span>**Order of other tools of Blender: [[fond|FOND]], [[harvest|HARVEST]]**. The colors of both very likely stand in the order of Remesh, a tool of the 3D program Blender. Whether another tool was used after it, as in POINT and CULLET, was not tested. *Proposed test:* compare the order inside each small group with the rules by which Blender 2.77 divides a face into smaller ones.
7. <span id="first-7"></span>**Steady beat, and its link with the picture: [[sn-brother|⊕BROTHER]]**. In ⊕BROTHER 15 and 45 the sound repeats in musical bars. The bars were not measured in its other videos. In ⊕BELT the repeats lie on grids of 0.327 and 0.398 seconds. *Proposed test:* compare the loudness with itself at every distance up to 8 seconds, against the same sound cut into quarter seconds and shuffled.
8. <span id="first-8"></span>**Order of Blender's Remesh: [[brill|BRILL]]**. It is the longest list that this test left out. Its row width is known, so a find is unlikely. *Proposed test:* the halving order over its numbers, with the check used for the other lists.

<!-- end of first -->

### Complete list <span id="every-pair"></span><span id="every-pair-that-was-not-tried"></span>

Each technique lists the videos that have what it needs and on which no test of it is recorded. Those with a reason to expect something come first.

<!-- never tried: written by analysis/coverage/make.py -->

<details class="data whole" markdown="1"><summary>Picture: 265 pairs in 14 techniques</summary>

**Row width**, 8 not tried.

- QUOT, N* BRILL, FEND, 574016, SLIM, LOCUS, POINT, DDR DONE. The rest are lists of the faces of a 3D object, or short series, whose order is not that of a picture.

**Places left for lost videos**, 6 not tried.

- Season 2, Season 8, Season 12, Season 15, Season 20, Season 23.

**Colors read as characters**, 2 not tried.

- DEPTH, SECOND.

**Orders other than rows**, 49 not tried.

- Season 22, BRILL, RELOCK, EL, N* BRILL, RIA, LEE, CAB, MUL, The April 10 series, NIL, FEND, FOND, 574016, DEPTH, Ten numbered videos, JALVINSACH, ⊕BROTHER, BROTHER, HARVEST, SLIM, RAPID, LOCUS, CLEAN, BREADTH, STEM, MOTH, POINT, GOLDEN, DUAL, BROAD, ⊕BELT, CULLET, FMI, DDR DONE, SECOND, STRAND, REVI, PORT, RUN, NODE, COEF, NEO, AZO, DIFF, CFO, GEN, ROOT, FORM. For a picture whose rows are known the question is answered.

**Two pictures woven together**, 11 not tried.

- EL, N* BRILL, RIA, LEE, CAB, MUL, The April 10 series, NIL, Ten numbered videos, SECOND, COEF.

**Rows moved sideways**, 4 not tried.

- N* BRILL, The April 10 series, Ten numbered videos, SECOND.

**Traces of dithering, sharpening or blending**, 1 not tried.

- The April 10 series.

**Copied part inside the picture**, 25 not tried.

- PER, BRILL 49999 (long), N* BRILL, REDLOC, LONE, WINGSET, RETIO, LIMIT, The April 10 series, NIL, BRINE, CREM, LOVE, DEPTH, Ten numbered videos, MAX TEND, ⊕BROTHER, RECOVER, CRIMP, UPRIGHT, HULL, LANYARD, ⊕RATE, ⊕BELT, STRAND.

**Edges that join**, 26 not tried.

- PER, RELOCK, BRILL 49999 (long), EL, N* BRILL, RIA, LEE, LONE, WINGSET, RETIO, LIMIT, The April 10 series, NIL, BRINE, CREM, LOVE, DEPTH, Ten numbered videos, MAX TEND, RECOVER, CRIMP, HULL, LANYARD, BRING, STRAND, REVI.

**Stray dots and too dark levels as data**, 26 not tried.

- [[fmi|FMI]], [[revi|REVI]], [[port|PORT]], [[run|RUN]], [[coef|COEF]], [[cfo|CFO]], [[form|FORM]], [[strand|STRAND]], [[second|SECOND]]: they have up to five light dots in a frame, a kind that the accepted channels do not have, and the places of these dots were never tested.
- The others: Season 1, Season 18, Season 19, Season 20, Season 21, Season 22, DELOCK, Season 23, PER, Season 24, Season 25, LIMIT, 574016, LANYARD, BRING, CULLET, DDR DONE. In three series the dots proved to be random and evenly spread. In 20 series and single works of the second channel [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|the dots added up]] show no drawing, and only JALVINSACH's are confined to a part of the frame.

**Compared with public pictures and maps**, 47 not tried.

- [[rapid|RAPID]], [[loyal|LOYAL]], [[clean|CLEAN]], [[broad|BROAD]]: HARVEST's lowest panel is a satellite picture, and no search for a source of these four is recorded.
- The others: DELOCK, PER, RELOCK, BRILL 49999 (long), EL, N* BRILL, RIA, LEE, REDLOC, LONE, CAB, WINGSET, MUL, RETIO, LIMIT, The April 10 series, NIL, SQEN and RESQEN, BRINE, CREM, FOND, LOVE, DEPTH, Ten numbered videos, MAX TEND, ⊕BROTHER, RECOVER, CRIMP, UPRIGHT, HULL, LANYARD, ⊕BELT, FMI, SECOND, STRAND, REVI, PORT, RUN, NODE, COEF, CFO, GEN, FORM.

**Frames stacked**, 44 not tried.

- Season 1, Season 2, Season 3, Season 4, Season 5, Season 6, Season 7a, Season 7b, Season 8, Season 9, Season 10, Season 11, Season 12, Season 13, Season 14, Season 15, Season 16, Season 17, Season 20, Season 22, Season 23, BRILL, EL, RIA, LEE, LONE, CAB, MUL, LIMIT, The April 10 series, NIL, SQEN and RESQEN, 574016, DEPTH, MAX TEND, ⊕BROTHER, POINT, ⊕RATE, ⊕BELT, FMI, DDR DONE, SECOND, STRAND, REVI.

**Picture turned at an angle**, 14 not tried.

- PER, BRILL 49999 (long), N* BRILL, LONE, RETIO, LIMIT, The April 10 series, NIL, BRINE, CREM, DEPTH, Ten numbered videos, MAX TEND, HULL.

**One odd frame**, 2 not tried.

- SECOND, STRAND.

</details>

<details class="data whole" markdown="1"><summary>3D shape: 124 pairs in 9 techniques</summary>

**Colors as places in space**, 7 not tried.

- LOCK, Season 23, BRILL, CAB, DDR DONE, NODE, FORM. Seasons with fewer than about 500 videos hold too few points for a shape.

**Directions of the colors only**, 17 not tried.

- Season 2, Season 7a, Season 8, Season 11, Season 12, Season 15, Season 20, Season 22, Season 23, QUOT, RIA, DEPTH, ⊕BROTHER, FMI, DDR DONE, SECOND, STRAND.

**Groups of three, four or six**, 17 not tried.

- Season 2, Season 7a, Season 8, Season 11, Season 12, Season 15, Season 20, Season 22, Season 23, QUOT, RIA, DEPTH, ⊕BROTHER, FMI, DDR DONE, SECOND, STRAND.

**Order of Blender's Remesh**, 40 not tried.

- [[brill|BRILL]]: it is the longest list that this test left out. Its row width is known, so a find is unlikely.
- The others: Season 1, Season 2, Season 3, Season 4, Season 5, Season 6, Season 7a, Season 7b, Season 8, Season 9, Season 10, Season 11, Season 12, Season 13, Season 14, Season 15, Season 16, Season 17, Season 20, Season 22, Season 23, QUOT, EL, N* BRILL, RIA, LEE, CAB, MUL, The April 10 series, NIL, DEPTH, Ten numbered videos, BROTHER, CULLET, FMI, DDR DONE, SECOND, STRAND, REVI.

**Order of other tools of Blender**, 4 not tried.

- [[fond|FOND]], [[harvest|HARVEST]]: the colors of both very likely stand in the order of Remesh, a tool of the 3D program Blender. Whether another tool was used after it, as in POINT and CULLET, was not tested.
- The others: FEND, ROOT.

**Built in layers**, 5 not tried.

- FOND, STEM, MOTH, POINT, CULLET.

**Same shape again, turned or mirrored**, 30 not tried.

- Season 3, Season 7a, Season 8, Season 10, Season 11, Season 12, Season 13, Season 14, Season 15, Season 20, Season 23, RIA, MUL, The April 10 series, DEPTH, JALVINSACH, FOLD, LOYAL, ⊕RATE, BRING, FMI, DDR DONE, SECOND, STRAND, RUN, NODE, NEO, AZO, DIFF, CFO.

**Compared with public 3D models and drawings**, 3 not tried.

- [[harvest|HARVEST]]: the two sheets that the dark bands of its picture form in space were found after those tests.
- The others: MOTH, ROOT.

**Hue from a second picture**, 1 not tried.

- POINT.

</details>

<details class="data whole" markdown="1"><summary>Sound: 289 pairs in 10 techniques</summary>

**Steady beat, and its link with the picture**, 50 not tried.

- [[sn-brother|⊕BROTHER]]: in ⊕BROTHER 15 and 45 the sound repeats in musical bars. The bars were not measured in its other videos. In ⊕BELT the repeats lie on grids of 0.327 and 0.398 seconds.
- The others: Season 12, LOCK, Season 15, Season 20, Season 21, DELOCK, PER, QUOT, BRILL 49999 (long), REDLOC, ZUFCHO, CAB, MUL, LIMIT, SQEN and RESQEN, BRINE, CREM, FEND, FOND, 574016, Ten numbered videos, JALVINSACH, MAX TEND, BROTHER, SLIM, LOCUS, CLEAN, LOYAL, MOTH, DIAGONAL, GOLDEN, DUAL, HULL, BROAD, ⊕RATE, CULLET, HOLDOUT, RESET STRANGE YD, DDR DONE, SECOND, STRAND, REVI, PORT, COEF, NEO, DIFF, GEN, ROOT, FORM.

**Short pieces laid to change pitch or tempo**, 10 not tried.

- Season 12, Season 15, Season 20, Season 21, ZUFCHO, CAB, MUL, Ten numbered videos, SECOND, STRAND.

**Passage that returns**, 4 not tried.

- PER, QUOT, UPRIGHT, DDR DONE.

**Traces of MP3 storage**, 6 not tried.

- CAB, MUL, Ten numbered videos, ⊕BROTHER, SECOND, STRAND.

**Overloaded layers taken apart**, 53 not tried.

- [[brill-49999|BRILL 49999 (long)]]: several files play at once, and three of them are named.
- [[diagonal|DIAGONAL]], [[rate|⊕RATE]], [[belt|⊕BELT]]: the wave of DIAGONAL stands at its highest or lowest value for 93 to 97% of the time, and in the other two several recordings are laid over each other.
- The others: Season 12, LOCK, Season 15, Season 20, Season 21, DELOCK, PER, QUOT, RELOCK, REDLOC, ZUFCHO, CAB, MUL, RETIO, LIMIT, BRINE, CREM, FEND, FOND, 574016, DEPTH, Ten numbered videos, MAX TEND, ⊕BROTHER, RECOVER, SLIM, LOCUS, CRIMP, CLEAN, UPRIGHT, MOTH, GOLDEN, HULL, BROAD, BRING, CULLET, HOLDOUT, DDR DONE, SECOND, STRAND, PORT, RUN, NODE, COEF, NEO, DIFF, GEN, ROOT, FORM. A sound that does not rest at fixed heights cannot be taken apart in this way.

**Inverted echo**, 53 not tried.

- LOCK, DELOCK, PER, QUOT, RELOCK, BRILL 49999 (long), REDLOC, LONE, WINGSET, RETIO, LIMIT, SQEN and RESQEN, BRINE, CREM, FEND, FOND, LOVE, 574016, Ten numbered videos, JALVINSACH, MAX TEND, ⊕BROTHER, RECOVER, BROTHER, HARVEST, SLIM, RAPID, LOCUS, CRIMP, CLEAN, FOLD, LOYAL, UPRIGHT, MOTH, DIAGONAL, GOLDEN, DUAL, HULL, BROAD, LANYARD, ⊕RATE, ⊕BELT, BRING, CULLET, HOLDOUT, RESET STRANGE YD, DDR DONE, SECOND, STRAND, REVI, NEO, ROOT, FORM.

**Notes, tune or song**, 46 not tried.

- LOCK, PER, QUOT, RELOCK, BRILL 49999 (long), LONE, WINGSET, LIMIT, BRINE, CREM, FEND, FOND, 574016, Ten numbered videos, MAX TEND, ⊕BROTHER, RECOVER, BROTHER, SLIM, RAPID, LOCUS, CRIMP, CLEAN, FOLD, UPRIGHT, MOTH, DIAGONAL, GOLDEN, DUAL, HULL, BROAD, LANYARD, ⊕RATE, ⊕BELT, BRING, CULLET, HOLDOUT, RESET STRANGE YD, DDR DONE, SECOND, STRAND, PORT, NEO, DIFF, ROOT, FORM. A sound of computer files or static holds no notes.

**One playing minus the other**, 45 not tried.

- LOCK, DELOCK, PER, QUOT, RELOCK, BRILL 49999 (long), REDLOC, LONE, WINGSET, RETIO, LIMIT, SQEN and RESQEN, BRINE, CREM, FEND, LOVE, 574016, Ten numbered videos, ⊕BROTHER, RECOVER, BROTHER, RAPID, CRIMP, CLEAN, FOLD, LOYAL, UPRIGHT, MOTH, DIAGONAL, HULL, BROAD, LANYARD, BRING, CULLET, DDR DONE, SECOND, STRAND, REVI, RUN, NODE, COEF, NEO, DIFF, GEN, FORM. A soundtrack without a repeated passage cannot be tested.

**Joined from numbered files**, 10 not tried.

- PER, QUOT, Ten numbered videos, RECOVER, LOCUS, UPRIGHT, DDR DONE, SECOND, STRAND, ROOT.

**A picture drawn by the two channels**, 12 not tried.

- Season 20, DELOCK, ♐ (nameless), BRILL 49999 (long), CAB, MUL, 574016, DEPTH, Ten numbered videos, HULL, SECOND, STRAND.

</details>

<details class="data whole" markdown="1"><summary>Speech and text in the sound: 11 pairs in 3 techniques</summary>

**The known voice**, 3 not tried.

- Season 15, Season 20, Season 21.

**Speech recognizer**, 5 not tried.

- Season 15, Season 20, Season 21, SECOND, STRAND.

**Standard signals and on-off codes**, 3 not tried.

- DEPTH, SECOND, STRAND.

</details>

<details class="data whole" markdown="1"><summary>Computer files as sound: 105 pairs in 5 techniques</summary>

**Steady rate of values**, 3 not tried.

- CAB, MUL, DEPTH.

**Rows and tables**, 2 not tried.

- SECOND, STRAND.

**Texts that stand in many files**, 2 not tried.

- LIMIT, DEPTH.

**Compared with public files**, 50 not tried.

- Season 12, Season 20, Season 21, DELOCK, PER, QUOT, REDLOC, ZUFCHO, LONE, CAB, WINGSET, MUL, RETIO, LIMIT, SQEN and RESQEN, CREM, FEND, FOND, LOVE, 574016, DEPTH, Ten numbered videos, JALVINSACH, MAX TEND, RECOVER, BROTHER, HARVEST, RAPID, CRIMP, FOLD, LOYAL, UPRIGHT, MOTH, DUAL, LANYARD, BRING, CULLET, RESET STRANGE YD, DDR DONE, SECOND, STRAND, REVI, PORT, RUN, NODE, COEF, NEO, DIFF, GEN, ROOT. A sound that is known to be speech, music or a recording is no file.

**Pictures drawn from the wave**, 48 not tried.

- Season 12, Season 20, Season 21, DELOCK, PER, QUOT, REDLOC, ZUFCHO, LONE, CAB, WINGSET, MUL, RETIO, LIMIT, SQEN and RESQEN, CREM, FEND, FOND, LOVE, 574016, DEPTH, Ten numbered videos, MAX TEND, RECOVER, RAPID, CRIMP, FOLD, LOYAL, UPRIGHT, MOTH, DIAGONAL, LANYARD, ⊕RATE, BRING, CULLET, HOLDOUT, RESET STRANGE YD, DDR DONE, SECOND, STRAND, REVI, PORT, RUN, NODE, NEO, DIFF, GEN, ROOT. A sound that is known to be speech, music or a recording is no file.

</details>

Nothing is left in the group "Order and numbers".

<details class="data whole" markdown="1"><summary>Comparison between videos: 4 pairs in 2 techniques</summary>

**Same picture in another video**, 1 not tried.

- BREADTH.

**Scattered pixels, or the difference of two videos**, 3 not tried.

- N* BRILL, The April 10 series, Ten numbered videos.

</details>

<!-- end of never tried -->

## Sources and reliability of the table <span id="how-the-table-was-filled"></span>

A pair can stand under "Not tried" although an entry of the log concerns it, because on December 26, 2026, the table named only 447 of the 596 entries. The states were first read from the 407 entries that the log had early on December 25 and from the subject pages, and later tests were added one by one. For the large tests, such as those of 581 soundtracks, the lists of files under `analysis/` were read by a program, so that a video counts only if its file was in the list.

The following cells are less reliable than the rest:

- **Old tests without a list of inputs.** The first searches for [[test-log-colours#are-any-videos-colours-text|text in the colors]] and for [[test-log-pictures#do-other-pictures-share-scattered-pixels-and-what-is-the-grain|scattered pixels]] name only a folder. The cells assume that everything in it was read.
- **[[test-log-sound#drawn-pictures-in-spectrograms|Pictures drawn in the pitches of the sound]]** were looked for by eye, and the videos were not written down. That search is not counted.
- **Short clips.** The searches of all soundtracks used each different sound of a series once. The clips in which [[unknown-voice|the usual voice]] says a letter were left out, so a season of thousands of clips can be represented by a single clip.
- **Colors as places in space.** Many videos were only plotted and viewed by eye. These cells say "undecided".
- **Traces of MP3 storage.** For most sounds the test could not decide whether they had once been stored as MP3, and these cells also say "undecided".
