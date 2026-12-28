---
title: The pictures' true sizes
tags: [one pixel per frame, method]
order: 3
summary: "Many of these videos send a picture one pixel at a time, but in most of them pixels were repeated or lost when the video was saved. The original width and height can be calculated, and the results are given for 22 videos and series, with the alternative sizes. LOCK, for example, is very likely 250 × 250."
evidence:
  - analysis/true-sizes-page/claims.tsv | each main statement of this page, its source and how it was checked
  - analysis/true-sizes-page/check.py | speed, row length and count of the pictures, first measurement
  - analysis/true-sizes-page/check.txt | its results
  - analysis/true-sizes-page/dropped.txt | an attempt to find the speed from the video alone when pixels are lost
  - analysis/true-sizes-page/draw.py | the drawings on this page
  - analysis/joining/fend_rate.txt | how long each color of FEND's charts lasts
  - analysis/second-pages/bring.txt | the count and the row length of BRING
  - analysis/widths-and-delock/sizes25.txt | the third channel's sizes, by a separate script
---
Many Unfavorable Semicircle videos are a picture sent one pixel at a time, with one plain color in each frame, or still image, of the video. The picture put together from them is called a [[composites|composite]].

The number of frames does not give the size directly. Most of these pictures were made at one speed and saved at another, usually 30 frames a second, so that some pixels were shown twice or left out. The **true size** of a picture is its width and height in pixels before that change.

| Statement | Certainty |
| --- | --- |
| The sizes of 15 videos and series [in the first table](#the-sizes) | Proven. Frames multiplied by the speed give a whole rectangle in each case |
| The sizes of NODE and GEN, in the same table | Very likely, as is [[third-channel#speed|their speed]] |
| LOCK and its repeat RELOCK have 249.7 to 250.0 rows | Proven. 49,342 frames divided by a row of 197.4 to 197.6 frames. Exactly 250 rows: very likely |
| LOCK and RELOCK have 250 columns; BRING is 147 × 147; DUAL was laid out as 769 × 769 | [Very likely](#when-pixels-were-lost) |
| CLEAN is 512 × 512 | [Likely](#inferred-sizes) |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]]. Whether the rows are real at all is tested under [[composites#a-picture-or-an-accident|Composites]].

## The example of PORT <span id="an-example-port"></span>

[[port|PORT]] is a video of 73 minutes with 132,269 frames, whose colors can be laid out in four ways:

::image analysis/true-sizes-page/port-widths.png | The video PORT laid out in four ways, of which only the last has both the right pixels and the right row length

- **Top left:** every frame is used, 332 to a row. The rows do not line up.
- **Top right:** every frame is used, 398 to a row. The picture appears, but it leans, so that the purple block of its lower right stands at the left edge.
- **Bottom left:** the repeated frames are taken out, but the row is still 398. The rows do not line up.
- **Bottom right:** the repeats are taken out, and the row is 332. The purple block stands at the lower right, and the picture fills a square of 332 × 332 with nothing left over.

[[decoding#frames-1|Decoding, step by step]] carries out the same calculation with controls, and the composite maker shows PORT [with its repeats](/viewer#composites/one-offs/port@398) and [without them](/viewer#composites/one-offs/port@332,norepeats).

## Why row lengths are often fractions <span id="why-the-number-of-frames-misleads"></span>

Pixels were repeated when there were too few of them to fill the frames. PORT was made at 25 pixels a second and saved at 30 frames a second, so that every sixth frame repeats the one before:

::image analysis/true-sizes-page/repeats.png | Twelve frames from PORT in their own colors. The two outlined in orange are repeats, so the twelve frames hold only ten pixels

A row of 332 pixels therefore takes up 332 × 30 ÷ 25 = 398.4 frames. This is not a whole number, so no whole row length makes the picture stand exactly upright.

Pixels were lost when there were too many of them. [[lock|LOCK]] was very likely made at 38 pixels a second, faster than it was saved, and about one pixel in five was never shown:

::image analysis/true-sizes-page/dropped.png | Half a second of LOCK, with the pixels from a complete copy posted in 2022 above and the frames of the video below. The pixels crossed out in orange were never shown

A row of 250 pixels then takes up 250 × 30 ÷ 38 = 197.4 frames.

The speed was changed [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|likely by YouTube]] for LOCK, RELOCK and BRILL 49999; for BROTHER, HARVEST and DUAL very likely by the maker, before the upload, and for BRINE, BREADTH and CLEAN [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|likely so]]. The calculation is the same in both cases.

## Method <span id="how-we-find-the-true-size"></span>

The first step is the speed. Regular repeats leave a rhythm that can be tested. If PORT was made at 25 pixels a second, 22,045 of its frames are repeats, and their places are known. None of them changes color by more than one level of 255, whereas about 12,900 would if the changes fell anywhere[@1]. At a supposed speed of 24.5 or 25.5 the frames expected to repeat change about as often as chance predicts. The repeats are then taken out.

The second step is [[composites#finding-the-width|the row length]]. The brightness of every pixel is compared with that of the pixel 20 places later, then 21, and so on. The likeness is 1 for identical lists and about 0 for unrelated ones, and it rises sharply at one full row:

::image analysis/true-sizes-page/curve.png | PORT's likeness (upright scale, 1 is identical) at each distance in pixels (level scale). In the upper graph, which counts the repeats, the peak at 398 is a row with its repeats. In the lower graph, without them, the peak at 332 is the true row

The third step is the count. PORT has 110,224 pixels left, which is exactly 332 rows of 332. The program `picture_size.py`, in the box "Check this page", repeats the count and the row length for 15 videos and series and writes the picture.

The second and third steps use different evidence, because the likeness says nothing about where the picture ends. A last row that is exactly full therefore supports the length. A row cut short proves nothing either way, since a video can stop before its picture is finished.

For a square picture the count alone does not exclude a width that is wrong by one pixel. 331 × 333 is 110,223, so at 331 to a row PORT would also fill its rows, with one pixel over. The [[words#term-match-correlation-or-likeness|likeness]] decides here, with 0.65 at 332 against 0.57 at 331 and 0.55 at 333[@2]. In the small picture [[revi|REVI]] the scores for 31 and 32 are practically equal, 0.662 and 0.663, and the picture itself has to be examined:

::image analysis/true-sizes-page/one-off.png | REVI's 1,024 pixels in rows of 31 and of 32. At 31 the olive line in the middle rows leans, the level bands break in mid-row, and one pixel is left over at the bottom. At 32 the line stands upright at the right edge, and the lowest bands each begin at the left edge

### One case by hand: RUN <span id="one-case-by-hand"></span>

[[run|RUN]] can be checked with the composite maker and a pocket calculator.

1. The video has 241,921 frames at 30 a second. With every frame used, the likeness is highest near 539, and the picture stands upright [at 538.8 to a row](/viewer#composites/one-offs/run@538.8).
2. Every sixth frame repeats the one before: none of the 40,320 repeats changes color by more than 6 levels of 255, where chance gives about 33,300 such changes. So 30 frames hold 25 pixels. The row is 538.8 × 25 ÷ 30 = 449 pixels.
3. The video holds 241,921 × 25 ÷ 30 = 201,600.8 pixels. The last one had begun when the video ended, so there are 201,601.
4. 201,601 ÷ 449 = 449 exactly. The size is 449 × 449.
5. With the repeats left out, the picture is upright [at 449](/viewer#composites/one-offs/run@449,norepeats), and leans [at 448](/viewer#composites/one-offs/run@448,norepeats) and [at 450](/viewer#composites/one-offs/run@450,norepeats).

[[repeat#pictures-from-colours|A public program]] does the same from the video files of PORT, BRILL 49999 and HARVEST.

## Pictures with lost pixels <span id="when-pixels-were-lost"></span>

Lost pixels leave no rhythm in the colors, so the speed has to be calculated from the size. Losing pixels shortens every row, but does not change the number of rows. In LOCK, measured over 2 to 40 rows, a row takes 197.4 to 197.6 frames[@3]. Its 49,342 frames divided by these lengths give 249.96 and 249.7 rows. A picture of 249 full rows would need rows of 198.2 frames, and one of 251 rows of 196.6, and both lie outside the measurement. Between 249.7 and 250.0 rows are therefore proven, and exactly 250 are very likely.

The number of columns is not given by the video alone. If a row had 250 pixels, the speed was 250 × 30 ÷ 197.4 = 38.0 a second. A wider picture sent faster would leave the same frames:

::image analysis/true-sizes-page/lock-two-widths.png | The same frames of LOCK, laid out by this project for a speed of 38 pixels a second (left) and of 64 (right). The video alone fits both. Lost pixels are filled with the color to their left, and the colors are 1.5 times brighter than in the video

Of 186 combinations of speed and width, scored by the likeness of pixels one above the other, 64 a second with 421 columns came first (0.594), 52 with 342 second (0.589), and 38 with 250 third (0.587). The square is chosen for two other reasons:

- **A copy.** In June 2022 an account that is [[had-the-originals|likely the creator's]] posted LOCK at 250 × 250. At 38 pixels a second all 49,342 frames of the video [[test-log-single-videos#which-picture-pixel-does-each-lock-frame-show|match its pixels]]. The match shows that the video was made from a picture of this size, unless the copy was made from the video. Its 13,158 pixels that the video lacks [[test-log-single-videos#the-june-2022-lock-holds-unseen-pixels|fit their surroundings]], which a careful filling-in would also do.
- **Another video at the same speed.** [[brill-49999|BRILL 49999]] was posted on February 26, 2016, about two hours after RELOCK, LOCK's repeat. It shows the upper edge of the [[brill|BRILL]] picture, which was also posted as single short videos. Their titles give each pixel's place, and their colors show a row of 1,000. Laid on those short videos, BRILL 49999 fits at 38.00 pixels a second with a likeness of 0.98[@4]; at 37.98 and 38.02 it is 0.64 and 0.65, and at most speeds about 0.01. That both videos were made at one speed is an assumption, but 38 was found there without LOCK.

[[brine|BRINE]] needs neither a square nor the copy. Its first two videos, laid on BRILL's short videos in the same way, fit best at 55.50 pixels a second (0.985 and 0.986)[@4], and all 16 fit best at that speed on the picture of 2022[@5]. From the video alone 51 a second with 919 columns had scored highest.

## The sizes

The sizes in this table are proven, except for the 250 columns of LOCK and RELOCK and the sizes of NODE and GEN, which are very likely[@1, 2]. "Row" is the number of saved frames in one row, and "Pixels" the number of frames multiplied by the pixels a second and divided by the frames a second.

| Video | Frames, and frames a second | Pixels a second | Row | Pixels | True size |
| --- | --- | --- | --- | --- | --- |
| [[lock|LOCK]], and [[relock|RELOCK]] | 49,342 at 30 | 38 | 197.4 | 62,499.9 | 250 × 250 = 62,500 |
| [[brill-49999|BRILL 49999]] | 39,474 at 30 | 38 | 789.5 | 50,000.4 | 1,000 × 50 = 50,000 |
| [[brine|BRINE]], 16 videos | 86,512 at 30 | 55.5 | 540.5 | 160,047.2 | 1,000 × 160 = 160,000 |
| [[brother|BROTHER]], 32 videos | 341,929 at 30 | 23 | 667.8 | 262,145.6 | 512 × 512 = 262,144 |
| [[harvest|HARVEST]] | 525,000 at 15 | 14 | 750 | 490,000 | 700 × 700 = 490,000 |
| [[fond|FOND]], 8 videos | 342,008 at 30 | 4 | 1,500 | 45,601.1 | 200 × 228 = 45,600 |
| [[golden|GOLDEN]] | 591,361 at 30 | 30 | 769 | 591,361 | 769 × 769 = 591,361 |
| [[broad|BROAD]], 10 videos | 1,000,000 at 30 | 30 | 1,000 | 1,000,000 | 1,000 × 1,000 = 1,000,000 |
| [[jalvinsach|JALVINSACH]] | 250,000 at 30 | 30 | 1,000 | 250,000 | [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|1,000 × 250]] = 250,000 |
| [[loyal|LOYAL]] | 65,537 at 30 | 30 | 256 | 65,537 | 256 × 256 = 65,536 |
| [[rapid|RAPID]] | 250,001 at 30 | 30 | 500 | 250,001 | 500 × 500 = 250,000 |
| [[port|PORT]] | 132,269 at 30 | 25 | 398.4 | 110,224.2 | 332 × 332 = 110,224 |
| [[run|RUN]] | 241,921 at 30 | 25 | 538.8 | 201,600.8 | 449 × 449 = 201,601 |
| [[node|NODE]] | 250,801 at 30 | 25 | 838.8 | 209,000.8 | 699 × 299 = 209,001 |
| [[cfo|CFO]] | 118,698 at 30 | 25 | 438 | 98,915 | 365 × 271 = 98,915 |
| [[gen|GEN]] | 59,905 at 30 | 25 | 288 | 49,920.8 | 240 × 208 = 49,920 |
| [[fmi|FMI]], 16 videos | 8,611 at 30 | 25 | 93.6 | 7,175.8 | 78 × 92 = 7,176 |
| [[revi|REVI]] | 1,229 at 30 | 25 | 38.4 | 1,024.2 | 32 × 32 = 1,024 |

PORT to GEN are from the [[third-channel|third channel]], which may not belong to the original creator. [[compared|All series compared]] gives these sizes beside the other measurements.

The counts exceed the size in some videos. In LOYAL and RAPID [[test-log-sizes#which-videos-show-their-first-frame-twice|the first frame is shown twice]]. Each video of FOND shows its first color for [[fond#size|one frame too long]], which explains its one pixel too many. Each of BRINE's 16 videos lasts 1.6 frames longer than its 10,000 pixels need, which adds up to 47 pixels, because [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|the rule by which pixels were left out]] starts late. Joined, the videos therefore line up best at [[brine#place-in-the-picture|540.7 frames to a row]]. The first five frames of each video show its first five pixels, and [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|only then are pixels left out]]. BROTHER's 262,145.6 is only the sum for the whole series. Because each of its 32 videos begins a new pixel, the videos hold 262,160 colors, 16 too many, [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|very likely one in each of videos 16 to 31]]. GEN holds 49,921 colors, one too many, for which no reason is known.

## Alternative sizes <span id="could-the-sizes-be-luck"></span><span id="rival-sizes"></span>

| Video | Alternative | What excludes it |
| --- | --- | --- |
| All with a full count | One pixel wider or narrower | The likeness is lower. The exceptions are RAPID, GOLDEN and REVI, below |
| [[rapid|RAPID]] | 499 columns, where the likeness is 0.69, against 0.56 at 500 and at 501 | The white bar stands upright only at 500 ([499](/viewer#composites/one-offs/rapid@499,start1), [500](/viewer#composites/one-offs/rapid@500,start1)). The higher score comes from [a leaning background](#pictures-with-two-right-widths) |
| [[golden|GOLDEN]] | 770 columns, 0.169 against 0.175, and 768 full rows with one pixel over | The upright edges in the picture are sharpest at 769: 2.5 times the middle column, against 1.5 at 770[@6]. The count is exactly 769 squared, and a copy posted in 2022 has this size |
| [[revi|REVI]] | 31 columns | The level bands and the upright line, shown above |
| [[fmi|FMI]] | 69, 92 or 104 columns, which also fill all rows | The likeness inside its videos is 0.93 at 78, and 0.92 and 0.91 beside it. None of these is among the ten best lengths. The bottom joins without a break only with FMI 15 before FMI 14 |
| [[jalvinsach|JALVINSACH]] | Two pictures of 500 columns in alternate rows | [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|Stripes and a mask run on across the middle]] |
| [[lock|LOCK]] | 421 or 342 columns, at 64 or 52 pixels a second | The speed of BRILL 49999 and the copy of 2022, but not the video itself |
| [[brill-49999|BRILL 49999]], [[brine|BRINE]] | Other widths and speeds | BRILL's numbered short videos |

Other widths that fill all rows lie far from the adopted ones and have a much lower likeness, apart from those that are two rows long. The list is below.

A count falls within one pixel of a full row by chance once in 110 to once in 230 cases for widths of 332 to 699. PORT, RUN, NODE and CFO, whose pixels fill the last row exactly, are independent of the assumption that sizes are round. Ten of the 18 rows of the table are squares, whereas among numbers near 590,000 only about one in 1,500 is a square, and among those near 1,000, as in REVI, one in 64. The channel [[stabilitory-newing|Stabilitory Newing]] also used squares: its three pictures, sent as the heights of bars, have 100 × 100, 128 × 128 and 365 × 365 pixels.

<details class="data" markdown="1"><summary><span id="fold-the-likeness-at-rival-widths-for-14-videos-and-series"></span>The likeness at alternative widths, for 14 videos and series</summary>

Repeats and surplus frames are left out. "Filling widths" are the nearest smaller and larger widths, from 20 pixels up to a third of the count, at which every row is full. The likeness is given in parentheses.

| Video | Adopted width | One less, one more | Filling widths |
| --- | --- | --- | --- |
| PORT | 332 (0.65) | 0.57, 0.55 | 166 (−0.02), 664, two rows (0.51) |
| RUN | 449 (0.46) | 0.42, 0.42 | None |
| NODE | 699 (0.45) | 0.43, 0.43 | 299 (0.02), 897 (−0.04) |
| CFO | 365 (0.20) | 0.17, 0.17 | 271 (0.04), 1,355 (0.04) |
| GEN, without its last pixel | 240 (0.96) | 0.94, 0.94 | 208 (0.44), 256 (0.59) |
| REVI | 32 (0.66) | 0.66, 0.62 | 64, two rows (0.57) |
| BROTHER | 512 (0.35) | 0.32, 0.25 | 256 (−0.05), 1,024, two rows (0.24) |
| HARVEST | 700 (0.65) | 0.63, 0.61 | 625 (0.20), 784 (0.17) |
| FOND | 200 (0.57) | −0.18, −0.17 | 190 (0.03), 228 (0.00) |
| GOLDEN | 769 (0.18) | 0.16, 0.17 | None |
| BROAD | 1,000 (0.22) | 0.20, 0.16 | 800 (0.03), 1,250 (0.01) |
| JALVINSACH | 1,000 (0.12) | 0.01, 0.01 | 625 (0.02), 1,250 (−0.01) |
| LOYAL | 256 (0.22) | 0.11, 0.11 | 128 (−0.02), 512, two rows (0.16) |
| RAPID | 500 (0.56) | 0.69, 0.56 | 400 (−0.03), 625 (−0.05) |

</details>

## Sizes that rest on an inference <span id="inferred-sizes"></span>

| Video | Size | Reason | Alternative, and the evidence against it |
| --- | --- | --- | --- |
| [[bring|BRING]] | 147 × 147, very likely | A row takes 73.5 frames, measured over 2 to 40 rows, so the 10,806 frames are 147 rows. They stand for 21,612 pixels, three more than 147 × 147. The picture is mixed with [[bring#quarter-turn|its own quarter turn]] | A wider or narrower picture. The quarter turn fits only at 147 × 147. The speed was then 60 a second, and every second pixel was lost |
| [[dual|DUAL]] | 769 × 769, very likely | 591,361 colors at 15 a second, exactly the count of GOLDEN. A rectangle of DUAL, so laid out, [[dual#dual-in-golden|stands in GOLDEN]] | A list with no width, since each color is [[3d-composites|a point of a 3D shape]] and no row can be measured. A rectangle, however, could not be cut from a list never laid out in rows |
| [[clean|CLEAN]] | 512 × 512, likely | A row takes 495.5 frames, so the 253,712 frames are 512 rows. If the picture is square, its speed was 31.0, and the frames stand for 262,169 pixels, 25 too many. [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|The rule by which pixels were left out]] explains them: eight films of 32,768 pixels, together 512 × 512, give the exact count | Other widths at other speeds. A black line at the right edge gives the row as 495.46 to 495.51 frames, which leaves 11 of 264 pairs of speed and width. Among these 512 is supported only by being a round square. From the video alone 52.25 a second with 863 columns scores highest, at 0.274, where the middle of all combinations is 0.266 |

No copy of BRING or CLEAN with all pixels is known. Their WebM and MP4 files both lack them.

## Sizes not established <span id="what-is-still-open"></span>

- **Pictures cut short.** [[coef|COEF]] is 83 pixels wide and stops partway through row 76, and [[form|FORM]] is 1,664 wide and stops partway through row 206. Their full heights are unknown.
- **[[strand|STRAND]] and [[second|SECOND]].** STRAND holds pieces of two pictures, one 599 wide and that of SECOND, which is 2,999 wide and about 2,941 high.
- **No row found.** [[fold|FOLD]] has 1,109 frames without its repeated first one. This is a prime number and fills no rectangle. Its usual width of 37 is its length in seconds.
- **Charts and shapes.** Other videos send no picture in rows, although some have round counts.

<details class="data" markdown="1"><summary>Eight videos and series that send charts or shapes, and what their counts mean</summary>

- **[[stem|STEM]]** has exactly 1,000,000 frames. It is a 3D shape sent about 3.4 times and has no width.
- **[[moth|MOTH]]** also has a million frames in most of its videos. It shows a chart of 99 × 99 colors over and over.
- **[[cullet|CULLET]]** has 521,284 frames, exactly 722 × 722, which was long taken for its shape. It is [[cullet#the-object|a 3D object]], sent as a list of faces that was likely cut off at a square number of frames. Every sixth frame repeats the corner before it, as part of the list and not through a change of speed. Without these the pattern returns every 960 pixels, the length of three of its larger faces. Why it returns after three is unknown.
- **[[point|POINT]]**, a 3D shape as well, was very likely [[point|cut at 506 × 506]] colors.
- **[[fend|FEND]]** begins with three charts of 100 × 100 points, in which a row takes 297 frames. The rest is [[fend#the-second-list|the surface of a 3D shape]].
- **[[breadth|BREADTH]]** is a 3D shape. Its list of corners was very likely laid out [[breadth#as-a-flat-picture|as a flat picture of 1,376 × 1,299]] before the video was made.
- **[[locus|LOCUS]]** is a 3D shape without a known flat size.
- **[[diagonal|DIAGONAL]]** has 44,100 frames, which is 210 × 210, but no row was found. Every three frames are very likely [[diagonal#flat-layout-and-groups-of-three|one triangle of a 3D shape]], and 3 × 14,700 explains the count equally well.

</details>

## Pictures with slanted parts <span id="pictures-with-two-right-widths"></span>

<span id="what-the-pictures-look-like-now"></span>In two pictures one part stands upright at the true width and another at one pixel less, or nearly so. In neither is the second part a layer of the smaller width.

<details class="data" markdown="1"><summary>BROTHER and RAPID, each at two widths</summary>

<span id="brother"></span>The slanted lines of BROTHER [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|fit lines at 45 degrees in a square picture]]. Such a line moves by one pixel in each row and therefore stands upright in rows of 511.

::image analysis/brother-texture/brother-exact.png | BROTHER at 512 × 512, enlarged twice, without the repeated frames and 16 surplus colors
::image analysis/leaning/brother-511.png | BROTHER at 511 to a row, where the thin lines that ran down to the left stand upright and the other shapes lean

<span id="rapid"></span>The background of RAPID [[test-log-sizes#what-is-rapids-exact-size-and-is-its-background-a-layer-499-pixels-wide|slants by 0.976 pixels a row]], slightly less than a layer 499 pixels wide would. How it was made is unknown.

::image analysis/pictures-study/gallery/rapid-500.png | RAPID at 500 to a row, where the bar and the rings are upright
::image analysis/pictures-study/gallery/rapid-499-straightened.png | RAPID at 499 to a row, where the bar leans and the background, the dotted bands in the lower half, is nearly upright. It still leans by 5 pixels over 215 rows

</details>

<span id="harvest"></span><span id="moth-and-fend"></span>In GOLDEN, FOND and part of HARVEST the pixels of two images alternate, as [[composites#woven-pictures|Composites]] describes.

## Contributors <span id="who-worked-on-this"></span>

| Date | Who | What |
| --- | --- | --- |
| April 20, 2016 | Tomas F (tomasfra) | [Found LOCK's row](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fo16c/) of 197 frames |
| April 25, 2016 | Tomas F and symstym | Tomas F [found](https://www.reddit.com/r/UnfavorableSemicircle/comments/4gcmby/) that 789 and 790 both make BRILL 49999 lean, and used 1,579, two rows. symstym concluded in the same thread that the best alignment needs a fraction of a pixel |
| May 16, 2016 | Tomas F | [Found that 1,081 frames](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jk4ce/), two rows, suit BRINE better than one row |
| May 27, 2016 | Fiddlerblue | [Proposed the method](https://www.reddit.com/r/UnfavorableSemicircle/comments/4lb0yt/) for a FEND video: take its frame rate as a percentage of the others', "then apply the difference to the pixels" |
| June 2016 | Tomas F | [Laid out FOND](https://www.reddit.com/r/UnfavorableSemicircle/comments/4np1mi/) at 1,500 frames, which are 200 colors |
| November 22, 2019, at the latest | extra | [Noted](https://web.archive.org/web/20191122050719/https://www.unfavorablesemicircle.com/wiki/SECOND) that a clip of [[second|SECOND]] lasts 72 seconds and holds 1,800 frames, "which could only happen at 25 fps," although it is saved at 30 |
| November 2021 | noxxy | Noticed on the community's Discord that one copy of HARVEST ran at 15 frames a second and another at 14.88, and thought saving had changed it |
| December 23, 2026 | This project | The exact sizes on this page, and JALVINSACH's and RAPID's on December 24. No earlier calculation was found |
| December 24 and 25, 2026 | mnat | Published the sizes of DUAL, HARVEST, NODE, RUN, PORT and GEN, and then the speeds of the last five, LOCK and RELOCK as whole numbers ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `one_pixel_per_frame_integer_source_rates`) |

The rows of PORT, RUN and NODE with their repeats were found by extra, GEN's by Markio and COEF's by Mark Aardvark, and Mark America Great Again made the composite of CFO; the community wiki gives no dates. hellajt noticed that STEM and BROAD have a million frames.

<span id="which-ones-share-a-picture"></span>At their true sizes pictures can be compared pixel by pixel, which showed that BRILL 49999 is the top 50 rows of the [[shared-brill-picture|BRILL picture]] and BRINE the top 160. The test log has [[test-log-sizes#true-sizes|the first measurements]] and [[test-log-sizes#true-sizes-on-the-third-channel|those of the third channel]], and [[how-it-was-made|How the videos were made]] describes the whole process.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Scores, December 25, 2026.** The likeness was given with slow changes removed, 0.53 for PORT, and is now that of the brightness, 0.65, as on [[composites]]. The page also said that one row scores 0.12 or more everywhere but in GOLDEN, which on the old measure was wrong for JALVINSACH (0.06).
- **Squares, December 25, 2026.** The page counted nine squares among 17 rows, where the table has ten among 18.
- **DUAL and BRING, December 25, 2026.** Both were called likely. The evidence on their own pages supports very likely.
- **FEND's charts, December 23, 2026.** This page said that the three charts take turns, and later that each of 99 × 99 colors lasts three frames. The charts follow one another, and the three frames are three corners of a square in a net of 100 × 100 points.
- **JALVINSACH, December 24, 2026.** Its size was given as 500 × 500, likely. It is 1,000 × 250, which is proven.

</details>
