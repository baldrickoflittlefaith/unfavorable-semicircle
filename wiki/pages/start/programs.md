---
title: Programs that made the videos
names: ["blender#blender", "audacity#audacity", software]
also: {research: }
tags: [computer file as sound, game file, Blender, chosen at random]
order: 5
summary: "Which computer programs were used for which videos, and by which trace this is known. Proven: the 3D program Blender for the shape of BREADTH, the sound editor Audacity for the sound of LOCUS, and Microsoft's .NET for the selection of the sounds in eight series on Twitter. Blender is very likely or likely for ten other shapes. The program that made the frames is unknown."
sources: [3D_Composite, LOCUS, NEO]
evidence:
  - analysis/programs-page/walk/cullet_order.py | the program on this page: CULLET's small faces against five orders
  - analysis/programs-page/walk/cullet_order.txt | its output
  - analysis/programs-page/walk/same_rule.py | checks its orders against the rule read in Blender's source
  - analysis/3d-page/v2/versions.py | draws the versions of Blender beside the dates of the videos
  - analysis/3d-page/v2/versions.txt | the dates of posting
  - analysis/3d-page/v2/claims.tsv | the statements of this page and of the page on 3D composites, each with its check
  - analysis/programs-page/walk/versions.py | an earlier drawing, which lists the source of each date
  - analysis/programs-page/walk/claims.tsv | the earlier list of statements
  - analysis/breadth-steps/compare.txt | BREADTH's edges against Blender's list
  - analysis/breadth-steps/lead_seeds.txt | the same with other random selections
  - analysis/cullet-page/two_counts.txt | CULLET's corners against Blender 4.2.23
  - analysis/point-page/orders.txt | POINT's faces against Remesh and other orders
  - analysis/dual-faces/claims.txt | STEM's discs against lists written by two versions of Blender
  - analysis/dual-faces/match.txt | FEND's squares against Remesh
  - analysis/dual-faces/control-fend.txt | Blender's own list, sent through a video
  - analysis/remesh-order/fit.txt | LOCUS's squares against Remesh and other orders
  - analysis/slim-mesh/lead_check.txt | SLIM's surface, checked from the finished list and the videos
  - analysis/holdout-page/join_order.txt | the order of the 23 blocks of HOLDOUT
  - analysis/locus-dither/CHECKS.txt | the noise that Audacity added to LOCUS's sound
  - analysis/locus-dither/lead_check.txt | four soundtracks of LOCUS calculated again, with and without that noise
  - analysis/resampler/CHECKS.txt | where the slowed sounds end, against 13 methods
  - analysis/resampler/rules.txt | the curves of the 13 methods
  - analysis/resampler/brine.txt | BRINE 0 against them, and the methods that cannot be told apart there
  - analysis/resampler/lead_check.txt | the upper edge of the sound in eleven BRINE videos
  - analysis/stretching/undo.txt | the joins in NEO and FORM
  - analysis/piece-lengths/CHECKS.txt | the length of the pieces against 17 rules
  - analysis/sn-clock/lead_check.txt | samples of ⊕BELT that are read as bytes of files
  - analysis/sn-clock/lead_check_rate.txt | the same for ⊕RATE
  - analysis/how-made/timeline.py | an earlier drawing of the dates, with their sources
  - analysis/mnat-repo/solids/locus_mirror.txt | LOCUS's eight copies against the tool Mirror
  - analysis/harvest-bands/CHECKS.txt | the dark bands of HARVEST
  - analysis/holdout-source/CHECKS.txt | the noise in the silent stretches of HOLDOUT's sounds
  - analysis/blender-versions/CHECKS.txt | the versions of Blender compared
  - analysis/shotcut/by_product.txt | the rules of FFmpeg and Shotcut for a change of speed
---
No list of tools by the creator of Unfavorable Semicircle is known, and no project file or script has been found. The computer programs used for the videos were therefore identified from traces in the videos alone. The steps for which they were used are explained in [[how-it-was-made|How the videos were made]].

A program that made part of a video left a mark of its way of working in the pictures or the sound, and the table below lists these cases. Where the file of a program is played as sound, this shows only that the maker of the video had the file, and [these cases](#files-played) are treated separately. [Other programs](#programs-not-shown) are merely possible, because nothing in the videos points to them.

## Recognition of a program <span id="how-a-program-is-recognised"></span>

Some programs are recognized by the order of a list. A 3D model is stored as a list of flat faces, whose order is not fixed by the shape, so each program has its own. The videos send the list, one corner to a frame, and so keep the order.

Others are recognized by calculation. When a sound or a video is saved, the program rounds numbers and fills gaps by its own rule, and the result can be calculated and compared.

Saving a video changes it slightly, so the agreement is seldom complete. Each result is therefore given beside a **control**, the same measurement with a wrong order or another rule. An **alternative** is another program that would leave the same trace.

## Programs by work <span id="table"></span><span id="which-program-was-used-for-what"></span>

Remesh, Mirror and Un-Subdivide are tools of Blender. A subdivided face is one that was cut into smaller ones. Both are explained in [the section on Blender](#blender). The figures give the share of the list that agrees with the order of the program, unless stated otherwise.

| Work | Program | Trace, and agreement | Control | Certainty |
| --- | --- | --- | --- | --- |
| [[breadth|BREADTH]], shape | [Blender](#blender), a 3D program | Its random numbers chose corners, three times: [[breadth#the-random-selections|97.6% of 15,565 edges]] in order [@breadth-2] | One selection with other random numbers: at most 28.9% | Proven |
| [[cullet|CULLET]], shape | Blender | Order of small faces: [[cullet#it-was-very-probably-made-in-blender|256 of 256 corners]] [@cullet-7]. Also of a cube and of extruded blocks | Blender 4.2.23: 12. OpenSubdiv, a library in other programs: 14 | Very likely |
| [[point|POINT]], shape | Blender | Remesh, then small faces: [[point#the-two-tools|99.77% of the larger faces]] fit [@point-4] | Best other order: 87.8%. Shuffled: 8.3% | Very likely |
| [[stem|STEM]], eight discs | Blender | Order of small faces: [[stem#the-discs-and-blender|97.8 to 99.5%]] of the positions in five discs explained | Order of Blender 4.2.23: 11% | Very likely |
| [[fend|FEND]], shape | Blender | Remesh, applied to FEND's own chart: [[fend#how-the-two-were-compared|41.7% of 303,930 squares]] in order [@2] | Chart turned, mirrored or reversed: at most 2.1% | Very likely |
| [[slim|SLIM]], shape | Blender | Remesh: [[slim#the-surface|none of 2,148 neighboring pairs]] out of order [@slim-3] | Shuffled: about half | Very likely |
| [[locus|LOCUS]], shape | Blender | Remesh: [[locus#comparison-with-blender|98.5% of 242,050 squares]] fit [@locus-6]. Mirror: [[locus#the-eight-copies|all eight copies]] in its order and with its corners | Best other order: 83.6%. Shuffled: 0.7% | Very likely |
| [[fond#the-surface|FOND]], half of the picture | Blender | Remesh: 93.9% of 3,245 squares fit [@fond-3] | Best other arrangement of the axes: 69.0%. Shuffled: 25.9% | Very likely |
| [[harvest#in-3d|HARVEST]], dark bands | Blender | Remesh: 2 of 67 neighboring rows [[test-log-pictures#are-the-dark-bands-of-harvest-a-surface-in-3d|in the wrong order]] | 500 random orders: at least 23 | Very likely |
| [[moth#origin-of-the-sequence|MOTH]], color chart | Blender | A grid subdivided, split and subdivided again: all 2,509,056 places agree | Without the split: 50.0% | Very likely |
| [[dual|DUAL]], shape | Blender | Remesh, then Un-Subdivide: [[dual#blender|1.9% of pairs]] in the wrong order, 2.4% in the calculated list [@dual-7] | Another second tool: 25.6% | Likely |
| LOCUS, sound | [Audacity](#audacity), a sound editor, on Windows | Its faint noise, calculated in advance: [[locus#saved-with-audacity|likeness 0.996 to 0.997]] | Without the noise: at most 0.89. Other random numbers: 0.86 | Proven |
| [[holdout|HOLDOUT]], the long sound from which the letters were cut | Audacity | [[holdout#the-file-behind-the-noises|The same kind of noise]] in its silent stretches; nine measured shares differ by at most 0.010 | Other kinds of noise: 0.093 or more. SoX and FFmpeg offer this one too, but not by default | Very likely |
| Other files played as sound | Audacity | Its import window [offers all seven formats](#audacity) in which they were opened | Other programs read them too | Likely |
| LOCUS, [[brine|BRINE]] and two other slowed sounds | [Audacity or SoX](#libsoxr) | The pitch at which the sound ends is that of the method libsoxr | 13 methods compared | Method proven for LOCUS, very likely for the others |
| [[golden|GOLDEN]] and two disputed works, sound | [Not shown](#slowing-without-a-change-of-pitch); Audacity can do it | Pieces of a fixed length, as laid by the library SoundTouch | 17 rules compared, one fits | Method very likely |
| BRINE and [seven other works](#change-of-speed), change of speed | [Not shown](#change-of-speed); FFmpeg can do it | The rule by which frames are repeated or left out | Shotcut's rule was compared in six and fails in five | Rule likely |
| Eight series on Twitter, and the titles of April 10, 2016 | [.NET](#dotnet), Microsoft's platform for programs | Its random numbers give [[posting-machine#random-numbers|56,682 of 56,683 entries]] in the lists of sounds; two saved clips differ | Starting numbers are steps of the Windows clock, in all eight | Proven |
| Short clips, posting | [A script](#posting) | Fixed pauses, day and night | Posting by hand not measured | Very likely |
| HOLDOUT, order of the sound | [Unknown](#joined-files) | Numbered files, joined in the order of their names: all 23 blocks [@holdout-3] | 100,000 random orders: at most 8 | Very likely |
| Frames and dots, in all works | [Unknown](#programs-not-shown) | None found | – | Unknown |

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]]. "Proven" means that every other explanation considered fails, "very likely" that one is far better than the others but a step cannot be checked, and "likely" that an alternative remains open. Most of STEM's ball also follows the order of Remesh, which is graded likely.

## Blender

[Blender](https://www.blender.org/) is a free program for making 3D models. Five of its tools account for most of the traces. **Subdivision** divides each face into four smaller ones, once or several times, and rounds the shape. **[Remesh](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/remesh.html)** builds a surface again from small squares. **Mirror** adds a reflected copy. **[Un-Subdivide](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/decimate.html)** merges small faces again. **[Select Random](https://docs.blender.org/manual/en/latest/modeling/meshes/selecting/random.html)** picks corners by chance, from a calculated sequence of random numbers.

In CULLET each larger face was subdivided three times, into 64 small ones. The order in which they are sent is that of Blender's older versions:

::image analysis/cullet-page/walk/small-faces.png | Order of the 64 small faces into which one larger face is cut, with numbers for the first 16 in the list. The left panel shows the order in CULLET and in Blender 2.79b, which this project ran. The right panel shows that in Blender 4.2.23, a version of years later, which is different

[A short program](#repeating-one-result) finds this order in the public video. The shapes are shown and described in [[3d-composites#the-known-shapes|Composites in 3D]].

Another program that contains the same code would write the same list, and no order can exclude it. How far this limits the conclusion depends on the work:

- **BREADTH.** The alternative program would also need Blender's random numbers, in three selections. No such program is known, and the use of Blender is proven.
- **CULLET, POINT, STEM, LOCUS and MOTH.** The alternative program would have to copy two or more of Blender's tools. No such program is known, but closed programs were not tested. In LOCUS one property does not fit, because its squares [[locus#comparison-with-blender|gather in clumps]] that no list made in Blender reproduced.
- **FEND, SLIM, FOND and HARVEST.** Remesh is the only trace. Its method is by Tao Ju, whose own program PolyMender [could not be obtained](/wiki/file/analysis/blender-remesh/CHECKS.txt), so no alternative was tested. POINT and LOCUS, which show Remesh together with another tool of Blender, support Blender here too.
- **DUAL** is graded lower, because it [[dual#blender|did not meet two criteria]] set beforehand. The calculated number of triangles is 4.9% too low in half of the object, where 3% had been allowed, and a second measurement differs by 11.6%, where 9.2% had been allowed.

<details class="data" markdown="1"><summary>Why FEND's share is low <span id="fold-why-fend-s-share-is-low-and-links-to-the-tests-in-the-log"></span></summary>

FEND's 41.7% is close to the most that can be expected. Its squares are as small as the errors of the video, and Blender's own list, sent through a video by this project, reaches 52.5%.

The test log has entries on [[test-log-colours#which-steps-in-blender-made-breadth|BREADTH]], [[test-log-colours#does-blender-give-cullets-list-of-faces|CULLET]], [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|POINT]], [[test-log-colours#are-stems-discs-subdivided-squares-from-blender|STEM]], [[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|FEND]], [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|SLIM]], [[test-log-colours#is-locus-a-list-of-faces-from-blenders-remesh|LOCUS]] [[test-log-colours#which-tool-made-duals-list-of-triangles|DUAL]] and [[test-log-pictures#are-the-dark-bands-of-harvest-a-surface-in-3d|HARVEST]].

</details>

## Audacity

[Audacity](https://www.audacityteam.org/) is a free sound editor that can open any file as if it were a sound. When it saves a sound, it adds a very quiet noise, called **[dither](https://en.wikipedia.org/wiki/Dither)**, to hide the errors of rounding. The noise is made of random numbers, which a computer calculates one after another, so that all of it can be calculated from the right rule and starting number. For LOCUS, files were opened as sound, saved by Audacity and opened again, so the dither itself can be read from the sound:

::image analysis/locus-page/v4/table-steps.png | Six bytes on their way to LOCUS 6. They belong to a table that many programs contain and that can be calculated from a formula. In step 2 Audacity adds its dither, here at most 3 up or down. In step 3 the calculated values (rings) lie on the values heard in the video (dots). WAV is a common format for sound files, and A-law a telephone format. Each value was saved as two bytes, hence twelve dots

In the nine soundtracks that play `libcef.dll`, 42,448,938 values of dither were calculated from one starting number, and 83 to 94% are read as calculated [@locus-14]. With the random numbers shifted by one place, the share is 26 to 28%. The whole sound of [[locus#saved-with-audacity|four videos]] was then calculated for 8 seconds each. Its [[words#term-match-correlation-or-likeness|likeness]] to the video is 0.996 to 0.997, whereas without dither it is 0.83 to 0.89 [@locus-15].

[SoX](https://en.wikipedia.org/wiki/SoX) and [FFmpeg](https://ffmpeg.org/), two other programs that save sound, make the noise from other random numbers and in other blocks, and do not fit. A changed copy of Audacity would fit, but would still contain Audacity's code. Audacity is therefore proven for LOCUS. It takes its random numbers from the system, and these follow the rule of Microsoft's C library, so the computer ran Windows ([[test-log-files#which-program-saved-the-wav-file-heard-in-locus|details of the test]]).

The other files played as sound were opened in seven **number formats**, rules for turning bytes into heights of the wave. One window of Audacity [[audio-composites#the-program-that-may-have-been-used|offers all seven]], but SoX and other programs read them too and would leave the same sound. Audacity is likely because it was used for LOCUS.

## The method of slowing <span id="libsoxr"></span><span id="libsoxr-a-method-of-slowing"></span>

Most files were played slowly, some at only 180 bytes a second. A sound file needs tens of thousands of values a second, so a program must calculate those between. Each method of doing so fades out the highest pitches a little differently. Its mark is the pitch at which half the power is lost, given here as a share of the highest pitch that the bytes can hold. For **[libsoxr](https://sourceforge.net/p/soxr/wiki/Home/)**, the library that Audacity uses when it saves a sound, it is 0.950.

LOCUS is proven to fit that best [@3]. BRINE 0, one noise of [[season-15-files|season 15]], a set of clips of August 2015, and the program of the game Hearthstone in [[lock|LOCK]] very likely fit it too. The program of the game Doom 3, also in LOCK, fits none of 13 methods.

SoX contains the same method. LOCUS fits one special setting of it, and the other three sounds its ordinary setting, so the mark identifies the method but not the program. FFmpeg's method fits none of them ([[test-log-files#do-brine-lock-and-the-fire-effect-end-where-audacitys-resampler-ends|details of the test]]).

<details class="data" markdown="1"><summary>How the methods of slowing were compared <span id="fold-the-five-sounds-the-measured-curves-beside-those-of-four-met"></span></summary>

| Sound | Half power at | Methods that fit, of 13 |
| --- | --- | --- |
| LOCUS | 0.950 | Only libsoxr at its best quality (proven) |
| LOCK, the program of the game Hearthstone | 0.950 | libsoxr, or the ordinary setting of SoX (very likely) |
| BRINE 0 | 0.947 | The same (very likely) |
| Season 15, one noise | 0.942 | The same (very likely) |
| LOCK, the program of the game Doom 3 | 0.803 | None |

::image analysis/resampler/resampler_edges.png | Measured strength (dots) beside calculated curves (lines) for five sounds and a control. Half power is −3 decibels (dB). Pitch is given as a share of half the value rate, the highest that the bytes can hold. In the control, made by this project (lower right), BRINE's text slowed by FFmpeg follows FFmpeg's curve. In the fire effect and LOCK, the dots beyond the edge are sound that remains there

- **Controls.** Known sounds were put through the 13 methods and then measured in the same way. The right method was named in 13 of 13 cases for LOCUS, the noise of season 15 and Hearthstone, in 10 for BRINE and in 11 for Doom 3. The errors are between neighboring methods.
- **Closeness.** In LOCUS libsoxr at its best quality misses the measured curve by 0.05 decibels, and at its next quality by 1.96. The decibel is a unit of loudness; half the power is a loss of 3.
- **Methods not told apart.** For the other three sounds these are [libsoxr's best and high quality, the second of which is the ordinary setting of SoX](/wiki/file/analysis/resampler/rules.txt), and the medium setting of SoX. In BRINE 0, where only 3 seconds could be measured, the control also failed to separate [libsamplerate's best quality](/wiki/file/analysis/resampler/brine.txt), although it fits less well: it misses by 0.70 decibels, and libsoxr by 0.20.
- **More of BRINE.** Eleven further videos [end at 2,367 to 2,386 vibrations a second](/wiki/file/analysis/resampler/lead_check.txt), where libsoxr's best quality gives 2,376 and libsamplerate's 2,402.

</details>

## Sound changed in short pieces <span id="slowing-without-a-change-of-pitch"></span><span id="changes-of-speed-or-pitch-in-short-pieces"></span>

A sound that is played more slowly becomes lower. A program can avoid this by cutting the sound into short pieces and playing parts of them again, or leaving parts out to make it faster. The length of the pieces is the trace. In GOLDEN, [[neo|NEO]] and [[form|FORM]] it is about 5,160 **samples**, the single values of the sound.

Of 17 rules compared, [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|one fits all three]]: that of the library [SoundTouch](https://www.surina.net/soundtouch/) in versions 1.4 to 1.9.2, which Audacity contains from 2.0.6 to 3.2.0 [@golden-19]. SoundTouch 2, SoX, FFmpeg and older versions of Audacity give other lengths. The method is very likely. The program is not shown, because others contain the same library, and Audacity was not run.

<details class="data" markdown="1"><summary>The pieces in the four works, the change that fits each, and who noticed it</summary>

Two members of the community, ben's fractals and Chris, noticed the likeness of NEO and of FORM to Audacity's method. [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|The test]] agrees.

| Work | Trace | What fits |
| --- | --- | --- |
| [[golden#the-sound|GOLDEN]] | Undone, a new piece begins every [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|5,156 to 5,161 samples]]. In the video, [27.29225 joins a second](/wiki/file/analysis/piece-lengths/golden_rate.txt) | Pitch raised by 20.10 semitones at 48,000 samples a second: 27.292253 joins |
| [[neo|NEO]], on a disputed account | [8.54701 joins a second](/wiki/file/analysis/piece-lengths/lead_check.txt) | Slowed by a change of tempo of −93.29% at 48,000 samples a second |
| [[form|FORM]], on a disputed account | 8.54649 joins a second | The same method at 44,100 samples a second. The change, −76.361%, is not a round setting |
| [[retio|RETIO]], in a layer under its song | [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|Joins every 1,853 samples]] | The same method, at every tempo from about double speed up, so the amount is open. SoX at 1.67 times gives this length too |

One criterion was not met. The rule also states from which place in the sound each piece is taken, and it gives 39% of the places in NEO and 6 to 7% in FORM, where 70% had been required. Saving a sound can blur this trace, so the result is clear evidence neither for the rule nor against it.

A twelfth of an octave is a semitone, the step from one piano key to the next. Audacity asks for semitones with two decimals, so 20.10 is a setting that a user could type. In [[sqen|SQEN]] joins stand 3,839.36 samples apart, and no rule for that length is confirmed.

</details>

## Change of speed of the pictures <span id="change-of-speed"></span>

Many pictures were made at one speed and saved at another, so frames were repeated or left out. Which ones depends on the program. The rule of the video converter FFmpeg, in its versions 2.8 and 3.4 of 2015 and 2017, [[test-log-files#were-any-of-the-videos-made-with-shotcut|fits]] BRINE, [[brother|BROTHER]], HARVEST, FOND, DUAL and ⊕BELT. That of the video editor Shotcut fails in all of these but HARVEST. FFmpeg's rule also gives the pixels lost in [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|BREADTH and CLEAN]], where Shotcut's was not tested [@4].

The identification of the rule is graded likely only, because it was read and not run, and the first fit was not predicted. [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|A later test]] found it again in BRINE and BREADTH by one of two measures set beforehand; the other could not tell it from its nearest neighbors. The program is not shown, because the rule is a plain rounding that others may share. Both rules fail in LOCK, RELOCK and BRILL 49999, where [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|YouTube likely made the change]].

<details class="data" markdown="1"><summary>The fit of the two rules, work by work</summary>

| Work | FFmpeg's rule | Shotcut's rule |
| --- | --- | --- |
| BRINE, 16 videos: likeness to complete copies of the pictures, posted in 2022 | [0.982 to 0.996](/wiki/file/analysis/shotcut/by_product.txt) | 0.70 to 0.89 |
| BROTHER, 33 files: changes of color at a wrong frame | Under 1%, in 16 files only if moved by one frame | 12 to 31% |
| FOND, 8 files: the same | Under 0.1% | 100% |
| DUAL and ⊕BELT, 35 files: the same | Under 0.1% | 98 to 99% |
| HARVEST: the same | 0.1% | 0.1% |
| LOCK: the same likeness | [0.69](/wiki/file/analysis/speed-origin/rules.txt) | 0.97. The rule seen in YouTube's copies gives 0.99997 |

- **Chance.** A rule taken at random would fit BROTHER in 1 case of 30, HARVEST in 1 of 15, and DUAL and ⊕BELT in 1 of 2.
- **HARVEST's sound** has one channel, where Shotcut normally writes two.

</details>

## Posting and joining

<span id="posting"></span><span id="a-script-for-posting"></span>The short clips were very likely posted by a script. On Twitter they came at a fixed pause, 39 to 40 seconds in [[posting-machine|a stretch of the series NIL]]. The wait [[test-log-files#how-long-did-the-script-wait-between-two-clips|was changed several times]], between 0.6 and 109 seconds. Where a number is missing, the pause is nearly always twice as long, as if a clip had taken its turn and failed. The clips of [[brill|BRILL]] on YouTube came about 21 seconds apart, day and night. A person would hardly keep such times, but [[posting-machine#three-posting-apps|posting by hand]] was not measured.

<span id="dotnet"></span>In eight series on Twitter, from [[el|EL]] in March 2016 to POINT in January 2017, the sound of each clip was selected by `Random`, the random number generator of [.NET](https://en.wikipedia.org/wiki/.NET_Framework) [@5]. It was started from the clock that counts the milliseconds since Windows was started. The program that prepared the sounds therefore ran on Windows and .NET. Its language and name are not known. mnat first published that the titles of April 10, 2016, follow the clock, and this project identified the generator. The page on the posting program gives [[posting-machine#random-numbers|the rule, the starting numbers and the check]].

<span id="joined-files"></span><span id="numbered-files-joined-by-name"></span>The sound of HOLDOUT spells [[poem|a poem]], one noise a second. Its 23 blocks of about 240 characters are played in this order: 0, 1, 10 to 19, 2, 20, 21, 22, 3 to 9. A computer that sorts numbers as text puts them so, because "10" comes before "2". A script would give this order, and so would a person who opened all the files at once ([[test-log-files#what-are-holdouts-one-second-pieces-and-do-they-hold-anything|details of the test]]). Each file very likely held [[holdout#files-of-250-characters|250 stored characters]], a round number that suggests a script. [[test-log-soundtracks#were-other-soundtracks-or-pictures-joined-from-numbered-files-in-the-wrong-order|A search]] of 116 long soundtracks and 61 pictures found no second case. It would have found most joins of equal files of a few seconds, but few of two minutes, and the order itself only with some hundreds of files or where passages return.

## Files that are only played as sound <span id="files-played"></span>

A file heard in a video shows that its maker had the file, but not that the program was started or used for the video. The files identified belong to the games Hearthstone and Doom 3 (both very likely), *Unreal Tournament* and *Command & Conquer 3*, to the Unreal Engine for making games, to Microsoft Silverlight and Oracle's JavaFX, to [Shotcut](https://www.shotcut.org/) and to Windows itself. [[audio-composites#known-cases|The table of files played as sound]] gives every case with its evidence and certainty.

<span id="shotcut"></span>Shotcut alone among these programs is a video editor. [[test-log-files#which-file-holds-the-rows-of-brine-12|Eleven minutes of BRINE's sound]] follow the copy of `Qt5WebKit.dll` in Shotcut 15.09 (September 2015) and 16.05 (May 2016); version 15.08 and the official builds have another. Shotcut was therefore likely on the maker's computer, unless another program brought the file. No video is known to have been made with it. [Its rule](#change-of-speed) for a change of speed fails in eight works; most others cannot be tested.

<details class="data" markdown="1"><summary>The files whose version or date is known, beside the videos in which they are heard</summary>

| File | Version and date | Heard in, first posted |
| --- | --- | --- |
| `Hearthstone.exe` | Build 8834 or 9166, [[lock#the-program-of-hearthstone|current]] from May 13 to July 22, 2015 | LOCK, July 18, 2015 (very likely) |
| `DOOM3.exe` | 1.3.1 or nearly identical, built January 16, 2007 | LOCK, July 18, 2015 (very likely) |
| [[season-15-files#one-is-unreals-fire-effect|Files of the Unreal Engine]] | Version 4.7, of February 2015, or close to it: very likely | Season 15, August 10, 2015 |
| `jfxwebkit.dll` | Java 8 update 66, of October 2015: likely | [[brill-49999|BRILL 49999]], February 26, 2016 |
| `Qt5WebKit.dll` | 5.5.0; the copy in Shotcut 15.09, of September 2015, and 16.05: likely | BRINE, May 16, 2016 |
| `libcef.dll` | 3.2272.2029, built February 12, 2015 | BRINE, May 16, 2016 |
| `libcef.dll` | 3.2623.1395 | LOCUS, November 16, 2016 |
| `agcore.dll` and three other libraries of Silverlight | 5.1.20513.0, July 2013 | [[broad#silverlight|BROAD]], March 30, 2017 |
| A Blueprint of the Unreal Engine, a program drawn as boxes | [[belt#unreal|4.8 to 4.10]]: likely | ⊕BELT, May 17, 2017 |

</details>

## Programs without a trace <span id="programs-not-shown"></span>

No trace of a program was found in the frames and the dots. A script is possible, and so is [[theories#made-with-max|Max]], a visual programming language that notunlikethewaves suggested in February 2016, but no trace of Max was looked for. The Twitter account of 2022, which [[answers-tested|likely belongs to the creator]], named no program.

<details class="data" markdown="1"><summary>Six steps of the work whose program is unknown <span id="fold-six-single-steps-whose-program-is-unknown-from-model-to-colo"></span></summary>

- **From the model to colors.** STL, a common file format for 3D models, lists faces in the same way as several of the videos, but its use is only possible.
- **The picture in BREADTH's hues.** [[breadth#a-second-picture-in-the-hues|The replaced hues]] could come from Blender, the picture editor GIMP or a script.
- **The orange layer of MUL.** The Twitter series [[mul|MUL]] likely has a flat orange layer, laid on with a blend that image editors call "difference". The editor used is unknown.
- **DIAGONAL's triangles.** The list of [[diagonal|DIAGONAL]] runs over its surface twice, as Blender's tool Triangulate writes it. Other programs were not compared.
- **The poem's page.** The program that laid the poem on a wide page is unknown.
- **The tiny writing in [[golden#the-text|GOLDEN]] and [[harvest#the-sentence-about-art|HARVEST]].** The typeface is Verdana (proven for GOLDEN, likely for HARVEST), which comes with Windows and macOS. Five programs and libraries, Java 2D, cairo, Pango, Firefox and Pillow, [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|draw both lines equally well]], so none is identified.

</details>

## Versions and dates <span id="dates-of-the-files-and-programs"></span><span id="dates-and-versions"></span>

A video cannot be older than the program or file used for it. No date found contradicts this:

::image analysis/3d-page/v2/versions.png | The days on which eleven works were posted (orange), beside the times for which each version of Blender was the newest. "Fits" names the versions of that period whose code agrees with the work. Where two are named, they cannot be told apart

BREADTH was posted after its version of Blender had been replaced. Its first cube has the order of versions 2.74 to 2.77a. The order of 2.73 and earlier fits almost as well (95.5% against 96.0% of the edges), but those versions had no numbered selections. Its random selections are numbered 1, 2 and 4, and of these versions only 2.77a counts by itself. Version 2.77a is therefore likely. Either it was still in use, or the model was older than the video.

<span id="later-versions"></span>The tests used later versions than the creator can have had. Blender 2.79b is of March 2018, and 4.2.23 of years later. A later version can stand in where the code that sets the order is unchanged. By the public source code this holds for Remesh from 2.77a to 2.79b and for the small faces from 2.76b to 2.79b [@6]. BREADTH's cube, which did change, was entered in its older form. It is not established for DUAL's second tool, nor for the extrusion in STEM and CULLET. This project only read the older versions and did not run them; mnat reports runs in 2.78c for LOCUS, DUAL and MOTH. Audacity's dither was calculated from its published code.

<details class="data" markdown="1"><summary>The comparison, tool by tool</summary>

- **Dates.** The shapes were posted between May 2016 and June 2017. Version 2.79b is [[breadth#version-evidence|dated March 23, 2018]], and 4.2.23 is later still.
- **Remesh.** [The file is identical](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) in 2.77a, [[fend#how-the-two-were-compared|current when the first of these series was posted]], 2.78c and 2.79b.
- **Small faces.** [The function is the same](/wiki/file/analysis/blender-versions/subdivision.txt) from 2.76b to 2.79b.
- **BREADTH.** The random selection is [[breadth#version-evidence|identical]]. The cube, which 2.78 lists in another order, was entered by hand in its older form.
- **Version 4.2.23** keeps [the order of Remesh](/wiki/file/analysis/remesh-order/source.txt), but not that of the small faces or of [Un-Subdivide](/wiki/file/analysis/dual-faces/oldnew.txt).
- **Un-Subdivide (DUAL)** [differs only in names](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) between 2.77a, 2.78c and 2.79b. The smaller functions it calls were not compared.
- **New cube.** Its faces [were listed in another order](/wiki/file/analysis/breadth-steps/versions.txt) from 2.78 on. BREADTH has the older cube, CULLET and [[stem#half-a-cube|STEM's half cube]] the newer. The order shows when a cube was made, since a saved cube keeps it in a newer version.
- **Extrusion (CULLET, STEM)** was read in 2.78 and run in 4.2.23 and, for CULLET, [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|in 2.79b]]. There 29 of CULLET's 36 parts were rebuilt with their larger faces in the same order. The versions 2.78 and 4.2.23 were [[cullet#it-was-very-probably-made-in-blender|not compared line by line]].

[[test-log-colours#which-versions-of-blender-can-stand-for-one-another|The full comparison]] lists every tool.

</details>

<details class="data" markdown="1"><summary>Table: which versions of Blender and Audacity fit each work</summary>

| Work, first posted | Versions that fit | Ground |
| --- | --- | --- |
| FEND, May 26, 2016 | Blender 2.77a, the newest at the time, fits. Older ones were not compared | The order of Remesh is [[test-log-colours#which-versions-of-blender-can-stand-for-one-another|the same in 2.77a, 2.78, 2.79b and 4.2.23]] |
| FOND, June 11, 2016 | 2.77a, the newest at the time | The same |
| HARVEST, October 10, 2016, dark bands | 2.77a and 2.78 | The same |
| SLIM, October 11, 2016 | 2.77a and 2.78 | The same |
| LOCUS, November 16, 2016 | 2.77a and 2.78 | The same for Remesh. mnat ran Mirror in 2.78c |
| LOCUS, sound | Audacity [[locus#saved-with-audacity|2.0.6 to 2.1.2]], which cannot be told apart | The code for the dither is the same in all of them |
| BREADTH, December 5, 2016 | Blender 2.77a, of April 7, 2016: likely | [[breadth#version-evidence|The cube and the numbers of the selections]]. Alternatives: 2.77 with typed numbers, or an older file opened in a newer version |
| STEM, December 7, 2016 | Before 2.80. If a part of its ball is half a cube, [[stem#the-version|2.78 or later]], of September 2016 | The discs fit every version compared, 2.76b to 2.79b |
| MOTH, January 28, 2017 | 2.78 | The grid was run by mnat in 2.78c; other versions were not compared |
| POINT, January 29, 2017 | 2.77a and 2.78 | [[point#the-two-tools|Both orders]] are the same from 2.77a to 2.79b |
| DUAL, March 19, 2017 | 2.77a and 2.78, as far as compared | The code of the second tool [[dual#blender|differs only in names]] between 2.77a and 2.79b. The functions that it calls were not compared |
| CULLET, about June 19, 2017 | 2.78: likely | [[cullet#the-version|Its cube]] has the order used from 2.78 on. The next version, 2.79, appeared in September 2017, three months after the video |

The window of Audacity opens with File > Import > Raw Data. Version 2.1.0, of 2015, [offers every format](https://github.com/audacity/audacity/blob/Audacity-2.1.0/src/import/ImportRaw.cpp) that the library libsndfile can [read without a header](https://github.com/libsndfile/libsndfile/blob/1.0.28/src/raw.c), 14 in all.

</details>

<details class="data" markdown="1"><summary><span id="settings-and-by-products"></span>Settings that were chosen, default settings and by-products</summary>

A setting that was changed is evidence of the creator's intention, whereas a default setting or a by-product is not.

| Feature | Origin |
| --- | --- |
| BREADTH's turns in 16 steps, and selections of 50% | Default settings of Blender |
| Its random selections 1, 2 and 4 | Likely numbered by Blender itself, which raises the number at each use. Number 3 left no trace and was perhaps undone |
| Remesh's scale of 0.9 in FEND and in one disc of STEM | Default setting |
| Remesh's fineness, given as the number of times that the space around the object is halved: 5 in STEM's disc, 5 in POINT, 7 in LOCUS, 8 in FEND and DUAL | Chosen by the user, at least two of the three values |
| The second turn of BREADTH about another axis, and its deleted regions | Chosen by the user |
| BREADTH shows 90 of every 102 entries of its list | As if a list played at 34 a second had been saved at 30 |
| Corners sent twice | By-product, very likely: a list of triangles repeats the corners that two of them share |
| Icons, a cube, a ball and a star in LOCK's sound, and their mirroring | By-product: they lie in the two programs, stored from the bottom row up, as Windows does, and are played backward |
| [[harvest-sound#the-four-pointed-shapes|Four-pointed shapes]] in HARVEST's sound | By-product of the number format, very likely: its two 4-bit parts start again whenever they are full, so a plain tone draws lines like those on a map of heights |
| Two programs at different speeds in LOCK, 1,500 and 1,468 bytes a second | Chosen separately, by a person or a script |
| Speeds of 100, 300 and 5,000 values a second | Chosen by the user |
| The words in CLEAN, and the poem | Chosen: they are the content of a text file |
| Lengths of exactly 1,000,000 frames (FEND, STEM), of 769 × 769 points (DUAL) and of 722 × 722 frames (CULLET) | Chosen by the user |

</details>

## Repeating one result

This program tests the order of CULLET's small faces in about two minutes. It requires [[repeat#requirements|Python, numpy and ffmpeg]], but not Blender.

1. The video, 236 MB, is downloaded with `python3 get_files.py files.tsv CULLET`. Both files are on the page [[downloading|Downloading the videos]].
2. The program below is saved as `cullet_order.py` and started with `python3 cullet_order.py` and the name of the video.

::data analysis/programs-page/walk/cullet_order.py | The program `cullet_order.py`

Of CULLET's roughly 1,300 larger faces it finds 1,237 in the order of Blender up to version 2.79, and none in four other orders [@1]. Similar programs exist for [[repeat#the-order-of-blender|STEM]] and [[repeat#breadth|BREADTH]].

<details class="data" markdown="1"><summary>The full output, and what it means</summary>

```
521284 frames, 86880 small faces
larger faces listed in this order (CULLET has about 1,300), and the smallest miss anywhere:
   Blender up to 2.79          1237   0.03
   OpenSubdiv                     0   0.57
   cut in four, corner first      0   0.54
   plain rows                     0   0.56
   Blender's, shuffled            0   0.56
```

The 64 small faces of a larger one have 256 corners but only 81 different points, because neighbors share corners. Each order determines which corners are the same point, and so which colors must be equal. The **miss** is their distance, in sides of a small face. An order fits a larger face if it misses by less than a quarter of a side. OpenSubdiv, which has 14 of 256 corners in place, therefore fits no whole larger face. The limit was chosen after the result was seen, but no other order comes under half a side.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **SoX.** The page said that SoX has the method of slowing in one of its settings. That is right for LOCUS only. BRINE, season 15 and LOCK fit the ordinary setting of SoX as well.
- **Short pieces.** The page said that the length in GOLDEN, NEO and FORM is that of Audacity. It is that of one library, in the versions named above.
- **The speed of the pictures** was listed as a step without any trace of a program. The fit of FFmpeg's rule was in the test log.
- **LOCUS's control.** The nearest rival was given as another starting number, 0.86. The sound without any dither comes closer, up to 0.89.
- **Blender 2.78** was given the date September 29, 2016. No source for the day is recorded, only for the month.
- **HOLDOUT's sound** was listed with an unknown program. The program that joined the pieces is unknown; the long sound from which they were cut was very likely saved with Audacity.
- **LOCUS** was described with "three tools of Blender" as the only ones that matter. Mirror is a fourth.
- **The table of files played as sound** repeated the page on that subject and is replaced by a list of dates.

</details>
