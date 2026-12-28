---
title: Older tests affected by newer results
tags: [method, tables and lists]
order: 13
section: test-log
summary: The {count:log} tests in the log up to December 26, 2026, checked against the results that came after them. {count:affected} rested on something outdated, and {count:waiting} of these is still open.
evidence:
  - analysis/reconcile/entries.tsv | the decision on each of the {count:log} entries, with its reason
  - analysis/reconcile/CHECKS.txt | the small tests made for this page, with criteria written first
  - analysis/reconcile/count.py | counts the decisions and lists log entries that have not been checked
---
Each test in the [[test-log]] was judged by what was known when it was made. Later results changed the size of some pictures, the speed of some sounds and the way the 3D shapes are read. This page lists the older tests that such a result touches, and what has to be done about each.

## Result

| Decision | Entries |
| --- | --- |
| Not affected | {count:unaffected} |
| The answer stands or was settled since; words or numbers were corrected | {count:needs words or numbers} |
| Must be run again, because its input or method is outdated | {count:run again} |
| Found nothing, and a newer method could now find something | {count:dead end reopened} |
| Run again since, with a newer method | {count:run again since} |
| **All** | **{count:log}** |

Of the {count:run again} that had to be run again, {count:repeated} have been, as stated [below](#run-again-since). Four of the {count:affected} affected entries changed their answer without a new test:

- The values found in [[locus|LOCUS]]'s sound, unknown at the time, were read later.
- [[root|ROOT]] is a set of 3D points, because its stored picture is that of LOCUS 12.
- The order of two of [[depth|DEPTH]]'s sounds, which had been called open, is known.
- Only [[cullet|CULLET]] had passed the test for faces. This no longer counts against faces in other videos, because the test missed [[stem|STEM]] and LOCUS.

[[dual|DUAL]]'s order was compared only with Blender 4.2.23, while CULLET and STEM follow the lists of versions before 2.80. The part of Blender that gives DUAL's box-by-box order [[test-log-colours#which-versions-of-blender-can-stand-for-one-another|sets the same order in 2.78, 2.79b and 4.2.23]], so that result stands. The lists of faces from other tools do differ between the versions. They were [[test-log-colours#which-tool-made-duals-list-of-triangles|compared with DUAL later]], in version 2.79b.

## Run again <span id="run-again"></span>

No entry is left in this list.

## Run again since <span id="run-again-since"></span>

| Entry | New test | Answer |
| --- | --- | --- |
| [[test-log-pictures#pictures-that-share-a-source|Pictures that share a source]] | [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|All pairs at their true sizes, the woven pictures separated]] | No new pair |
| [[test-log-pictures#do-other-pictures-share-scattered-pixels-and-what-is-the-grain|Do other pictures share scattered pixels, and what is the grain?]] | [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|All pairs at their true sizes, the woven pictures separated]] | No new pair |
| [[test-log-colours#are-any-videos-colours-text|Are any videos' colors text?]] | [[test-log-colours#are-any-videos-colours-text-at-one-value-for-each-true-pixel|The same at one value for each true pixel]], woven pictures apart | No further text |
| [[test-log-sizes#the-tiny-text-in-harvest-and-golden|The tiny text in HARVEST and GOLDEN]] | HARVEST at 700 wide, and GOLDEN without the pixels of its second picture | HARVEST's sentence holds. GOLDEN's did not in this test; a later drawing in Verdana settles it from the video (0.921) |
| [[test-log-colours#is-stems-shape-breadths-and-is-any-other-shape-sent-again-turned|Is STEM's shape BREADTH's, and is any other shape sent again turned?]] | [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|BREADTH's groups against Blender's lists of faces]] | BREADTH is thousands of edges, each turned in 16 steps. It is still not STEM's shape |
| [[test-log-colours#is-point-half-of-a-ball-and-do-its-colours-follow-a-path|Is POINT half of a ball, and do its colors follow a path?]] | [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|POINT against 21,486 lists from 331 shapes]], halved and thickened ones among them | Nothing found. The best list explains 30.7% |
| [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|POINT against 21,486 lists from 331 shapes]] | [[test-log-colours#is-point-a-list-of-faces-from-blenders-remesh|POINT against the order of Remesh]] | Very likely a Remesh list |
| [[test-log-colours#is-point-a-list-of-faces-from-blenders-remesh|POINT against the order of Remesh]], with one color for each clip | [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|The same with all 44 colors of each clip]] | A Remesh list of depth 5, not 6, then subdivided twice and cut off before its end |
| [[test-log-colours#does-blenders-remesh-give-the-order-of-dual-locus-and-fend|Does Blender's Remesh give the order of DUAL, LOCUS and FEND?]] and [[test-log-colours#does-the-real-blender-give-the-order-of-dual-locus-and-fend|the same with the real Blender]] | [[test-log-colours#is-locus-a-list-of-faces-from-blenders-remesh|LOCUS's squares, averaged over eight copies, against Remesh's list]] | Yes for the order and the corners of LOCUS, and [[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|for FEND]], which is Remesh applied to its own third chart. [[test-log-colours#which-tool-made-duals-list-of-triangles|For DUAL]] it is likely, with a second tool |
| [[test-log-files#which-files-are-the-season-15-noises|Which files are the season 15 noises?]] | [[test-log-files#can-the-bytes-of-a-file-be-read-from-the-gsm-clips|The bytes of the two clips played as phone sound]] | Not readable with the method tried |
| [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|Which soundtracks are others at a different speed?]] and [[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|What were NEO and FORM before they were stretched?]] | [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|All soundtracks, whole, at speeds up to 20 times]], with NEO and FORM as restored | ⊕RATE is ⊕BROTHER 16 slowed. REDLOC in HARVEST was found. Nothing for NEO and FORM |
| [[test-log-sound#is-goldens-sound-a-text-file|Is GOLDEN's sound a text file?]], listed below as a dead end until then | [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|The values without the repeated pieces]] | A Windows event log |
| [[test-log-dots#are-the-dots-in-golden-harvest-and-jalvinsach-dithering|Are the dots in GOLDEN, HARVEST and JALVINSACH dithering?]] | [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|The same at the true sizes, the woven pictures apart]] | No method named |
| [[test-log-dots#which-other-pictures-are-two-woven-together|Which other pictures are two woven together?]] | [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|The same at the true sizes, the woven pictures apart]] | None of the five more pictures |
| [[test-log-pictures#shapes-shared-by-the-numbered-pictures|Shapes shared by the numbered pictures]] | [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|The same at the true sizes, the woven pictures apart]] | No shared shape |
| [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|Are the other woven-in pictures made from pictures we hold?]] | [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|The same at the true sizes, the woven pictures apart]] | FMI, REVI, STRAND and BRING are not sources. Firm for STRAND only |
| [[test-log-pictures#undoing-a-colour-blend|Undoing a color blend]] | [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|The same at the true sizes, the woven pictures apart]] | None seen, but the test hardly works on these pictures |
| [[test-log-single-videos#do-brothers-edges-join-when-it-is-tiled|Do BROTHER's edges join when it is tiled?]] | [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|The layout without the 16 surplus colors]] | They join: left and right without a shift, top and bottom one pixel over or, nearly as well, without a shift |
| [[test-log-colours#are-duals-points-dithered-between-layers|Are DUAL's points dithered between layers?]] | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | Still no |
| [[test-log-pictures#other-pixel-orders|Other pixel orders]] | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | No new picture. Short videos remain weakly tested |
| [[test-log-pictures#subtracting-one-long-video-from-another|Subtracting one long video from another]] | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | Nothing beyond the known relatives |
| [[test-log-colours#are-the-other-3d-shapes-built-in-layers-like-dual|Are the other 3D shapes built in layers, like DUAL?]], listed below as a dead end until then | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | No, for six shapes. LOCUS cannot be told |
| [[test-log-colours#is-duals-object-symmetrical|Is DUAL's object symmetrical?]], also a dead end until then | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | No, as a whole |
| [[test-log-colours#are-dual-and-locus-meshes-from-unreals-starter-content|Are DUAL and LOCUS meshes from Unreal's starter content?]], also a dead end until then | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests with present inputs]] | No. Six further shapes match none of the 1,958 models either |
| [[test-log-sound#standard-signals-in-the-soundtracks|Standard signals in the soundtracks]], also a dead end until then | [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|Detectors tried on 18 real recordings, at 1/16 to 16 times the speed]] | None decoded |
| [[test-log-letters#a-message-in-el-ria-lee-or-april-10|A message in EL, RIA, LEE or April 10]], also a dead end until then | [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|The characters against the generator of .NET]] | No message: the generator selected them |
| [[test-log-files#which-other-soundtracks-are-computer-files|Which other soundtracks are computer files?]] | [[test-log-files#which-other-soundtracks-are-files-played-slowly|All 579 soundtracks at 20 to 8,000 values a second]] | The known files were found again, except QUOT. New were the values in BRINE, LOCUS, ROOT and SLIM 0. HULL and BROAD were found by [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|a later test]] |
| [[test-log-sound#letters-in-harvests-slowed-down-pattern-or-in-brine|Letters in HARVEST's slowed-down pattern, or in BRINE]], also a dead end until then | The 36 characters over HARVEST's decoded layer of 496 seconds (`analysis/reconcile/restored.py`) | No letter: 0.52 at best, 0.56 backward. Only 57.5% of the layer is readable |
| [[test-log-pictures#is-the-sentence-in-harvest-certain-to-its-last-character|Is the sentence in HARVEST certain to its last character?]] | [[test-log-pictures#which-version-of-wikipedias-article-is-written-in-harvest|The sentence drawn in DejaVu Sans]] | The usual reading fits in place. The shift found before came from the typefaces used |
| [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|Are the marks under Stabilitory Newing's bars text?]], for BELT and RATE | [[test-log-colours#what-links-the-marks-under-the-bars-of-belt-and-rate|The link between the marks, measured again]] | The link was traced to the compression |

The three entries that were unfinished at first are covered by the rows on Remesh and on season 15.

## Dead ends that could be reopened <span id="reopened"></span>

Eight of nine such entries were run again and stand in the table above. One is still open:

| Entry | What is outdated | What would settle it | Chance of change | Effort |
| --- | --- | --- | --- | --- |
| [[test-log-sound#on-off-bytes-in-other-sounds|On-off bytes in other sounds]] | Slots of 0.30 to 0.80 seconds were tried at normal speed. HARVEST, NEO, FORM and CLEAN are slowed by known amounts. A repeat on HARVEST and NEO at their original speeds decided nothing: its control failed, and NEO's 30 seconds are too short for the eight bytes that the test needs | A method that recognizes on-off bytes laid over these sounds, then the same test, with FORM and CLEAN as well | Little. The middle of HARVEST is a tone switched about once a second | Medium: a new script, light computing |

## Corrected without a new test <span id="corrected"></span>

| Entry | What was outdated | Change of answer |
| --- | --- | --- |
| [[test-log-colours#what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden|What are the colors in MOTH, FEND, DUAL, LOCUS, BREADTH and GOLDEN?]] | LOCUS was read at every second frame, as if each color were one point. A group of six frames is a square with four corners | No: the piece still repeats eight times |
| [[test-log-colours#is-root-a-set-of-3d-points|Is ROOT a set of 3D points?]] | ROOT was treated as a separate video. Its stored picture is that of LOCUS 12, which is a set of 3D squares | Yes: "likely" becomes certain |
| [[test-log-colours#was-cullet-made-from-a-moth-video|Was CULLET made from a MOTH video?]] | The entry was written before CULLET was known to be a 3D object of 86,880 faces | No: the answer is firmer |
| [[test-log-colours#what-is-cullet-built-from|What is CULLET built from?]] | The line on other videos: the test needs the exact group length and little noise. It passed over STEM (0.503) and LOCUS (0.51 to 0.55), both since shown to send squares | Yes: "no video met the criterion" is not evidence against faces |
| [[test-log-colours#how-are-locuss-eight-copies-related|How are LOCUS's eight copies related?]] | "Could not see" names a question that the next entry has answered | No |
| [[test-log-colours#what-order-are-the-points-of-the-3d-shapes-posted-in|What order are the points of the 3D shapes posted in?]] | "No other shape has a known order": STEM and CULLET now have one, from subdivision. LOCUS lists faces, not points | No for DUAL, LOCUS and FEND |
| [[test-log-files#which-file-is-locks-right-channel|Which file is LOCK's right channel?]] | The icon is given five sizes. Nine have since been found | No |
| [[test-log-files#do-the-disputed-accounts-share-the-accepted-ones-file-habits|Do the disputed accounts share the accepted ones' file habits?]] | "ROOT is LOCUS 12 recolored": the stored picture is the same, and only the color label differs. The withdrawn frame mark is already noted there | No |
| [[test-log-original#how-fast-was-each-season-posted|How fast was each season posted?]] | The entry stood on the page twice | No |
| [[test-log-pictures#is-depth-part-of-harvests-picture|Is DEPTH part of HARVEST's picture?]] | "First 162 rows, 0.845" came from stretching one picture. DEPTH is the top 172 rows less every 15th column | No |
| [[test-log-sizes#how-wide-are-the-third-channels-pictures|How wide are the third channel's pictures?]] | The widths count repeated frames. The entry "True sizes on the third channel" replaces them | No |
| [[test-log-sound#the-voice-in-other-long-videos|The voice in other long videos]] | Only normal speed was searched, and NEO was searched as posted, slowed 14.89 times. Repeated here on its restored 30 seconds: best 0.14 at normal speed and 0.46 at any speed from half to double, against 0.42 backward. A loud copy of the voice laid over it scores 0.76. [[test-log-sound#does-the-usual-voice-speak-in-a-long-soundtrack-at-another-speed|A later search]] of 164 soundtracks at a quarter to double speed found no new word either | No |
| [[test-log-sound#where-harvests-13-cs-fall|Where HARVEST's 13 Cs fall]] | The rows were taken as 750, and the plays of the two recordings were not known. Repeated here: 2 of 13 fall inside a play, where 1 to 6 are expected | No |
| [[test-log-sound#what-is-in-locks-two-channels|What is in LOCK's two channels?]] | "Mirrored and as a negative": the picture is mirrored because the file is played backward, and is not a negative | No |
| [[test-log-sound#drawing-the-pictures-in-locks-left-channel-again|Drawing the pictures in LOCK's left channel again]] | Two sizes of the icon; "a negative"; one byte of four drawn | No |
| [[test-log-soundtracks#harvests-repeating-pattern|HARVEST's repeating pattern]] | One value was taken from each 1/625 s, where there are eight. A later entry reads the whole layer | No |
| [[test-log-files#which-other-soundtracks-are-files-played-slowly|Which other soundtracks are files played slowly?]] | The content of LOCUS's values was unknown, and BRINE's program had no name. [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|LOCUS]] has since been read, and [[test-log-files#which-program-is-brines-64-bit-windows-program|a stretch of BRINE 0]] named | Yes: LOCUS's sound is Windows files, proven for nine of its twelve soundtracks |
| [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|Which pictures share a source, at their true sizes?]] | GOLDEN's bottom left was counted as two woven pictures. [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|It is one]] | No new pair, as before. Three woven panels are alike, not four |
| [[test-log-sound#does-crem-read-the-poem|Does CREM read the poem?]] | The comparison sound, BROAD from 7:20, was taken for a distorted voice. It plays a program file | No: all texts were treated alike, and with HARVEST's voice as the comparison the outcome is the same |
| [[test-log-soundtracks#putting-depths-100-sounds-in-order|Putting DEPTH's 100 sounds in order]] and [[test-log-soundtracks#can-depths-pieces-be-ordered-by-their-background-noise|Can DEPTH's pieces be ordered by their background noise?]] | The order was unknown. The generator that selected the sounds [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|gives it]] | No: both methods failed, and the order was found in another way |
| [[test-log-soundtracks#does-depths-piece-37-come-directly-before-piece-36|Does DEPTH's piece 37 come directly before piece 36?]] | The order was called open. Piece 36 is the first file and piece 37 the eleventh | Yes: "open" becomes no |

The two checks marked "repeated here" were made for this page. In both, chance explains the result.

## The later results <span id="later-results"></span>

| Later result | In detail | Recorded (UTC) | Entries affected |
| --- | --- | --- | --- |
| Triangles and squares | Six frames of STEM, CULLET and LOCUS are one square listed as corners 1 2 3 3 4 1; DIAGONAL goes in threes; SLIM sends [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|three corners of each square]]; BREADTH's faces are sent in the same way, with some frames lost. In its first 16.4% the hues are a second picture's; DUAL's colors change at every sixth frame | December 24, 00:35 to December 24, 01:21 | 13 |
| Blender 2.78 or 2.79 | CULLET, STEM's discs and part of its ball follow the lists of Blender before 2.80, not 4.2.23; subdivision, Remesh and thickening were used. LOCUS follows Remesh. BREADTH was made from a cube of 2.77a or earlier in nine steps | December 24, 00:35 to December 24, 01:24 | 6 |
| The same shape sent again | STEM is sent 3.4 times, LOCUS's piece eight times, SLIM's surface about six times, its first colors twice: copies turned back can be averaged | December 23, 22:17 to December 24, 00:32 | 6 |
| Repeated or lost frames change the width | HARVEST 700, REVI 32, FMI 78, STRAND 599, CULLET 960; BRING 147 × 147 with every second pixel lost; STEM has no width | December 23, 17:56 to December 24, 01:21 | 14 |
| Pictures woven together | FOND by column, GOLDEN, except its bottom left panel, and part of HARVEST on every second pixel of every second row | December 23, 17:56 to December 24, 06:29 | 10 |
| Files played slowly | LOCK's left channel at 1,500 bytes a second, backward; HARVEST's slow layer at 2,500, very likely as VOX ADPCM; BRINE's hiss at 5,000; text at 100 and 300 characters a second; two season 15 clips hold one file; LOCUS's files at 180, opened as A-law; BRINE plays Shotcut's `Qt5WebKit.dll` | December 23, 12:06 to December 24, 06:14 | 8 |
| All four bytes of a pixel | LOCK's icon in color, at nine sizes; HARVEST's slow layer has eight values to a step | December 24, 01:18 | 5 |
| Large changes of speed | HARVEST holds REDLOC at 2.05 times, its own recording at 70.56, CLEAN 4 times a step, NEO 14.90, FORM 4.23; JALVINSACH's two sounds at 51.4 | December 23, 17:45 to December 24, 06:02 | 5 |
| Loops | FOND's left channel is one passage of 258.196 s; HARVEST replays stretches of two recordings 66 times | December 23, 21:06 to December 24, 00:49 | 2 |
| Copies | ROOT's stored picture equals LOCUS 12's; only the color label (BT.709) differs. Tomas F's WAV of BRINE is cleaner | December 23, 19:11 to December 24, 01:18 | 3 |
| Order of the clips | FMI 14 and 15 changed over; the April 10 clips belong in posting order | December 24, 01:19 | 1 |
| Withdrawn | The three-frame jump as a mark of the maker; LEE's early end; the November border of DEPTH and HARVEST | December 24, 01:18 to December 24, 01:26 | 1 |
| A random number generator | .NET's `Random` selected the sounds of eight series on Twitter, so the order of their clips holds no message. For DEPTH it also gives the order of the 100 sounds | December 25, 10:03 | 4 |
| DUAL's raw colors | The first copy of DUAL was stretched in depth | December 23, 17:40 | 0 |

An entry can be affected by more than one of these. "Withdrawn" and "DUAL's raw colors" had already been carried to nearly every entry when they were found.

DUAL's groups were measured for this page: 82 to 90% of the change of color falls on every sixth frame in the four videos measured, where 17% would be even (`analysis/reconcile/hold.txt`). Its colors therefore come in groups of six frames, and not only in pairs. A group of six frames is one corner of a triangle shown for two frames, three times: [[dual#the-triangles|DUAL is a list of triangles]].

## Method

1. The later results were listed from the [[findings]], the log and the history of the files, with the time of each.
2. Every entry of the ten log pages was read, with its inputs, method and "Could not see" lines. Where the text did not say which file, width, copy or version was used, the script was read.
3. An entry counts as affected only if a later result changes its input, its method or a statement in it. An entry that already allowed for the change, or that names the later test, counts as not affected.
4. Corrections that needed only an existing result were made in the entries. Four tests that take under two minutes were made again; one of them decided nothing, because its control failed.

The method has limits. The decisions are judgments by one reader, and nobody has repeated them. The scripts of entries marked "not affected" were read only where the input was in doubt. The pages about single videos were searched for outdated statements, not read again in full. [[tried|What the community tried]] and the [[ledger]] were read in full.
