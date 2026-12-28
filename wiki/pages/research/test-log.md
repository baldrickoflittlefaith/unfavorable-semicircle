---
title: Test log
names: [experiments, list of tests, tests]
tags: [method, tables and lists]
order: 1
section: test-log
menu: List of all tests
summary: The tests this project has run, each with a short answer and a link to the entry that says how to repeat it.
filter: Filter the tests
---
This page lists the tests and their answers. Some test records are left out. The box above shows only the tests that contain a given word, such as the name of a video. A link opens the full entry, which begins with the question and the outcome in plain words. The rest gives what is needed to repeat the test, what it could not see, and where the raw results are. [[coverage]] shows the same tests as a table of videos and techniques, with the pairs that were never tried.

<details class="data" markdown="1"><summary>Terms used in the entries, and how the commands are run</summary>

- **Status.** *Repeated*: run again, in whole or in part, with the same numbers. *Repeatable*: everything needed is saved, but it was not run twice. *Run once*: run a single time. *Incomplete*: something is missing, which is named. *Settled*: the question is decided within the range stated. *Proven*, *very likely* and *likely* have [[how-this-project-works#degrees-of-certainty|fixed meanings]].
- **Criterion.** A result that a test must reach to count, usually written down before the test was run. Some entries call it a mark.
- **Second check.** Separate code, written without the first program. Where an entry names "the lead", this project itself made the check.
- **Chance** or **luck.** What unrelated or shuffled data gives in the same test.
- **Inputs.** The exact files are listed in `analysis/inputs/` with size and checksum. `python3 tools/inputs.py --check NAME` says whether the same files are still held.
- **Paths.** Commands run from the project folder and are printed as they were run. `PY` stands for the Python program, `python3`, and `-I` keeps Python from loading modules from the current folder. Short names in capitals, such as `A` or `WORK`, stand for folders, which the entry names where they matter. [[downloading#local-paths|Downloading the videos]] says which public file stands for each path, and [[repeat]] has shorter programs for the main results.

</details>

| Page | What is on it |
| --- | --- |
| [[test-log-original|The original series]] | Where it splits, its order and its row widths |
| [[test-log-letters|Letters and numbers]] | What the clips say, ciphers, titles and random number generators |
| [[test-log-colours|Text and shapes in the colors]] | Hidden books and words, Stabilitory Newing's bars, 3D shapes |
| [[test-log-pictures|Pictures: sources and comparisons]] | Searches for source pictures, and pictures compared with each other |
| [[test-log-sizes|Sizes and missing videos]] | True sizes, row widths, and where lost videos belong |
| [[test-log-dots|Dots and woven pictures]] | Stray dots, dithering, and pictures made of two others |
| [[test-log-single-videos|LOCK and other single videos]] | LOCK frame by frame, the pictures of 2022, BROTHER, DELOCK, FOND and SQEN |
| [[test-log-sound|Voices and text in the sound]] | Speech, signals, LOCK's sound pictures, and text played as sound |
| [[test-log-soundtracks|Soundtracks compared]] | Repeats, sounds used in more than one video, and how sounds were made |
| [[test-log-files|Computer files, dates and archives]] | Season 15's files, posting times, accounts, video files and archives |

## The tests, and what they found <span id="every-test-and-what-it-found"></span>

## The original series

### Dates and order

| Test | Answer |
| --- | --- |
| [[test-log-original#does-a-second-clock-in-the-video-files-give-a-better-order|Does a second clock in the video files give a better order?]] | For season 23 it does: seven of 100 clips change place |
| <span id="which-time-zone-does-the-communitys-old-database-use"></span>[[test-log-original#which-time-zone-does-the-communitys-old-database-use|Which time zone does the community's old database use?]] | UTC, not New York time |
| <span id="was-there-a-season-26"></span>[[test-log-original#was-there-a-season-26|Was there a season 26?]] | No. Its 15 videos belong to earlier seasons |
| <span id="which-order-is-right-within-a-season"></span>[[test-log-original#which-order-is-right-within-a-season|Which order is right within a season?]] | File time, in 18 of 20 seasons |
| [[test-log-original#which-results-rest-on-the-order-of-the-original-series|Which results rest on the order of the original series?]] | Row widths of 5 and 7b become clear, 17 misses one criterion by a little. Neighboring sounds slightly uneven, cause unknown |
| [[test-log-original#how-fast-was-each-season-posted|How fast was each season posted?]] | 31 a minute at first. Later 1 to 11, with two short exceptions |
| [[test-log-original#why-are-the-pairs-of-neighboring-sounds-uneven|Why are the pairs of neighboring sounds uneven?]] | Unexplained; probably an accident, since BRILL does not share it |

### Series and pictures

| Test | Answer |
| --- | --- |
| <span id="how-many-series-is-the-original-series"></span>[[test-log-original#how-many-series-is-the-original-series|How many series is the original series?]] | 26. Season 7 was started twice |
| <span id="how-wide-are-the-rows-of-each-season"></span>[[test-log-original#how-wide-are-the-rows-of-each-season|How wide are the rows of each season?]] | Clear for four seasons, weak for three |
| <span id="do-the-small-seasons-reuse-pictures"></span>[[test-log-original#do-the-small-seasons-reuse-pictures|Do the small seasons reuse pictures?]] | Yes: 24 is in 25, and 19 is in 2 |
| [[test-log-original#season-7s-two-copies-merged|Season 7's two copies merged]] | About 110 wide, but not exactly |
| [[test-log-original#did-the-lost-brill-videos-have-the-colours-of-the-2022-picture|Did the lost BRILL videos have the colors of the 2022 picture?]] | Yes, at two more places: a witness of February 2016 named the bright stretches |
| [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|Do the upload times place the lost videos of the eight large seasons?]] | No. Gaps from the times alone line up none of the eight |
| [[test-log-original#do-the-orange-pixels-of-season-2-form-shapes-at-some-row-width|Do the orange pixels of season 2 form shapes at some row width?]] | Cannot be decided: 3 of 40 known drawings were recovered |

## Letters and numbers <span id="letters-is-there-a-message"></span>

### The letters

| Test | Answer |
| --- | --- |
| [[test-log-letters#do-nils-letters-hold-a-text-in-a-fixed-public-form|Do NIL's letters hold a text in a fixed public form?]] | No. A generator drew them |
| [[test-log-letters#do-the-marks-in-ports-bottom-rows-say-something|Do the marks in PORT's bottom rows say something?]] | No. They belong to a purple strip of 64 × 5 pixels, whose meaning is unknown |
| [[test-log-letters#does-a-picture-speak-as-a-piet-program-or-as-bits-of-characters|Does a picture speak as a Piet program or as bits of characters?]] | No, in 60 pictures |
| [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|Ciphers and reading orders in the original letters]] | Nothing in 2.3 million tries |
| [[test-log-letters#dictionary-words-in-the-original-letters|Dictionary words in the original letters]] | As many as chance gives |
| [[test-log-letters#anagrams-and-special-subsets|Anagrams and special subsets]] | Nothing |
| [[test-log-letters#repeating-keys-and-links-between-nearby-letters|Repeating keys and links between nearby letters]] | Nothing |
| [[test-log-letters#the-01-seasons-as-bits|The 0/1 seasons as bits]] | Nothing |
| [[test-log-letters#letters-against-colour-dot-and-title|Letters against color, dot and title]] | No link |
| [[test-log-letters#letters-in-the-straightened-layouts|Letters in the straightened layouts]] | Nothing |
| [[test-log-letters#one-series-as-the-key-to-another|One series as the key to another]] | Nothing |
| [[test-log-letters#dot-positions-as-data|Dot positions as data]] | Even, like random dots |
| [[test-log-letters#same-picture-different-letters|Same picture, different letters]] | Exact copies seem to have been dropped |
| [[test-log-letters#exact-copies-in-the-whole-channel|Exact copies in the whole channel]] | One where the dot shows, 20 in season 12, thousands on dark colors |
| [[test-log-letters#how-short-a-message-would-we-notice|How short a message would we notice?]] | About 30 to 40 letters in a row, or 1,000 with gaps |
| [[test-log-letters#brills-picture-against-nils-and-their-letters|BRILL's picture against NIL's, and their letters]] | Same picture, unrelated letters |
| [[test-log-letters#two-versions-of-the-0-and-1-sounds|Two versions of the "0" and "1" sounds]] | Probably YouTube changing its encoder |
| [[test-log-letters#a-message-in-el-ria-lee-or-april-10|A message in EL, RIA, LEE or April 10]] | None. A generator picked the letters |

### What the clips say

| Test | Answer |
| --- | --- |
| [[test-log-letters#in-which-order-were-the-19-sounds-of-cab-and-mul-filed|In which order were the 19 sounds of CAB and MUL filed?]] | They read "sequence" twice. A generator picked one for each clip |
| [[test-log-letters#one-recording-36-characters|One recording, 36 characters]] | All one recording. 9,595 labels corrected |
| [[test-log-letters#how-the-clips-were-cut-from-the-reading|How the clips were cut from the reading]] | One long file, cut into 36. Neighboring clips share noise |
| [[test-log-letters#is-the-voice-in-depth-574016-or-rapid|Is the voice in DEPTH, 574016 or RAPID?]] | Not these 36 clips at normal speed |
| [[test-log-letters#lost-brill-letters-in-n_-brill|Lost BRILL letters in N_ BRILL]] | 18 letters recovered |
| [[test-log-letters#brill-50000-to-50099|BRILL 50000 to 50099]] | 99 clear readings |
| [[test-log-letters#the-lost-brill-37067|The lost BRILL 37067]] | It says 8 |
| [[test-log-letters#nil-and-point-against-the-communitys-transcripts|NIL and POINT against the community's transcripts]] | One mistake in theirs |
| [[test-log-letters#the-static-in-cab-and-mul|The static in CAB and MUL]] | The letters of "sequence" |
| [[test-log-letters#the-order-of-the-sequence-bytes|The order of the "sequence" bytes]] | Looks random |

### Titles and random numbers

| Test | Answer |
| --- | --- |
| [[test-log-letters#did-one-running-generator-pick-brills-letters-or-the-original-series|Did one running generator pick BRILL's letters or the original series'?]] | Not in the simple forms tried; open |
| [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|Did a common generator, from any seed, pick the letters or titles of the original series?]] | No seed found among all seeds of .NET's Random, the clock steps and seven one-number generators; only the forms searched |
| [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|Did a random number generator pick the characters of NIL, POINT, LEE, EL and RIA?]] | Yes: .NET's `Random`, started once from the clock, gives every character held but one |
| [[test-log-letters#when-was-nils-list-of-characters-drawn|When was NIL's list of characters drawn?]] | Before 04:18 UTC on April 10, 2016; likely in an earlier session of the computer, before April 8, 18:28 |
| [[test-log-letters#are-the-titles-of-10-april-2016-drawn-from-a-clock|Are the titles of April 10, 2016, drawn from a clock?]] | Yes, by .NET's generator, started from the milliseconds of the clock |
| [[test-log-letters#are-the-strings-in-the-google-posts-explained-by-saved-material|Are the strings in the Google posts explained by saved material?]] | Page code and dates: yes. RETSPLIT and STATICINDEF: no |
| [[test-log-letters#how-were-the-title-words-chosen|How were the title words chosen?]] | Not evenly from a dictionary. Otherwise undecided |
| [[test-log-letters#are-the-titles-even-draws|Are the titles even draws?]] | Yes |
| [[test-log-letters#common-random-number-generators|Common random number generators]] | No match. Three were not tested |
| [[test-log-letters#javas-generator-without-its-seed|Java's generator without its seed]] | No match, in a limited search |
| [[test-log-letters#generators-started-from-the-clock-first-try|Generators started from the clock, first try]] | No match |
| [[test-log-letters#every-possible-32-bit-seed|Every possible 32-bit seed]] | No match |
| [[test-log-letters#start-times-to-the-second-and-millisecond|Start times to the second and millisecond]] | No match |
| [[test-log-letters#the-2022-answers-against-the-videos|The 2022 answers against the videos]] | They fit |
| [[test-log-letters#which-true-claims-of-2022-were-already-public|Which true claims of 2022 were already public?]] | Eight of twelve. No earlier source found for four |

## Text and shapes in the colors <span id="shapes-and-stabilitory-newing"></span><span id="text-and-shapes-in-the-colours"></span>

### Text in the colors <span id="text-in-the-colours"></span>

| Test | Answer |
| --- | --- |
| [[test-log-colours#what-are-the-marks-in-harvests-first-and-last-rows|What are the marks in HARVEST's first and last rows?]] | The last row is the first turned around. The same marks are a mask in JALVINSACH. Not read |
| [[test-log-colours#are-any-videos-colours-text-at-one-value-for-each-true-pixel|Are any videos' colors text, at one value for each true pixel?]] | No others than NEO, AZO and DIFF |
| <span id="are-any-videos-colours-text"></span>[[test-log-colours#are-any-videos-colours-text|Are any videos' colors text?]] | NEO, AZO and DIFF only |
| [[test-log-colours#does-a-picture-hold-a-qr-code|Does a picture hold a QR code?]] | None read in 204 pictures and in the colors of 372 videos and series; a planted code was read in 40 of 40 |
| <span id="were-the-hidden-books-changed"></span>[[test-log-colours#were-the-hidden-books-changed|Were the hidden books changed?]] | No |
| <span id="what-do-the-black-and-white-corner-marks-say"></span>[[test-log-colours#what-do-the-black-and-white-corner-marks-say|What do the black and white corner marks say?]] | "help me", "Did you hear my song", "help" |
| <span id="nodes-second-word"></span>[[test-log-colours#nodes-second-word|NODE's second word]] | "song" |
| <span id="the-top-row-of-harvest-and-depth"></span>[[test-log-colours#the-top-row-of-harvest-and-depth|The top row of HARVEST and DEPTH]] | Not plain text. Unread |

### Clips with several colors, and their order <span id="clips-with-several-colours-and-their-order"></span>

| Test | Answer |
| --- | --- |
| [[test-log-colours#do-other-short-clips-hold-several-colours-like-point|Do other short clips hold several colors, like POINT?]] | No. 34 series, 96,971 clips, have one color a clip |
| [[test-log-colours#brills-numbers-as-places-in-its-picture|BRILL's numbers as places in its picture]] | They are, for the last hundred and six lost videos too |
| [[test-log-colours#do-the-10-april-clips-belong-in-posting-order|Do the April 10 clips belong in posting order?]] | Yes, for the 668 with a known time |
| [[test-log-colours#what-is-in-the-two-joined-depth-files|What is in the two joined DEPTH files?]] | DEPTH 0 to 6709, and the exact link to HARVEST |

### Stabilitory Newing's bars

| Test | Answer |
| --- | --- |
| <span id="what-makes-stabilitory-newings-50-bars"></span>[[test-log-colours#what-makes-stabilitory-newings-50-bars|What makes Stabilitory Newing's 50 bars?]] | One rule makes them all |
| [[test-log-colours#do-stabilitory-newings-videos-fill-a-square-and-is-the-row-length-right|Do Stabilitory Newing's videos fill a square, and is the row length right?]] | Yes, all three, exactly: 100, 128 and 365 on a side |
| <span id="stabilitory-newing-filler-colour-and-the-strip"></span>[[test-log-colours#stabilitory-newing-filler-colour-and-the-strip|Stabilitory Newing: filler, color and the strip]] | Random filler, three colors, strip unread |

### Shapes in space: tests of several videos

| Test | Answer |
| --- | --- |
| [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|Are the marks under Stabilitory Newing's bars text?]] | BROTHER's show no sign of it. BELT's and RATE's were undecided; a later test traces their link to the compression. No large letter recognized in RATE |
| [[test-log-colours#what-links-the-marks-under-the-bars-of-belt-and-rate|What links the marks under the bars of BELT and RATE?]] | Very likely the compression. Unlinked marks compressed the same way are linked as strongly. A weak order would have been overlooked, above all in RATE |
| [[test-log-colours#are-the-marks-under-brothers-bars-very-small-digits|Are the marks under BROTHER's bars very small digits?]] | Not shown, and unlikely for 268 typefaces. No set of signs passed; a typeface not tried is not excluded. Whole sets have ten marks |
| [[test-log-colours#do-other-videos-hold-a-list-of-corners-that-was-not-noticed|Do other videos hold a list of corners that was not noticed?]] | No new one. All known lists were found; small or faint ones could have been missed |
| [[test-log-colours#do-fold-retio-and-recover-need-another-colour-rule|Do FOLD, RETIO and RECOVER need another color rule?]] | FOLD needs the older rule but shows no picture. A full range is not supported for RETIO and RECOVER |
| [[test-log-colours#do-mnats-findings-on-the-3d-shapes-hold|Do mnat's findings on the 3D shapes hold?]] | Those that could be tested do: FOND holds a 3D surface, MOTH is a grid cut up in Blender |
| [[test-log-colours#which-closed-surface-agrees-with-fonds-whole-list|Which closed surface agrees with FOND's whole list?]] | One body with several flat arms: 7,395 of 7,600 squares placed, 95.5% of 422 hidden squares predicted within one box |
| [[test-log-colours#is-fonds-closed-body-one-of-the-3d-objects-held-here|Is FOND's closed body one of the 3D objects held here?]] | None of 4,224 objects: best overlap 0.49, where 20 known objects reach 0.73 to 0.97 and all come first |
| [[test-log-colours#what-is-the-lower-layer-in-fends-second-list|What is the lower layer in FEND's second list?]] | The lid with which Blender's Remesh closes the open surface |
| [[test-log-colours#can-the-colors-alone-show-which-loose-pieces-are-in-fends-second-list|Can the colors alone show which loose pieces are in FEND's second list?]] | Not reliably enough: 91.2% of the decided pieces right on made lists, but 21.6% of the absent ones called present, where 15% was allowed |
| [[test-log-colours#which-loose-pieces-are-in-fends-second-list|Which loose pieces are in FEND's second list?]] | Not decidable from the numbers of the squares: 74.8% of the pieces right on made lists, where 80% was required |
| [[test-log-colours#why-has-fend-more-squares-than-the-calculated-list|Why has FEND more squares than the calculated list?]] | Probably because Remesh dropped slightly different loose pieces. Without dropping, the numbers differ by 0.54% |
| [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Six tests of shapes and pixel orders with present inputs]] | None reverses its answer. DUAL is not symmetrical; six other shapes have no layers; no free model matches any of seven shapes |
| <span id="what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden"></span>[[test-log-colours#what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden|What are the colors in MOTH, FEND, DUAL, LOCUS, BREADTH and GOLDEN?]] | A chart, a shape sent twice, an object, eight copies, rings, text |
| [[test-log-colours#what-order-are-the-points-of-the-3d-shapes-posted-in|What order are the points of the 3D shapes posted in?]] | DUAL, LOCUS and FEND: box by box, perhaps by Blender |
| [[test-log-colours#are-the-other-3d-shapes-built-in-layers-like-dual|Are the other 3D shapes built in layers, like DUAL?]] | Only FEND passes, and it is a flat picture used as height |
| [[test-log-colours#which-versions-of-blender-can-stand-for-one-another|Which versions of Blender can stand for one another?]] | Subdivision is the same from 2.76b to 2.79b. STEM's half cube follows the cube of 2.78 or later |
| [[test-log-colours#does-blenders-remesh-give-the-order-of-dual-locus-and-fend|Does Blender's Remesh give the order of DUAL, LOCUS and FEND?]] | Points on its faces could. This used a copy of the method |
| [[test-log-colours#does-the-real-blender-give-the-order-of-dual-locus-and-fend|Does the real Blender give the order of DUAL, LOCUS and FEND?]] | Yes, for points on faces, with seven halvings. LOCUS's clumps are not explained |
| [[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|Are DUAL and FEND lists of faces from Blender?]] | FEND: yes, its third chart after Blender's Remesh. DUAL: triangles; [[test-log-colours#which-tool-made-duals-list-of-triangles|the tool was sought later]] |
| [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|Are BREADTH's and POINT's colors lists of faces from Blender?]] | BREADTH: yes, thousands of edges each turned in a circle. POINT: no list found |
| [[test-log-colours#do-locus-and-slim-list-their-points-in-the-same-order-as-stem|Do LOCUS and SLIM list their points in the same order as STEM?]] | LOCUS sends small squares, not in rows of 16. SLIM goes in threes, three corners of a square |
| [[test-log-colours#which-tools-order-do-diagonals-and-slims-triangles-follow|Which tool's order do DIAGONAL's and SLIM's triangles follow?]] | Not found for DIAGONAL: copies, grid rows and Remesh are excluded for triangles. SLIM's was found later: Remesh |
| <span id="are-dual-and-locus-meshes-from-unreals-starter-content"></span>[[test-log-colours#are-dual-and-locus-meshes-from-unreals-starter-content|Are DUAL and LOCUS meshes from Unreal's starter content?]] | No match |
| [[test-log-colours#are-dual-and-fend-made-from-drawings-in-the-free-collections|Are DUAL and FEND made from drawings in the free collections?]] | No source found among 41,000 drawings and 41,000 font characters. Most of Openclipart was not compared |

### BREADTH

| Test | Answer |
| --- | --- |
| [[test-log-colours#is-breadths-hidden-picture-among-the-pictures-held|Is BREADTH's hidden picture among the pictures held?]] | No match among 5,093 candidates; the pixel test found 23 of 24 known pictures |
| [[test-log-colours#which-steps-in-blender-made-breadth|Which steps in Blender made BREADTH?]] | Nine steps, with random selections 1, 2 and 4. 57 edges too many |
| [[test-log-colours#which-3d-model-was-turned-to-make-breadth|Which 3D model was turned to make BREADTH?]] | Very probably a cube subdivided three times, turned about Z, then Y, then Z (corrected by a later test) |
| [[test-log-colours#by-which-rule-are-the-colours-at-the-start-of-breadth-mixed|By which rule are the colors at the start of BREADTH mixed?]] | Their hue was replaced, very likely by that of a second picture |
| [[test-log-colours#what-picture-is-hidden-in-the-hues-at-the-start-of-breadth|What picture is hidden in the hues at the start of BREADTH?]] | One of 1,024 × 128 pixels. Hues recovered for 82%, subject unknown |
| [[test-log-colours#were-breadths-replaced-hues-laid-on-the-rings-or-on-the-rows|Were BREADTH's replaced hues laid on the rings or on the rows?]] | On the rows; any order of the same six hues gives the discs |
| [[test-log-colours#is-a-second-picture-hidden-in-the-hues-of-other-lists-as-in-breadth|Is a second picture hidden in the hues of other lists, as in BREADTH?]] | None in twelve lists; STEM, SLIM and most of BREADTH 1 could not be judged |
| [[test-log-colours#which-process-made-the-pattern-of-hues-in-breadths-hidden-picture|Which process made the pattern of hues in BREADTH's hidden picture?]] | Likely repeated sharpening, not dithering. Only areas of red can be recovered |
| [[test-log-colours#was-the-list-of-breadth-a-flat-picture|Was the list of BREADTH a flat picture?]] | Very likely one of 1,376 × 1,299 pixels |

### CULLET

| Test | Answer |
| --- | --- |
| [[test-log-colours#does-a-second-count-give-cullet-36-parts-too|Does a second count give CULLET 36 parts too?]] | No: 33, or 49 to 51 with a stricter rule. 36 stays likely |
| [[test-log-colours#is-cullet-a-surface-of-faces|Is CULLET a surface of faces?]] | Yes, 86,880 of them, one for each six frames |
| [[test-log-colours#what-is-cullet-built-from|What is CULLET built from?]] | 36 pieces of about ten kinds, subdivided and then roughened |
| [[test-log-colours#does-blender-give-cullets-list-of-faces|Does Blender give CULLET's list of faces?]] | Yes for the subdivision, the cube and the 20 blocks: Blender 2.78 or 2.79 |
| [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|From which shapes and steps do CULLET's other parts come?]] | Drums, rods, open boxes and one end of the hollow body reproduced in Blender. The sleeve, the plate and the scraps not |
| [[test-log-colours#are-moths-chart-and-fends-first-charts-one-sheet|Are MOTH's chart and FEND's first charts one sheet?]] | No. The steps between the points differ by ten times the error |
| [[test-log-colours#was-cullet-made-from-a-moth-video|Was CULLET made from a MOTH video?]] | No match found |

### DIAGONAL and SLIM

| Test | Answer |
| --- | --- |
| [[test-log-colours#are-diagonals-groups-of-three-the-corners-of-triangles|Are DIAGONAL's groups of three the corners of triangles?]] | Very probably. A later test confirms it and shows that they join |
| [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|Do DIAGONAL's triangles join, or are they corners of squares, as in SLIM?]] | They join. The list runs over one surface twice, about 2,613 triangles and then 12,087 |
| [[test-log-colours#can-diagonals-larger-faces-be-put-together-again|Can DIAGONAL's larger faces be put together again?]] | Not decided: on made lists as hard as DIAGONAL the right run was the best fit in 7 to 8% of the cases, where 50% was required; DIAGONAL was not judged |
| [[test-log-colours#do-the-four-slim-videos-send-one-list-again-and-again|Do the four SLIM videos send one list again and again?]] | Yes, about six times. A later test found the surface that it sends |
| [[test-log-colours#how-does-each-slim-video-begin-and-is-its-slow-wave-the-tint|How does each SLIM video begin, and is its slow wave the tint?]] | With two additional frames in a fixed pattern; the wave is an effect of the tint |
| [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|Are SLIM's points the corners of one joined surface?]] | Yes: three corners of each of 4,710 squares of one closed surface, in the order of Blender's Remesh. Proven |
| [[test-log-colours#is-slims-surface-a-known-3d-model-and-does-it-hold-a-sphere-in-a-sphere|Is SLIM's surface a known 3D model, and does it hold a sphere in a sphere?]] | No match among 4,333 models: best overlap 0.45, where known models reach about 0.9. A sphere in a sphere cannot be told |

### DUAL

| Test | Answer |
| --- | --- |
| [[test-log-colours#is-dual-a-drawing-pushed-out-into-3d|Is DUAL a drawing pushed out into 3D?]] | Yes, in layers, but without straight walls |
| [[test-log-colours#is-dual-separate-shapes-or-one-picture-turned-into-height|Is DUAL separate shapes, or one picture turned into height?]] | Not settled |
| [[test-log-colours#are-duals-points-dithered-between-layers|Are DUAL's points dithered between layers?]] | No. It is a solid with a front and a back |
| <span id="is-duals-object-symmetrical"></span>[[test-log-colours#is-duals-object-symmetrical|Is DUAL's object symmetrical?]] | No, by [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|a later test]]. This one found no clear symmetry |
| [[test-log-colours#do-duals-points-fit-another-colour-system-or-four-inks|Do DUAL's points fit another color system, or four inks?]] | Not settled |
| [[test-log-colours#do-the-mp4-files-of-2019-show-duals-triangles|Do the MP4 files of 2019 show DUAL's triangles?]] | Yes, in DUAL 5 and 9 by themselves |
| [[test-log-colours#does-duals-list-show-the-marks-of-blenders-remesh|Does DUAL's list show the marks of Blender's Remesh?]] | Most of them. The cube lies lower than the object; equal spacing and a lid cannot be told |
| [[test-log-colours#which-tool-made-duals-list-of-triangles|Which tool made DUAL's list of triangles?]] | Probably Blender's Remesh, then Un-Subdivide. Two criteria were not met |

### LOCUS and ROOT

| Test | Answer |
| --- | --- |
| [[test-log-colours#how-are-locuss-eight-copies-related|How are LOCUS's eight copies related?]] | Three mirrors at right angles |
| [[test-log-colours#do-locuss-points-lie-on-a-grid|Do LOCUS's points lie on a grid?]] | Yes, a tilted one |
| [[test-log-colours#is-locus-a-list-of-faces-from-blenders-remesh|Is LOCUS a list of faces from Blender's Remesh?]] | Its order and corners are Remesh's, at seven halvings. [[test-log-colours#do-locuss-squares-form-one-closed-surface|A later test]] finds a closed surface |
| [[test-log-colours#do-locuss-squares-form-one-closed-surface|Do LOCUS's squares form one closed surface?]] | Yes, at the second attempt: 96.6% of 262,050 squares placed on one closed surface, 88.1% of 13,102 hidden squares predicted within one box |
| [[test-log-colours#does-a-solidify-between-two-remeshes-give-locuss-clumps|Does a Solidify between two Remeshes give LOCUS's clumps?]] | It comes nearest, and does not explain them |
| [[test-log-colours#were-the-long-black-stretches-in-locus-uploaded|Were the long black stretches in LOCUS uploaded?]] | Yes. The color was missing before YouTube, while the dots went on |
| <span id="is-root-a-set-of-3d-points"></span>[[test-log-colours#is-root-a-set-of-3d-points|Is ROOT a set of 3D points?]] | Yes. It is LOCUS 12, a set of small squares |

### MOTH and POINT

| Test | Answer |
| --- | --- |
| [[test-log-colours#does-every-frame-of-moth-follow-the-formula|Does every frame of MOTH follow the formula?]] | Yes, all 54.89 million, to within 12 levels |
| <span id="do-the-last-three-moth-videos-follow-the-formula"></span>[[test-log-colours#do-the-last-three-moth-videos-follow-the-formula|Do the last three MOTH videos follow the formula?]] | Yes |
| [[test-log-colours#is-point-half-of-a-ball-and-do-its-colours-follow-a-path|Is POINT half of a ball, and do its colors follow a path?]] | About half of a thick shell. Yes |
| [[test-log-colours#is-point-a-list-of-faces-from-blenders-remesh|Is POINT a list of faces from Blender's Remesh?]] | Yes. The depth given there is corrected above |
| [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|Which object did Blender's Remesh turn into POINT?]] | Not found. Remesh at depth 5, then two subdivisions, 44 colors a clip |

### STEM

| Test | Answer |
| --- | --- |
| [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|Do the 3D models of POINT and DUAL share a part?]] | No shared part found. A piece with a radius of 50 levels would have been recognized in 29 of 30 test cases |
| [[test-log-colours#where-do-points-16-left-over-small-faces-belong|Where do POINT's 16 left-over small faces belong?]] | Very likely one side of a small closed box, left out by this project's matching |
| [[test-log-colours#is-stems-shape-breadths-and-is-any-other-shape-sent-again-turned|Is STEM's shape BREADTH's, and is any other shape sent again turned?]] | Not BREADTH's. The colors of SLIM 0 return in SLIM 3, turned by about 52 degrees |
| [[test-log-colours#are-stems-discs-subdivided-squares-from-blender|Are STEM's discs subdivided squares from Blender?]] | Yes, in the order of Blender 2.78. The ball and the lump are unexplained |
| [[test-log-colours#which-version-of-blenders-cube-is-in-stem|Which version of Blender's cube is in STEM?]] | 2.78 or later, not 2.77a |
| [[test-log-colours#is-part-of-stems-ball-a-cube-cut-in-half|Is part of STEM's ball a cube cut in half?]] | Very probably: rounded in Blender and thickened four times. With the discs, 41% of the shape is explained |
| [[test-log-colours#do-stems-five-rings-start-on-the-edge-of-the-half-cube|Do STEM's five rings start on the edge of the half cube?]] | Not known: the method placed 6 of 8 rings of known origin, where 8 were required, and was not applied to the five rings |
| [[test-log-colours#do-stems-seven-squares-or-five-rings-come-from-a-blender-shape-and-a-few-steps|Do STEM's seven squares or five rings come from a Blender shape and a few steps?]] | None of the shapes tried gives them. One idea for the rings is undecided |
| [[test-log-colours#is-the-rest-of-stems-ball-a-remesh-list|Is the rest of STEM's ball a Remesh list?]] | Probably, of an object that was stretched afterward |

## Pictures: sources and comparisons <span id="where-the-pictures-came-from"></span><span id="pictures-compared"></span>

### Looking for a source picture

| Test | Answer |
| --- | --- |
| [[test-log-pictures#is-the-sentence-in-harvest-certain-to-its-last-character|Is the sentence in HARVEST certain to its last character?]] | Its words are. A doubt about the punctuation came from the typeface |
| [[test-log-pictures#do-goldens-marks-alone-show-the-words-there-is-always-more|Do GOLDEN's marks alone show the words THERE IS ALWAYS MORE?]] | Yes: 0.867, the best of 1,200 other phrases 0.533. The first two attempts did not meet their criteria |
| [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|Are the tiny texts of GOLDEN and HARVEST drawn in Verdana?]] | GOLDEN's is: 0.921, the next typeface 0.562. HARVEST's probably: 0.937, but DejaVu Sans 0.909. The letters "ge o" were covered after drawing |
| [[test-log-pictures#does-any-other-picture-hold-tiny-writing-drawn-like-goldens-and-harvests|Does any other picture hold tiny writing drawn like GOLDEN's and HARVEST's?]] | None found; the program reads both known lines without being told the words |
| [[test-log-pictures#which-typeface-is-harvests-sentence-drawn-in|Which typeface is HARVEST's sentence drawn in?]] | Not settled: DejaVu Sans or Liberation Sans, whose widths are Arial's |
| [[test-log-pictures#which-rows-of-harvest-are-the-coloured-lines-round-the-bottom-panel|Which rows of HARVEST are the colored lines around the bottom panel?]] | Rows 325 and 326 above it, 627 to 629 below |
| [[test-log-pictures#which-version-of-wikipedias-article-is-written-in-harvest|Which version of Wikipedia's article is written in HARVEST?]] | The one that stood there from December 25, 2015, to June 21, 2016, with a dash and a comma |
| [[test-log-pictures#is-harvests-striped-rectangle-a-list-of-3d-points|Is HARVEST's striped rectangle a list of 3D points?]] | Not shown. Its colors lie on a folded sheet because their saturation is fixed |
| [[test-log-pictures#do-other-flat-pictures-join-up-with-copies-of-themselves-at-the-edges|Do other flat pictures join up with copies of themselves at the edges?]] | Only BROTHER, and ⊕BROTHER from top to bottom. The test missed its own control, so the others stay open; REDLOC's likeness comes from two level bars |
| [[test-log-pictures#do-harvests-top-left-panel-and-brother-hold-a-part-of-themselves-twice|Do HARVEST's top left panel and BROTHER hold a part of themselves twice?]] | Yes, both. A turned copy in HARVEST, one square twice in BROTHER |
| [[test-log-pictures#are-the-dark-bands-of-harvest-a-surface-in-3d|Are the dark bands of HARVEST a surface in 3D?]] | Yes: two sheets, sorted box by box. They very likely consist of small squares listed by Blender's Remesh. Whether they are ground cannot be told |
| [[test-log-pictures#how-large-is-the-list-behind-harvests-dark-bands|How large is the list behind HARVEST's dark bands?]] | Not known. A flat rectangle with one fixed step does not give the rows, though the method found the step in all 20 made rectangles. Extra squares, as from small steps in height, are supported |
| [[test-log-pictures#does-harvests-bottom-panel-show-the-la-grande-4-reservoir|Does HARVEST's bottom panel show the La Grande 4 reservoir?]] | Yes, proven for the place, as mnat had stated. The picture used and its date are unknown |
| [[test-log-pictures#which-years-and-season-does-harvests-satellite-picture-show|Which years and season does HARVEST's satellite picture show?]] | Not known: the method dated 15 of 40 damaged satellite scenes rightly, where 30 were required, and was not applied to HARVEST |
| [[test-log-pictures#can-brings-place-be-found-on-a-map-and-does-another-picture-show-the-country-round-la-grande-4|Can BRING's place be found on a map, and does another picture show the country around La Grande 4?]] | No place found, although plain terrain holding a tenth of BRING's variance would have been seen around La Grande 4 |
| [[test-log-pictures#what-are-the-dots-at-forms-right-edge|What are the dots at FORM's right edge?]] | Two layers: a regular colored pattern, and black dots with a slanting line. Cut off at two edges, meaning unknown |
| [[test-log-pictures#is-brother-an-edge-filtered-copy-of-a-published-texture|Is BROTHER an edge-filtered copy of a published texture?]] | No match among 1,901, 111 of them from Unreal's starter content |
| [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|Five picture tests at the true sizes, with the woven pictures apart]] | Nothing new. Dithering unnamed, none of five more pictures woven, no shared shape. The test for color blends hardly works on these pictures |
| [[test-log-pictures#is-goldens-bottom-right-panel-europe-seen-at-a-slant|Is GOLDEN's bottom right panel Europe seen at a slant?]] | No plain map of it. The best view is flat, and 14 of 230 other places fit as well |
| [[test-log-pictures#is-goldens-bottom-right-panel-a-map|Is GOLDEN's bottom right panel a map?]] | Not shown. Western Europe narrowly does not meet the criterion, and tilted maps were tested later, also without a match |
| [[test-log-pictures#can-ai-viewers-name-the-subject-of-a-damaged-picture|Can AI viewers name the subject of a damaged picture?]] | 65% right on known pictures, but often wrong together. No composite was shown to them |
| [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|What rule turns one woven picture into the other?]] | In two panels of GOLDEN (in one only above row 560) the second picture lacks the value 128. In HARVEST no rule was found. GOLDEN's bottom left is one picture |
| [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|Were pictures laid out wrongly in the set that many tests used, and which answers change?]] | BROTHER, very likely CLEAN; no answer changes |
| [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|Which pictures share a source, at their true sizes?]] | No new pair among 1,691. In three woven panels both pictures show the same thing |
| [[test-log-pictures#which-other-pictures-were-sharpened-several-times|Which other pictures were sharpened several times?]] | Likely one quarter of LOYAL. No other |
| [[test-log-pictures#brill-among-public-pictures-of-the-sun|BRILL among public pictures of the sun]] | No match |
| [[test-log-pictures#brill-and-the-black-sun|BRILL and the "black sun"]] | No match |
| [[test-log-pictures#the-golden-record-bent-into-lock|The Golden Record bent into LOCK]] | Settles nothing |
| [[test-log-pictures#lock-and-paint-program-filters|LOCK and paint-program filters]] | No match |
| [[test-log-pictures#brother-among-standard-test-images|BROTHER among standard test images]] | No match |
| [[test-log-pictures#fends-shape-among-real-islands|FEND's shape among real islands]] | No match |
| [[test-log-pictures#do-the-lines-of-broad-run-along-a-spiral|Do the lines of BROAD run along a spiral?]] | Cannot be decided: the test also missed planted spirals |

### Comparing the pictures with each other

| Test | Answer |
| --- | --- |
| [[test-log-pictures#is-brothers-band-of-bars-part-of-a-level-drawing-and-does-it-stand-there-twice|Is BROTHER's band of bars part of a level drawing, and does it stand there twice?]] | It is a cut-off copy of longer bars in the middle; what they show is open |
| [[test-log-pictures#can-the-level-picture-behind-brother-be-put-together-again|Can the level picture behind BROTHER be put together again?]] | In part: an octagon of 83% without further proven cuts; its corners are missing, and the operation is not identified |
| [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|Are the pixels of LOCK that only the 2022 copy shows genuine?]] | Very likely genuine: they carry the exact quarter turn, which filled-in pixels do not |
| [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|Are the 840 rows of BRILL that only the 2022 copy shows genuine?]] | Very likely enlarged with the public rows, or in the same way; existing in 2016: likely. A rhythm of 4.4 pixels in the public rows continues at the same place in all of them |
| [[test-log-pictures#was-brills-picture-enlarged-from-a-smaller-one|Was BRILL's picture enlarged from a smaller one?]] | Very likely from a cutting of 907 × 905 pixels; the smaller picture could not be recovered |
| [[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|What makes LOCK's grain return after a quarter turn, and is it the cause in BRING?]] | Proven in the video, and no symmetrical mask. No single operation found for BRING |
| [[test-log-pictures#how-is-bring-mixed-with-its-quarter-turn-and-what-is-left-without-the-copy|How is BRING mixed with its quarter turn, and what is left without the copy?]] | By averaging, 0.81 to 0.19 for black and white pixels and 0.41 to 0.59 for colored ones. 15% of the pixels can be put back. LOCK's grain returns after a quarter turn as well |
| [[test-log-pictures#which-other-flat-pictures-hold-a-copied-part-of-themselves|Which other flat pictures hold a copied part of themselves?]] | BRING, mixed with its own quarter turn, and LOYAL, one strip four times. None in GOLDEN |
| [[test-log-pictures#does-any-other-flat-picture-hold-a-turned-picture|Does any other flat picture hold a turned picture?]] | None proven. GOLDEN's top left panel has the same two directions as BROTHER, but did not meet the criterion; the method is weak |
| [[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|Does any other flat picture hold drawn letters?]] | None found besides HARVEST's sentence; BROAD's DOG and LUNA are no better than chance; a band in BROTHER is undecided |
| [[test-log-pictures#was-jalvinsachs-first-row-written-over-the-picture-or-added-above-it|Was JALVINSACH's first row written over the picture or added above it?]] | Likely written over the picture's own first row |
| [[test-log-pictures#does-a-long-video-hold-a-piece-of-another-ones-colours|Does a long video hold a piece of another one's colors?]] | No new case among 314 files. Passages under 200 frames could be missed |
| [[test-log-pictures#does-one-posted-clip-hold-rows-of-another-video|Does one posted clip hold rows of another video?]] | No case beyond those already known |
| [[test-log-pictures#do-half-pixel-steps-improve-uprights-fit-with-delock|Do half-pixel steps improve UPRIGHT's fit with DELOCK?]] | No: 0.734 against 0.726. The pattern between the bars was decided later: DELOCK's first three seconds |
| [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|Which part of DELOCK is in UPRIGHT, and what is left without it?]] | The still opening, seconds 0 to 2. It explains 75 to 79%; the rest is no noise and stays open |
| [[test-log-pictures#is-the-rest-of-upright-delocks-sliding-layer|Is the rest of UPRIGHT DELOCK's sliding layer?]] | Not for three quarters of the rest or more. A smaller share could have been missed |
| [[test-log-pictures#which-of-brothers-two-equal-squares-is-the-original|Which of BROTHER's two equal squares is the original?]] | Neither as it stands. The corners keep the few exact colors of an older state |
| [[test-log-pictures#what-does-brothers-corner-square-hold-that-the-middle-lacks|What does BROTHER's corner square hold that the middle lacks?]] | Five long level lines, and no other line or area |
| [[test-log-pictures#can-the-change-to-brother-outside-its-corners-be-learned-and-undone|Can the change to BROTHER outside its corners be learned and undone?]] | No. 29.9% of the hidden lit pixels get their older brightness, 75% was asked |
| [[test-log-pictures#could-paint-shop-pros-corner-method-have-made-brothers-tile|Could Paint Shop Pro's Corner method have made BROTHER's tile?]] | Not by itself. It can give the shape, not the two states |
| [[test-log-pictures#do-loves-pictures-come-from-one-source|Do LOVE's pictures come from one source?]] | Very likely one running scene from 2.4 to 14.5 seconds; the first picture is undecided |
| [[test-log-pictures#is-lanyards-picture-a-loop-of-80-frames-and-does-its-sound-have-groups-of-five-beats|Is LANYARD's picture a loop of 80 frames, and does its sound have groups of five beats?]] | No loop of 80 frames. Five beats, up to 0:32 |
| [[test-log-pictures#does-a-second-copy-of-any-other-video-show-more-pictures|Does a second copy of any other video show more pictures?]] | No. Only LANYARD's other copy is better |
| [[test-log-pictures#does-the-first-row-of-jalvinsach-belong-to-the-picture|Does the first row of JALVINSACH belong to the picture?]] | Its length fits. Its content does not, and the rest is unchanged without it |
| [[test-log-pictures#do-lanyards-pictures-change-at-a-fixed-distance-return-or-follow-the-sound|Do LANYARD's pictures change at a fixed distance, return, or follow the sound?]] | Ten new pictures a second, and a cycle of about 1.9 seconds. No link with the sound |
| [[test-log-pictures#does-hulls-picture-change-at-a-fixed-number-of-frames|Does HULL's picture change at a fixed number of frames?]] | Every four frames, 7.5 pictures a second |
| [[test-log-pictures#were-rows-moved-in-other-pictures-as-in-jalvinsach|Were rows moved in other pictures, as in JALVINSACH?]] | None found. GOLDEN's strip holds two versions of its streaks, in the even and the odd rows |
| [[test-log-pictures#what-is-jalvinsachs-picture-made-of|What is JALVINSACH's picture made of?]] | A bent bright streak, HARVEST's marks and a grid, in random dots. Each row was moved sideways. No source |
| [[test-log-pictures#which-composites-on-the-wiki-differ-from-the-videos|Which composites on the wiki differ from the videos?]] | Five more have red and blue exchanged; several are incomplete |
| [[test-log-pictures#pictures-that-share-a-source|Pictures that share a source]] | Only the BRILL family stands out |
| [[test-log-pictures#what-outlines-do-lees-gray-areas-form|What outlines do LEE's gray areas form?]] | No verdict: the method also accepted 3 of 10 masks made of ellipses |
| [[test-log-pictures#are-lees-gray-areas-made-of-rectangles-or-of-ellipses|Are LEE's gray areas made of rectangles or of ellipses?]] | No verdict: 17 of 20 made masks of ellipses were recognized, and 18 were required |
| [[test-log-pictures#shapes-shared-by-the-numbered-pictures|Shapes shared by the numbered pictures]] | None |
| [[test-log-pictures#is-dual-goldens-pixels-sorted|Is DUAL GOLDEN's pixels, sorted?]] | No |
| [[test-log-pictures#do-pictures-appear-when-sliding-frames-are-lined-up|Do pictures appear when sliding frames are lined up?]] | Only in UPRIGHT, where it is known. The test misses half of made ones |
| [[test-log-pictures#do-other-videos-show-a-standing-picture-when-their-frames-are-stacked-as-redloc-does|Do other videos show a standing picture when their frames are stacked, as REDLOC does?]] | None that is not known already, in 70 files |
| [[test-log-pictures#is-the-flicker-of-crimp-and-recover-in-any-other-video|Is the flicker of CRIMP and RECOVER in any other video?]] | In none of 338 other long videos and 22,732 Twitter clips. The quiet sound under it in CRIMP is also RECOVER's |
| [[test-log-pictures#is-anything-laid-into-single-frames-of-the-videos|Is anything laid into single frames of the videos?]] | Nothing found in 84 million frames |
| [[test-log-pictures#subtracting-one-long-video-from-another|Subtracting one long video from another]] | No picture |
| [[test-log-pictures#other-pixel-orders|Other pixel orders]] | No new picture |
| [[test-log-pictures#undoing-a-colour-blend|Undoing a color blend]] | Only MUL shows one. The test can hardly see most blends |
| [[test-log-pictures#was-harvest-made-from-depths-public-clips-or-depth-from-harvest|Was HARVEST made from DEPTH's public clips, or DEPTH from HARVEST?]] | Very probably neither. Both seem to come from one unpublished picture |
| [[test-log-pictures#is-dual-scattered-through-golden|Is DUAL scattered through GOLDEN?]] | Yes |
| [[test-log-pictures#do-other-pictures-share-scattered-pixels-and-what-is-the-grain|Do other pictures share scattered pixels, and what is the grain?]] | Only DUAL and GOLDEN. The grain is part of the pictures |
| <span id="are-the-ten-numbered-videos-really-brine"></span>[[test-log-pictures#are-the-ten-numbered-videos-really-brine|Are the ten numbered videos really BRINE?]] | Yes: picture and sound are bit for bit the same, 16 other bytes differ |
| [[test-log-pictures#is-depth-part-of-harvests-picture|Is DEPTH part of HARVEST's picture?]] | Yes, its top |
| [[test-log-pictures#does-crimp-fit-the-middle-of-delock|Does CRIMP fit the middle of DELOCK?]] | No better than chance |
| [[test-log-pictures#is-delock-in-upright|Is DELOCK in UPRIGHT?]] | Yes, as a repeated tile |
| [[test-log-pictures#can-duals-solid-be-written-as-two-height-pictures|Can DUAL's solid be written as two height pictures?]] | Not exactly. In 0.3% of its outline a second part lies behind the first |
| [[test-log-pictures#is-dual-the-lock-picture-in-3d|Is DUAL the LOCK picture in 3D?]] | No sign of it |
| [[test-log-pictures#does-brother-share-anything-with-lock|Does BROTHER share anything with LOCK?]] | No sign of it |

## Sizes and missing videos <span id="sizes"></span>

### Sizes and shapes

| Test | Answer |
| --- | --- |
| [[test-log-sizes#how-wide-is-second-and-are-strands-clips-cut-from-it|How wide is SECOND, and are STRAND's clips cut from it?]] | 2,999 pixels. STRAND 100 to 198 are cut from its clips |
| [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|Are BROTHER's slanted lines a layer 511 pixels wide?]] | No. They fit lines at 45 degrees in a square picture |
| [[test-log-sizes#which-videos-show-their-first-frame-twice|Which videos show their first frame twice?]] | RAPID, FOLD and LOYAL. LOYAL is therefore exactly 256 × 256, and FOLD's 1,109 frames cannot fill a rectangle |
| [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|Is there one rule for how the videos start?]] | No single rule. The first frame shown twice is very likely YouTube's; SLIM and FEND have two additional frames made before the dots; BRINE and BREADTH fit one way of lowering the frame rate |
| [[test-log-sizes#can-the-row-length-be-calculated-from-the-colours-alone|Can the row length be calculated from the colors alone?]] | Yes for most pictures: BRINE 540.699, and 34 of 35 unseen real videos. Wrong for BROTHER, none for REVI |
| [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|Which pixels were lost in BRINE, BREADTH and CLEAN?]] | Those that ffmpeg 2.8 to 3.4 leaves out, a picture more than 2.1 frames late. No frame of BRINE is missing. The pictures hardly change; CLEAN gains a clean right edge |
| [[test-log-sizes#which-program-left-out-one-frame-in-seven-in-574016|Which program left out one frame in seven in 574016?]] | ffmpeg 2.8 to 3.4, from 35 pictures a second to 30: all 80 places that can be decided. Whether the creator or Twitter ran it is open |
| [[test-log-sizes#what-is-rapids-exact-size-and-is-its-background-a-layer-499-pixels-wide|What is RAPID's exact size, and is its background a layer 499 pixels wide?]] | 500 × 500: the first frame is shown twice. The background is slanted and not a layer 499 wide |
| [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|Is JALVINSACH one picture, 1,000 pixels wide?]] | Yes. It is not two woven pictures, as this wiki had said |
| [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|Where do BROTHER's 16 surplus colors lie?]] | Very likely one in each of videos 16 to 31. Without them the picture is exactly 512 × 512 |
| [[test-log-sizes#true-sizes|True sizes]] | Round sizes: BROTHER is 512 × 512 |
| [[test-log-sizes#the-tiny-text-in-harvest-and-golden|The tiny text in HARVEST and GOLDEN]] | HARVEST's holds. GOLDEN's does not in this test; a later drawing in Verdana settles it (0.921) |
| [[test-log-sizes#el-is-70-wide|EL is 70 wide]] | So it is. RIA is 25 and LEE 128 |
| [[test-log-sizes#row-widths-of-fmi-revi-and-strand|Row widths of FMI, REVI and STRAND]] | 78 × 92, 32 × 32, and 599 wide |
| <span id="how-wide-are-the-third-channels-pictures"></span>[[test-log-sizes#how-wide-are-the-third-channels-pictures|How wide are the third channel's pictures?]] | Clear for six of the 17 |
| <span id="true-sizes-on-the-third-channel"></span>[[test-log-sizes#true-sizes-on-the-third-channel|True sizes on the third channel]] | Five exact sizes, and FORM at 1,664 wide |
| <span id="which-other-videos-have-a-round-size"></span>[[test-log-sizes#which-other-videos-have-a-round-size|Which other videos have a round size?]] | JALVINSACH, 500 × 500, [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|corrected to 1,000 × 250]] |
| [[test-log-sizes#checking-the-sizes-against-the-2022-pictures|Checking the sizes against the 2022 pictures]] | BRINE is 1000 × 160 for certain, CULLET is 960 wide, and STEM is not 1000 × 1000 |
| [[test-log-sizes#how-wide-is-stem|How wide is STEM?]] | It has no width. It is a 3D shape, sent about 3.4 times and turned each time |
| [[test-log-sizes#are-stems-groups-of-frames-squares|Are STEM's groups of frames squares?]] | Yes: four corners, then back to the first |
| [[test-log-sizes#what-size-is-bring|What size is BRING?]] | Probably 147 × 147, with every second pixel missing |
| [[test-log-sizes#does-fold-have-a-row-length|Does FOLD have a row length?]] | None found |
| [[test-log-sizes#do-diagonals-colours-come-in-groups-of-three|Do DIAGONAL's colors come in groups of three?]] | Yes. Later tests: each is very likely a triangle |
| [[test-log-sizes#do-the-first-frames-of-season-11-hold-a-text|Do the first frames of season 11 hold a text?]] | None found. Rows of 58 and 90 are not supported, and the shapes are not shown to differ from shuffled copies |

### Pictures with videos missing

| Test | Answer |
| --- | --- |
| [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|Does a trained model of pictures place the videos better?]] | Yes on known pictures and on seasons 4, 5, 7b and 17, not on season 16 |
| [[test-log-sizes#do-the-rows-of-season-17-line-up-and-at-what-width|Do the rows of season 17 line up, and at what width?]] | Better than in 36 scrambled copies, so a picture is likely. The width is not settled |
| [[test-log-sizes#why-do-two-programs-disagree-on-seasons-4-5-and-7b|Why do two programs disagree on seasons 4, 5 and 7b?]] | For 5 and 7b, because of the order of the videos. For 4, because of the program; which is right is not known |
| [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|Does the lead of seasons 5, 7b and 16 survive a free choice of row width?]] | For 5 and 7b it does. Season 16 stays above all copies, but undecided |
| [[test-log-sizes#does-the-lead-of-season-17-survive-a-free-choice-of-row-width|Does the lead of season 17 survive a free choice of row width?]] | Yes, but the best width does not measure the true one |
| [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|Do seasons 4, 5, 7b, 16 and 17 stand above copies with turned rows?]] | 5, 7b and, by a small margin, 17 do. Season 4 fails, 16 is undecided |
| [[test-log-sizes#do-seasons-4-and-16-pass-when-every-fifth-of-the-videos-is-hidden-in-turn|Do seasons 4 and 16 pass when every fifth of the videos is hidden in turn?]] | Both do, in a test designed after the first results |
| [[test-log-sizes#do-seasons-3-9-and-10-carry-a-picture|Do seasons 3, 9 and 10 carry a picture?]] | Not shown for any. Season 3 remains a lead |
| [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|Can the pictures of the original series be straightened?]] | In part: seasons 4, 5, 7b, 16 and 17. A stricter test confirms 5, 7b and, narrowly, 17. Eight others not |
| [[test-log-sizes#does-a-better-order-of-the-videos-straighten-season-17|Does a better order of the videos straighten season 17?]] | In part: the score rises from 0.51 to 0.58, and 40 of 63 rows stay uncertain |
| [[test-log-sizes#does-the-program-that-leaves-gaps-line-up-scrambled-seasons-too|Does the program that leaves gaps line up scrambled seasons too?]] | In part. The line-up in seasons 16 and 17 is more than this effect; the counts for seasons 4, 5, 6 and 10 are not |
| [[test-log-sizes#finding-gaps-from-colours-alone-the-check-on-brill|Finding gaps from colors alone: the check on BRILL]] | The count is right, 117 for 116. A third of the places are not |
| [[test-log-sizes#do-upload-times-show-the-gaps-in-seasons-16-and-17|Do upload times show the gaps in seasons 16 and 17?]] | No. Season 17's width is still not settled |
| [[test-log-sizes#does-the-lead-of-season-4-survive-a-free-choice-of-row-width|Does the lead of season 4 survive a free choice of row width?]] | No, by a narrow margin |
| [[test-log-sizes#row-widths-of-seasons-16-17-and-others|Row widths of seasons 16, 17 and others]] | About 100 for both. Not certain |
| [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|Are the eight large seasons 100 videos wide?]] | Not as posted: near 100 only in 16 and 17. With many videos lost it is not excluded |

## Dots and woven pictures

| Test | Answer |
| --- | --- |
| [[test-log-dots#do-brill-bs-dots-follow-the-rule-of-brills-dots-and-is-brills-width-visible-without-the-2022-picture|Do BRILL B's dots follow the rule of BRILL's dots, and is BRILL's width visible without the 2022 picture?]] | Yes, as far as ten dots can show. The width of 1,000 follows from the videos alone |
| [[test-log-dots#are-the-rings-round-brill-bs-dots-an-effect-of-compression|Are the rings around BRILL B's dots an effect of compression?]] | No. Each is one pixel with an even ring in which light and dark are exchanged |
| [[test-log-dots#can-goldens-dots-be-turned-back-into-smooth-pictures-better-than-by-averaging|Can GOLDEN's dots be turned back into smooth pictures better than by averaging?]] | Likely, slightly: an average shaped to each place foretells hidden dots better. Confirmed by a second program for the top left panel only |
| [[test-log-dots#what-are-the-white-streaks-in-goldens-bottom-strip-made-from|What are the white streaks in GOLDEN's bottom strip made from?]] | No source found. The bottom right panel very likely runs on to the last row, and the left half holds a separate picture |
| [[test-log-dots#does-the-video-format-change-the-dots-and-with-them-the-comparison-with-the-disputed-accounts|Does the video format change the dots, and with them the comparison with the disputed accounts?]] | No, where dots are seen: MP4 copies of accepted videos keep both kinds. A copy can lose all dots, so "no dots" is uncertain for NODE, DIFF and GEN |
| [[test-log-dots#are-the-striped-rectangles-in-harvest-and-node-pieces-of-other-videos|Are the striped rectangles in HARVEST and NODE pieces of other videos?]] | No source found. HARVEST's has one saturation throughout, unlike any list held |
| [[test-log-dots#does-harvests-striped-rectangle-follow-the-brightness-of-another-video|Does HARVEST's striped rectangle follow the brightness of another video?]] | No source found among 165 lists of colors. Of 24 planted pieces with changed colors, 20 were found |
| [[test-log-dots#is-the-rectangle-in-goldens-top-right-panel-a-piece-of-dual|Is the rectangle in GOLDEN's top right panel a piece of DUAL?]] | Yes, unaltered, from 19 rows lower and 154 columns further left |
| [[test-log-dots#are-the-dots-in-golden-harvest-and-jalvinsach-dithering|Are the dots in GOLDEN, HARVEST and JALVINSACH dithering?]] | GOLDEN's bottom left: random dots |
| [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|Which videos have dots, and were they there to make files differ?]] | Only true copies are missing, which fits. But long videos have dots too. The disputed accounts draw them differently |
| [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|Do the stray dots of the long videos, added up, draw a picture or a word?]] | No picture or word in 5% or more of the dots. JALVINSACH's lie in a band three rows high from frame 901 on |
| [[test-log-dots#what-are-the-dots-in-brill-videos|What are the dots in BRILL videos?]] | Ten in each, random in place and color. No link to anything tested |
| [[test-log-dots#the-dots-in-mwires-picture-of-lost-brill-videos|The dots in MWire's picture of lost BRILL videos]] | 1,045 places read. They are spread like the dots in the saved videos |
| [[test-log-dots#which-other-pictures-are-two-woven-together|Which other pictures are two woven together?]] | FOND. JALVINSACH [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|was an error]]. GOLDEN's stripes are DUAL's rows. HARVEST was not widened |
| [[test-log-dots#is-a-second-picture-woven-into-loyal|Is a second picture woven into LOYAL?]] | Even and odd rows differ in the top left quarter; whether they are two pictures is open. Not seen in the other three |
| [[test-log-dots#are-the-two-kinds-of-row-in-loyal-two-pictures|Are the two kinds of row in LOYAL two pictures?]] | Open, leaning toward one picture with two tints. Not found in 464 pictures |
| [[test-log-dots#do-goldens-scattered-points-come-from-all-ten-videos-of-dual|Do GOLDEN's scattered points come from all ten videos of DUAL?]] | Yes for DUAL 1 to 9; for DUAL 0 one of two counts does not meet its criterion |
| [[test-log-dots#how-were-duals-rows-turned-into-goldens-stripes|How were DUAL's rows turned into GOLDEN's stripes?]] | Flipped left for right and cut into steps: 95% of pixels right |
| [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|Are the other woven-in pictures made from pictures we hold?]] | GOLDEN's bottom strip is DUAL too, not flipped. No source for the rest |
| [[test-log-dots#what-do-the-halves-of-fond-and-jalvinsach-look-like-in-3d|What do the halves of FOND and JALVINSACH look like in 3D?]] | Rays and a cloud in FOND. JALVINSACH's cube is what few color levels give by themselves |
| [[test-log-dots#is-each-row-of-fond-worked-out-from-the-row-above|Is each row of FOND worked out from the row above?]] | Not where the kind of color changes. The lines' colors settle downward by a simple rule |
| [[test-log-dots#are-the-dots-in-stabilitory-newings-hidden-pictures-dithering|Are the dots in Stabilitory Newing's hidden pictures dithering?]] | Not shown. ⊕BROTHER's dots are of two kinds, and draw a wedge |
| [[test-log-dots#does-the-long-brill-49999-show-the-dots-of-the-lost-brill-videos|Does the long BRILL 49999 show the dots of the lost BRILL videos?]] | Yes: the dots of 8,643 of the 10,947 numbers after 29273, nearly all of them lost videos, confirmed by MWire's picture, which holds only about 31810 to 32085 |
| [[test-log-dots#which-lost-clips-survive-inside-longer-videos-by-their-dots|Which lost clips survive inside longer videos, by their dots?]] | Only BRILL's, in BRILL 49999 and N* BRILL. BRINE has other dots |
| [[test-log-dots#can-the-frames-of-the-lost-brill-videos-be-put-together-again|Can the frames of the lost BRILL videos be put together again?]] | In part: color and brighter dots of 8,643; four pictures of 2016 agree |

## LOCK and other single videos

### LOCK, frame by frame

| Test | Answer |
| --- | --- |
| [[test-log-single-videos#was-the-golden-of-2022-made-from-the-public-video|Was the GOLDEN of 2022 made from the public video?]] | No. It agrees with DUAL better than the video does |
| <span id="do-locks-dark-and-bright-runs-come-from-the-picture"></span>[[test-log-single-videos#do-locks-dark-and-bright-runs-come-from-the-picture|Do LOCK's dark and bright runs come from the picture?]] | Yes, nearly all of it |
| <span id="is-anything-left-in-locks-frames-besides-the-picture"></span>[[test-log-single-videos#is-anything-left-in-locks-frames-besides-the-picture|Is anything left in LOCK's frames besides the picture?]] | One dot each, and they look random |
| <span id="which-picture-pixel-does-each-lock-frame-show"></span>[[test-log-single-videos#which-picture-pixel-does-each-lock-frame-show|Which picture pixel does each LOCK frame show?]] | A simple rule gives all 49,342 |
| [[test-log-single-videos#the-june-2022-lock-holds-unseen-pixels|The June 2022 LOCK holds unseen pixels]] | Yes, 13,158 |
| [[test-log-single-videos#could-the-2022-pictures-have-been-forged|Could the 2022 pictures have been forged?]] | LOCK only in part: the imitation passes the older checks but lacks the quarter turn found later. BRILL and GOLDEN, not from their videos |

### Single videos

| Test | Answer |
| --- | --- |
| [[test-log-single-videos#how-are-recovers-picture-and-sound-built|How are RECOVER's picture and sound built?]] | A new picture every 20 frames, and one short wave at two speeds |
| [[test-log-single-videos#what-moves-under-delocks-grid|What moves under DELOCK's grid?]] | A displaced copy of the still picture, one cell at a step |
| <span id="do-brothers-edges-join-when-it-is-tiled"></span>[[test-log-single-videos#do-brothers-edges-join-when-it-is-tiled|Do BROTHER's edges join when it is tiled?]] | Yes |
| <span id="delocks-still-picture"></span>[[test-log-single-videos#delocks-still-picture|DELOCK's still picture]] | There is one, under the lines |
| <span id="is-there-a-message-in-the-xor-of-fond"></span>[[test-log-single-videos#is-there-a-message-in-the-xor-of-fond|Is there a message in the XOR of FOND?]] | No, only repeated frames |
| [[test-log-single-videos#is-the-pattern-in-per-perlin-noise|Is the pattern in PER Perlin noise?]] | Cannot be decided: 256 pixels do not separate this noise from other smooth pictures, as made pictures show |
| <span id="is-sqens-picture-cut-in-half"></span>[[test-log-single-videos#is-sqens-picture-cut-in-half|Is SQEN's picture cut in half?]] | Yes, in the exact middle |
| <span id="is-a-picture-hidden-in-blacker-than-black"></span>[[test-log-single-videos#is-a-picture-hidden-in-blacker-than-black|Is a picture hidden in "blacker than black"?]] | No, in the five drawn |
| [[test-log-single-videos#is-a-picture-or-text-drawn-under-black-or-over-white-in-any-video|Is a picture or text drawn under black or over white in any video?]] | No, in 1,705 videos. The levels are fringes of compression; LONE's black ground lies too low, cause unknown |
| [[test-log-single-videos#bering|BERING]] | A map of the Bering Strait in flags |

## Voices and text in the sound <span id="sound-voices-signals-and-locks-pictures"></span><span id="sound-text"></span>

### Voices and signals

| Test | Answer |
| --- | --- |
| [[test-log-sound#does-a-faster-playback-settle-crems-lines-1-to-6-and-line-13|Does a faster playback settle CREM's lines 1 to 6 and line 13?]] | No; it helps only lines already recognized |
| [[test-log-sound#were-crem-and-depth-slowed|Were CREM and DEPTH slowed?]] | Undecided; CREM's rate of words speaks against it |
| [[test-log-sound#which-file-is-relocks-sound-and-does-it-hold-pictures|Which file is RELOCK's sound, and does it hold pictures?]] | Not identified in 10 GB of files. It holds tables, noise and two passages that return; no picture was recognized |
| [[test-log-sound#does-crem-go-on-into-line-13|Does CREM go on into line 13?]] | Not settled. About a second of voice-like sound follows line 12, but the test cannot tell its words |
| [[test-log-sound#were-relocks-silences-inserted-into-its-sound|Were RELOCK's silences inserted into its sound?]] | Very likely inserted: the sound goes on where it stopped. Without the silences 20:51 of sound remain, very likely a computer file |
| [[test-log-sound#how-often-is-relocks-sound-switched-off|How often is RELOCK's sound switched off?]] | 61.0 times a second, and in breaks that grow steadily from 0.03 to 0.84 seconds |
| [[test-log-sound#how-is-lones-sound-built|How is LONE's sound built?]] | Noise, tones and two handshakes, overloaded together. No repeat but the handshake; the voice stays open |
| [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|Standard signals, with detectors tried on real recordings]] | None decoded in 575 files, at speeds from 1/16 to 16 |
| [[test-log-sound#how-often-does-the-test-used-on-crem-err|How often does the test used on CREM err?]] | It misses many texts that are read, and accepted no wrong one in 48 trials |
| [[test-log-sound#what-does-zufcho-share-with-other-videos-and-where|What does ZUFCHO share with other videos, and where?]] | The voice's E and the handshake, both on the right. No copy of the phrase at normal speed; other speeds are open |
| [[test-log-sound#which-other-soundtracks-have-the-voices-gap|Which other soundtracks have the voice's gap?]] | None found; short passages would be missed |
| [[test-log-sound#the-voice-in-other-long-videos|The voice in other long videos]] | No new words |
| [[test-log-sound#does-the-usual-voice-speak-in-a-long-soundtrack-at-another-speed|Does the usual voice speak in a long soundtrack at another speed?]] | No new words in 164 soundtracks at a quarter to double speed |
| [[test-log-sound#letters-in-harvests-slowed-down-pattern-or-in-brine|Letters in HARVEST's slowed-down pattern, or in BRINE]] | None |
| [[test-log-sound#on-off-bytes-in-other-sounds|On-off bytes in other sounds]] | None |
| [[test-log-sound#where-harvests-13-cs-fall|Where HARVEST's 13 Cs fall]] | No pattern |
| [[test-log-sound#drawn-pictures-in-spectrograms|Drawn pictures in spectrograms]] | None seen, by eye only |
| <span id="standard-signals-in-the-soundtracks"></span>[[test-log-sound#standard-signals-in-the-soundtracks|Standard signals in the soundtracks]] | None |
| [[test-log-sound#is-there-sound-in-max-tend-after-the-voice|Is there sound in MAX TEND after the voice?]] | Yes, faint bumps and clicks to the end |
| [[test-log-sound#is-there-a-second-voice-in-max-tend|Is there a second voice in MAX TEND?]] | None down to a hundredth of the quiet sound |
| [[test-log-sound#is-speech-under-the-knocks-of-season-12|Is speech under the knocks of season 12?]] | Not the usual voice. Another voice undecided in 3 of 33 sounds |
| [[test-log-sound#is-anything-voice-like-left-when-the-knocks-of-season-12-are-removed|Is anything voice-like left when the knocks of season 12 are removed?]] | No, down to a third of the knocks' loudness for one character. Whispering cannot be judged |
| [[test-log-sound#is-there-speech-that-everyone-missed|Is there speech that everyone missed?]] | None found. BROAD, the one candidate, was later found to play files of Microsoft Silverlight |
| [[test-log-sound#does-crem-read-the-poem|Does CREM read the poem?]] | Very likely lines 7 to 12 of its 19 lines, and likely lines 1 to 6 |
| [[test-log-sound#do-other-videos-read-the-poem|Do other videos read the poem?]] | None of the four tried, though single lines could be missed |
| [[test-log-sound#does-a-published-reading-fit-the-phrase-in-zufcho-better-than-other-words|Does a published reading fit the phrase in ZUFCHO better than other words?]] | None is supported: 14 wordings and spellings against 1,000 other phrases each. The test recognized 35 to 40 of 40 made phrases and 4 to 7 of 7 human ones after similar distortion, but a correct reading could have been missed |
| [[test-log-sound#is-574016-one-word-said-over-and-over|Is 574016 one word said over and over?]] | Not settled |
| [[test-log-sound#does-574016-follow-the-rhythm-of-the-alphabet-reading|Does 574016 follow the rhythm of the alphabet reading?]] | No, though the pace is about the same |
| [[test-log-sound#what-is-in-locks-two-channels|What is in LOCK's two channels?]] | The Hearthstone icon on the left. The right was tested again, below |
| [[test-log-sound#does-locks-right-channel-repeat-in-gsm-blocks|Does LOCK's right channel repeat in GSM blocks?]] | Yes, about 160 samples, once the slowing is undone. Not proof |
| [[test-log-sound#drawing-the-pictures-in-locks-left-channel-again|Drawing the pictures in LOCK's left channel again]] | All but the possible text. The second icon is confirmed |
| [[test-log-sound#is-depth-one-word-over-and-over|Is DEPTH one word, over and over?]] | Not settled |
| [[test-log-sound#do-six-descriptions-by-viewers-hold-for-redloc-strand-locus-1-brill-49999-and-brother-31|Do six descriptions by viewers hold for REDLOC, STRAND, LOCUS 1, BRILL 49999 and BROTHER 31?]] | None confirmed: two refuted, three not found, one undecided |
| [[test-log-sound#can-the-overload-in-lone-be-undone-to-hear-the-passage-at-009|Can the overload in LONE be undone to hear the passage at 0:09?]] | Not decided. The estimate works on the handshake, but does not make recorded speech in such noise clearer |

### Text played as sound

| Test | Answer |
| --- | --- |
| [[test-log-sound#can-the-letters-of-cleans-right-channel-be-read-without-the-sense-of-the-words|Can the letters of CLEAN's right channel be read without the sense of the words?]] | Yes, every letter rounds to the right number |
| [[test-log-sound#do-el-ria-lee-nil-cab-or-mul-hold-a-sound-that-was-never-tested|Do EL, RIA, LEE, NIL, CAB or MUL hold a sound that was never tested?]] | No: 55 different sounds, all known |
| [[test-log-sound#do-the-soundtracks-of-second-and-strand-hold-text-the-handshake-or-a-file|Do the soundtracks of SECOND and STRAND hold text, the handshake or a file?]] | No. STRAND 1 repeats the end of STRAND 0 |
| [[test-log-sound#do-the-letters-of-the-poem-sit-on-whole-bytes-without-any-known-word|Do the letters of the poem sit on whole bytes without any known word?]] | Yes, in the combined reading |
| [[test-log-sound#why-is-duals-sentence-heard-as-a-loud-noise|Why is DUAL's sentence heard as a loud noise?]] | Very likely it was slowed in short pieces, about one every 23.4 milliseconds |
| [[test-log-sound#do-the-soundtracks-hold-short-texts-or-single-words|Do the soundtracks hold short texts or single words?]] | No new one; CLEAN's words were read blindly, DUAL's sentence was missed. AAC copies and quiet places only |
| [[test-log-sound#can-whole-differences-between-characters-reveal-a-text-without-its-offset|Can whole differences between characters reveal a text without its offset?]] | No: the test found none of 6 known texts, so the soundtracks were not searched |
| [[test-log-sound#do-other-soundtracks-spell-a-word-in-regular-pulses-as-crimp-does|Do other soundtracks spell a word in regular pulses, as CRIMP does?]] | None was found. The rule for reading failed its control, the search itself did not |
| [[test-log-sound#do-other-soundtracks-hold-held-letters-or-short-looped-words|Do other soundtracks hold held letters or short looped words?]] | None found. Slow loops and words under 8 characters could have been missed |
| [[test-log-sound#are-the-symbols-on-the-poems-page-in-the-cipher-of-the-google-post|Are the symbols on the poem's page in the cipher of the Google+ post?]] | Yes. 674 of 675 symbols are signs of Windows-1252 moved three places up |
| [[test-log-sound#does-the-loop-at-the-end-of-cleans-right-channel-hold-three-or-four-characters|Does the loop at the end of CLEAN's right channel hold three or four characters?]] | Undecided: three fit the start, four the end |
| [[test-log-sound#can-the-text-of-the-loop-at-the-end-of-cleans-right-channel-be-recovered|Can the text of the loop at the end of CLEAN's right channel be recovered?]] | No. Only a tone and its average level passed the filter; the right text comes first in 35 to 85% of test loops of three to six characters |
| [[test-log-sound#how-does-clean-begin-and-what-fills-duals-block|How does CLEAN begin, and what fills DUAL's block?]] | "GREET", 38 times; one sentence, and nothing else |
| [[test-log-sound#is-the-last-letter-of-cleans-opening-word-a-t-and-which-digits-stand-beside-hours|Is the last letter of CLEAN's opening word a T, and which digits stand beside "hours"?]] | "GREET", with a T; 39 of 41 digits read |
| [[test-log-sound#is-the-second-word-in-clean-gold-or-hold|Is the second word in CLEAN "gold" or "hold"?]] | "Hold". The first reading, "gold", was wrong |
| [[test-log-sound#does-duals-sound-spell-a-sentence|Does DUAL's sound spell a sentence?]] | Yes: "THERE IS ALWAYS MORE", found by mnat and confirmed |
| [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|Is there more written text under or inside the soundtracks?]] | None found in 561 soundtracks and about 78,000 clips. Short texts could have been missed |
| [[test-log-sound#does-mnats-recipe-read-the-poem-as-well-as-this-projects-program|Does mnat's recipe read the poem as well as this project's program?]] | 220 of 570 characters by the recipe as posted, 528 by this project's program on the same copy. The published texts are about equally exact |
| [[test-log-sound#do-the-separate-finds-share-words-more-often-than-chance|Do the separate finds share words more often than chance?]] | Undecided; the samples are too short |
| [[test-log-sound#what-kind-of-text-is-the-poem|What kind of text is the poem?]] | Undecided at 133 words. Not from the 43 books searched; no rhyme or acrostic |
| [[test-log-sound#by-which-rule-do-blocks-of-blanks-stand-between-the-poems-characters|By which rule do blocks of blanks stand between the poem's characters?]] | Single characters, or runs to the next space. Where a run begins looks random. No second text |
| [[test-log-sound#does-an-ordinary-way-of-editing-give-the-blocks-of-blanks-in-the-poem|Does an ordinary way of editing give the blocks of blanks in the poem?]] | Yes, but the method cannot be named. Single steps and word jumps of a cursor explain 599 of 609 steps; typing or a program explains them with fewer choices |
| [[test-log-sound#what-are-the-characters-scattered-around-the-poem|What are the characters scattered around the poem?]] | Random filling. The page is the poem with blocks of 235 blanks between its characters |
| [[test-log-sound#is-cullets-sound-its-own-picture|Is CULLET's sound its own picture?]] | Yes, all of it, though it stops at 92% of the picture |
| [[test-log-sound#is-there-text-in-the-sound-of-fend-fond-and-max-tend|Is there text in the sound of FEND, FOND and MAX TEND?]] | Yes, [[poem|the poem]] |
| [[test-log-sound#how-exactly-can-the-poem-be-measured|How exactly can the poem be measured?]] | 566 of 570 characters are read without repair |
| [[test-log-sound#is-goldens-sound-a-text-file|Is GOLDEN's sound a text file?]] | No |
| [[test-log-sound#how-do-the-poems-letters-lie-on-the-page|How do the poem's letters lie on the page?]] | Down or right, and sideways only until a word ends |
| [[test-log-sound#would-speech-in-rapids-first-52-seconds-be-found|Would speech in RAPID's first 52 seconds be found?]] | Only clear speech. Distorted speech or speech under noise would be missed |
| [[test-log-sound#does-rapids-sound-have-the-properties-of-speech-that-survive-distortion|Does RAPID's sound have the properties of speech that survive distortion?]] | Undecided. The rule passes on held-out sounds but misses CREM; RAPID is refused in one round and like speech in the other |
| [[test-log-sound#are-there-single-words-between-rapids-strokes-and-are-they-the-usual-voices|Are there single words between RAPID's strokes, and are they the usual voice's?]] | Strokes at uneven intervals, and events between them that are not shown to be words. No character of the usual voice, within stated limits |
| [[test-log-sound#does-brill-49999-say-its-own-number|Does BRILL 49999 say its own number?]] | No. It says 0 4 9 9 9, one 9 short |
| [[test-log-sound#are-there-more-words-in-clean|Are there more words in CLEAN?]] | Yes: "testing" and "no_results" |
| [[test-log-sound#do-the-two-channels-of-a-soundtrack-draw-a-picture|Do the two channels of a soundtrack draw a picture?]] | None found in 83 sounds. All 20 planted drawings were found |
| [[test-log-sound#is-there-text-in-cleans-right-channel|Is there text in CLEAN's right channel?]] | Yes, "stabilitory" and "hold" (first read as "gold") |

## Soundtracks compared <span id="soundtracks-compared-and-computer-files"></span>

### Searches of all soundtracks

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#are-the-shifts-of-the-offset-in-brill-49999-joins-and-is-the-voice-copied-with-its-background|Are the shifts of the offset in BRILL 49999 joins, and is the voice copied with its background?]] | Half of the largest shifts are joins; the voice is copied with its background, very likely |
| [[test-log-soundtracks#can-the-sound-of-brill-49999-be-put-back-in-order|Can the sound of BRILL 49999 be put back in order?]] | In large part. The main sound, 8:02 long, is whole again: the JavaFX library and two Unreal files. No speech was found in it |
| [[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|Do the steps at equal distances in BROTHER, BRILL 49999 and HARVEST come from the sound?]] | Yes. BROTHER 9 and 3 are one recording cut in two, BRILL 49999 is joined from blocks of 0.78332 seconds, and HARVEST's steps are waves of its slowed 200 Hz tone |
| [[test-log-soundtracks#were-other-soundtracks-or-pictures-joined-from-numbered-files-in-the-wrong-order|Were other soundtracks or pictures joined from numbered files in the wrong order?]] | No second case found; blind for files of minutes |
| [[test-log-soundtracks#do-run-port-and-node-hold-an-inverted-echo|Do RUN, PORT and NODE hold an inverted echo?]] | RUN: proven. PORT: very likely, and very faint. NODE: not shown |
| [[test-log-soundtracks#do-gen-coef-and-diff-hold-an-inverted-echo-as-run-does|Do GEN, COEF and DIFF hold an inverted echo, as RUN does?]] | None found. From 0.07 seconds on, one of 5 to 15% of the sound's height would have been seen; echoes of 0.008 seconds or less can be missed |
| [[test-log-soundtracks#which-recording-does-mnat-compare-with-limit-at-13045-and-is-nodes-squeal-in-limit-at-another-speed|Which recording does mnat compare with LIMIT at 13:04.5, and is NODE's squeal in LIMIT at another speed?]] | LIMIT itself, at its return. The squeal was not found |
| [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|Are season 21's three tones a stretched piece of DELOCK?]] | Yes, 10.7 to 10.9 seconds into it, as mnat stated |
| [[test-log-soundtracks#what-is-retios-falling-layer-when-its-fall-is-undone|What is RETIO's falling layer when its fall is undone?]] | Unknown. It falls smoothly by 34 semitones; no speech was shown, but the test could not have shown it |
| [[test-log-soundtracks#does-retios-falling-layer-begin-at-the-start-of-the-video|Does RETIO's falling layer begin at the start of the video?]] | Likely. A band of noise sinks on the same course from the start |
| [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|Which programs lay pieces of exactly these lengths?]] | SoundTouch 1.4 to 1.9.2 in NEO, FORM and GOLDEN; NEO and GOLDEN at 48,000 samples a second, FORM at 44,100 |
| [[test-log-soundtracks#what-is-left-of-retios-sound-without-the-record-of-1922|What is left of RETIO's sound without the record of 1922?]] | A lowered copy of the record, a layer that falls in pitch from 1:36 to the end, and something with joins. The last two are of unknown source |
| [[test-log-soundtracks#was-wingset-laid-from-short-pieces-as-retio-was|Was WINGSET laid from short pieces, as RETIO was?]] | Not shown. A change of loudness at RETIO's piece length remains unexplained |
| [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|Which soundtracks were changed in pitch or tempo by laying short pieces?]] | GOLDEN, NEO and FORM, as known. RETIO very likely, in pieces of 1,853 samples; WINGSET not confirmed. RETIO's song is the record of 1922 at its own speed |
| [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|Which soundtracks are others at a different speed?]] | REDLOC and DELOCK, and CLEAN within itself |
| [[test-log-soundtracks#is-zufchos-phrase-in-any-other-soundtrack-at-any-speed|Is ZUFCHO's phrase in any other soundtrack, at any speed?]] | In none, at 1/8 to 8 times the speed, forward or backward; 92 of 100 planted copies were found. It does not repeat within ZUFCHO |
| [[test-log-soundtracks#is-the-music-of-brother-one-score|Is the music of ⊕BROTHER one score?]] | In part. Seven soundtracks run on into the next, cut every 180 seconds, in three stretches. RATE plays the notes of 16 again at another tempo |
| [[test-log-soundtracks#are-rates-second-and-third-parts-one-melody-and-do-they-stand-in-another-video|Are RATE's second and third parts one melody, and do they stand in another video?]] | One phrase of 39 beats stands in both, at the same pitch (very likely). Their samples are also in BROTHER 16 and 13; the passages were found nowhere else |
| [[test-log-soundtracks#what-does-rate-play-after-the-sound-of-brother-16|What does RATE play after the sound of BROTHER 16?]] | Two more parts, from about 3:24 and shortly before 7:00, with beats of 1.00267 and 0.8102 seconds |
| [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|Which soundtracks share a recording at another speed?]] | The first 3:24 of ⊕RATE hold the sounds of ⊕BROTHER 16, 1.132 times slower (a later test: played again at another tempo). No other new pair is certain |
| [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|Which soundtracks play a passage again, and is FOND's passage in any of them?]] | 96 of 180, at least in part. PORT, HOLDOUT, GOLDEN and JALVINSACH are long loops. FOND's passage is nowhere else |
| [[test-log-soundtracks#do-other-soundtracks-spell-a-text-as-holdout-does|Do other soundtracks spell a text, as HOLDOUT does?]] | No other found among 581. HOLDOUT and RESET STRANGE YD remain the only ones |
| [[test-log-soundtracks#do-other-soundtracks-hide-something-under-the-hiss-as-brine-does|Do other soundtracks hide something under the hiss, as BRINE does?]] | No. 197 checked |
| [[test-log-soundtracks#does-one-playing-of-a-passage-hold-a-sound-that-the-other-lacks|Does one playing of a passage hold a sound that the other lacks?]] | None found; GOLDEN, SLIM and ROOT are tested best |
| [[test-log-soundtracks#which-soundtracks-were-once-mp3s|Which soundtracks were once MP3s?]] | 20 of 537 for certain, 5 more very likely. Most cannot be decided |
| [[test-log-soundtracks#do-any-of-the-unexplained-soundtracks-hold-played-notes|Do any of the unexplained soundtracks hold played notes?]] | Not decided: the method recognized 30 of 40 made pieces of music, where 32 were required, so no unexplained sound was measured |

### The handshake

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#the-handshakes-five-tones|The handshake's five tones]] | Evenly spaced |
| [[test-log-soundtracks#copies-of-the-handshake|Copies of the handshake]] | Nearly all one recording |
| [[test-log-soundtracks#handshake-sqen-and-harvest-second-round|Handshake, SQEN and HARVEST, second round]] | Ten tones. RESQEN is SQEN filtered. HARVEST repeats |
| [[test-log-soundtracks#every-copy-of-the-handshake-and-which-part-it-holds|Every copy of the handshake, and which part it holds]] | 13 videos and series, and later JALVINSACH. DEPTH and 574016 hold pieces. UPRIGHT and NIL do not |
| [[test-log-soundtracks#were-runs-handshake-ddr-dones-and-twitters-voice-clips-made-from-youtube-copies|Were RUN's handshake, DDR DONE's and Twitter's voice clips made from YouTube copies?]] | RUN's, yes. The others cannot be decided |

### HARVEST

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#do-moths-sloping-lines-come-from-one-setting-of-a-phaser|Do MOTH's sloping lines come from one setting of a phaser?]] | Yes, very likely: 24 stages with feedback. The course turns back at 361.8 seconds, the noise does not |
| [[test-log-soundtracks#what-was-moths-noise-before-the-phaser|What was MOTH's noise before the phaser?]] | Very likely plain noise. The wave was cut off after the phaser, so the source itself cannot be recovered |
| [[test-log-soundtracks#harvests-repeating-pattern|HARVEST's repeating pattern]] | 439 of 7,291 windows repeat, from 3:26:14 to 6:06:29 |
| [[test-log-soundtracks#are-harvests-three-recordings-used-anywhere-else|Are HARVEST's three recordings used anywhere else?]] | Only the longest, which is REDLOC's sound slowed 2.05 times. The other two are parts of one recording of tones, which is in HARVEST a second time, 70.56 times slower |
| [[test-log-soundtracks#which-notes-are-buried-in-harvest-and-are-they-a-tune|Which notes are buried in HARVEST, and are they a tune?]] | Eleven long tones. No scale, beat or match |
| [[test-log-soundtracks#how-do-harvests-tones-go-on-and-what-makes-them|How do HARVEST's tones go on, and what makes them?]] | Replayed stretches, later found to be [[harvest-sound|two recordings]]. One is played further each time. What makes the tones is not known |
| [[test-log-soundtracks#what-is-the-middle-of-harvests-slowed-sound|What is the middle of HARVEST's slowed sound?]] | Part of one recording of about 480 seconds, a sound file played as sound. The four-pointed shapes are contour lines of a 200 Hz tone |
| [[test-log-soundtracks#in-what-number-format-is-harvests-slowed-sound-file|In what number format is HARVEST's slowed sound file?]] | Very probably 16-bit stereo, opened as VOX ADPCM |
| [[test-log-soundtracks#do-harvests-four-pointed-shapes-follow-from-the-telephone-format|Do HARVEST's four-pointed shapes follow from the telephone format?]] | Yes. The low byte of a 200 Hz tone draws them |

### DEPTH's pieces, and what BRINE hides

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#is-depths-recording-in-order-in-another-soundtrack-at-another-speed|Is DEPTH's recording, in order, in another soundtrack at another speed?]] | No copy recognized, but the control failed |
| [[test-log-soundtracks#do-the-events-of-depth-share-one-shape|Do the events of DEPTH share one shape?]] | About as alike as one repeated word; a stricter run missed narrowly. Not shown to be speech |
| [[test-log-soundtracks#do-the-events-of-depth-resemble-each-other-at-a-fixed-distance|Do the events of DEPTH resemble each other at a fixed distance?]] | No, at no distance from 2 to 70 events; 79 of 80 made lists that repeat were recognized |
| [[test-log-soundtracks#what-kind-of-sound-is-depths-recording-measured-in-order|What kind of sound is DEPTH's recording, measured in order?]] | 141 similar events 1.6 seconds apart, played forward; the speed is unknown |
| [[test-log-soundtracks#is-depths-recording-continuous-in-its-true-order|Is DEPTH's recording continuous in its true order?]] | Together the joins run on; no single one can be confirmed |
| [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|In which order were DEPTH's sounds filed?]] | The order of all 100 pieces is known, and one silent file |
| [[test-log-soundtracks#how-many-sounds-does-depth-have-and-how-are-they-used|How many sounds does DEPTH have, and how are they used?]] | 100. Nine of them make up 574016 |
| [[test-log-soundtracks#putting-depths-100-sounds-in-order|Putting DEPTH's 100 sounds in order]] | Failed. Copies elsewhere have since put 27 in order |
| [[test-log-soundtracks#putting-depths-sounds-in-order-second-try|The same, second try]] | Failed, 2 of 10. One more join found in BRINE 3 |
| [[test-log-soundtracks#can-depths-pieces-be-ordered-by-their-background-noise|Can DEPTH's pieces be ordered by their background noise?]] | No. No break was found inside a piece either |
| [[test-log-soundtracks#does-depths-piece-37-come-directly-before-piece-36|Does DEPTH's piece 37 come directly before piece 36?]] | No: the handshake does not run through. 27 pieces are in order, not 28 |
| [[test-log-soundtracks#do-brines-mp4-copies-change-the-order-of-depths-pieces-or-the-pauses|Do BRINE's MP4 copies change the order of DEPTH's pieces, or the pauses?]] | The order holds and its weakest joins are firmer. No further piece can be placed |
| [[test-log-soundtracks#is-depths-recording-anywhere-else|Is DEPTH's recording anywhere else?]] | Yes, under the hiss in seven BRINE videos |
| [[test-log-soundtracks#is-the-recording-under-brines-hiss-also-a-computer-file|Is the recording under BRINE's hiss also a computer file?]] | No sign of it. It is likely one track with pauses, laid over the file |

### First channel: seasons, DELOCK and QUOT

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#do-the-knocks-of-season-12-have-the-voices-gap-or-speech-under-them|Do the knocks of season 12 have the voice's gap, or speech under them?]] | No gap in any of 33; faint speech not settled |
| [[test-log-soundtracks#season-12s-repeats|Season 12's repeats]] | Some are one recording, cut differently |
| [[test-log-soundtracks#season-20-against-delock|Season 20 against DELOCK]] | 26 of its 27 sounds fit |
| [[test-log-soundtracks#where-season-20s-27th-sound-comes-from|Where season 20's 27th sound comes from]] | DELOCK too: it starts 1.1 seconds before the video does |
| [[test-log-soundtracks#do-redloc-and-delock-use-the-same-recording|Do REDLOC and DELOCK use the same recording?]] | Yes |
| [[test-log-soundtracks#was-redloc-made-from-a-longer-recording-than-delock|Was REDLOC made from a longer recording than DELOCK?]] | Likely. It begins about three seconds earlier and follows DELOCK without drift |
| [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|Do DELOCK and REDLOC play this recording of Homesick, or only the same song?]] | This recording: 11 of 13 and 18 of 21 pieces keep its timing, and none for 20 other candidates |
| [[test-log-soundtracks#is-quots-sound-a-file-or-text-played-as-sound|Is QUOT's sound a file or text played as sound?]] | Text, 100 values a second |
| [[test-log-soundtracks#what-does-the-text-in-quots-sound-say|What does the text in QUOT's sound say?]] | "Estab Discon", about 300 times |
| [[test-log-soundtracks#is-delocks-loudness-modulated-at-61-hz|Is DELOCK's loudness modulated at 61 Hz?]] | No, none of 4% or more. RELOCK has one at 61.0 Hz |

### Second channel: other videos

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#does-wingset-hold-lones-short-tones-and-how-was-its-own-tone-made|Does WINGSET hold LONE's short tones, and how was its own tone made?]] | LONE's tones are absent. The beat of 1.911 seconds lasts to the end, and the tone was very likely stored at 2,400 values a second |
| [[test-log-soundtracks#when-do-the-pulses-in-folds-sound-come|When do the pulses in FOLD's sound come?]] | 16 pulses, twelve of the 15 intervals 1.111 seconds. The noise after them has the same cycle |
| [[test-log-soundtracks#do-wingset-and-retio-change-in-time-with-their-sound-and-what-is-in-limit|Do WINGSET and RETIO change in time with their sound, and what is in LIMIT?]] | No. LIMIT's first six sounds come back at the end |
| [[test-log-soundtracks#is-uprights-sound-taken-from-delock-redloc-or-relock|Is UPRIGHT's sound taken from DELOCK, REDLOC or RELOCK?]] | Not found. A copy as distorted as REDLOC could be missed |
| [[test-log-soundtracks#do-wingset-lanyard-upright-and-bring-have-a-steady-beat-and-does-it-follow-the-picture|Do WINGSET, LANYARD, UPRIGHT and BRING have a steady beat, and does it follow the picture?]] | WINGSET has a beat of 1.91 seconds, LANYARD a bass pulse of 0.667. Neither follows the picture |
| [[test-log-soundtracks#what-was-done-to-limits-second-copies|What was done to LIMIT's second copies?]] | No single change fits. Probably made again |
| [[test-log-soundtracks#is-there-a-whistle-in-lanyard-and-does-another-soundtrack-have-it|Is there a whistle in LANYARD, and does another soundtrack have it?]] | A narrow band of noise at 2,733 Hz that follows the beat; in no other soundtrack |
| [[test-log-soundtracks#do-the-exact-returns-in-diagonals-sound-show-a-file-or-music-with-a-beat|Do the exact returns in DIAGONAL's sound show a file, or music with a beat?]] | Neither. Chance gives as many returns; one short record is a true copy |
| [[test-log-soundtracks#which-kind-of-file-could-diagonals-sound-be-and-is-it-one-of-the-files-held|Which kind of file could DIAGONAL's sound be, and is it one of the files held?]] | Unknown. No plain 24-bit picture, and no match in the files searched |
| [[test-log-soundtracks#is-diagonals-sound-a-known-soundtrack-or-a-file-played-more-slowly|Is DIAGONAL's sound a known soundtrack or a file, played more slowly?]] | Likely a computer file. No match in 580 soundtracks |
| [[test-log-soundtracks#is-love-a-very-loud-song-broken-by-an-mp3-program|Is LOVE a very loud song, broken by an MP3 program?]] | Very likely. It was certainly an MP3 |
| [[test-log-soundtracks#what-are-loves-melody-and-chords|What are LOVE's melody and chords?]] | A held A, then C♯, with a repeated falling phrase. The chords cannot be named |
| [[test-log-soundtracks#is-fonds-left-channel-data-on-a-clock|Is FOND's left channel data on a clock?]] | No clock found. It is one passage of 4:18.2, repeated 6.45 times |
| [[test-log-soundtracks#do-recovers-tones-keep-time-with-its-picture|Do RECOVER's tones keep time with its picture?]] | Within 0.1 seconds, but the picture has eight such changes, and the second tone also starts with a round of the left channel |
| [[test-log-soundtracks#is-recovers-short-wave-in-any-other-soundtrack|Is RECOVER's short wave in any other soundtrack?]] | None in 580 others, at 0.7 to 2,200 repeats a second |
| [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|What lies under JALVINSACH's grinding noise?]] | Two sounds, separated, and the handshake at both ends. What the two are is unknown |
| [[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|Are RAPID, FOLD, HARVEST and DUAL overloaded sounds laid over each other?]] | RAPID and FOLD in part: the handshake over another sound. HARVEST as already known. DUAL no |
| [[test-log-soundtracks#is-holdout-built-from-pieces-and-does-reset-strange-yd-repeat-it|Is HOLDOUT built from pieces, and does RESET STRANGE YD repeat it?]] | Yes, pieces of about a second. The same recording, 73 ms later |
| [[test-log-soundtracks#is-crimp-slowed-down-in-brother-2|Is CRIMP, slowed down, in ⊕BROTHER 2?]] | Not found, at up to 64 times slower |

### Stabilitory Newing

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#do-belt-19-and-15-end-in-the-same-music|Do ⊕BELT 19 and 15 end in the same music?]] | Only in the last 11.4 seconds, so ⊕BELT was arranged at least twice |
| [[test-log-soundtracks#has-belt-5-a-tempo-and-were-belts-repeats-stretched|Has ⊕BELT 5 a tempo, and were ⊕BELT's repeats stretched?]] | The grid exists in part of ⊕BELT 5 and 1. The repeats were very likely stretched by 1/0.92 |
| [[test-log-soundtracks#is-the-low-band-of-brothers-sound-a-row-of-stored-values|Is the low band of ⊕BROTHER's sound a row of stored values?]] | No. One filter with a dip at about 455 Hz lies over the whole series |
| [[test-log-soundtracks#do-belt-and-brother-use-the-same-samples-at-different-speeds|Do BELT and BROTHER use the same samples at different speeds?]] | Yes. ben's fractals was right |
| [[test-log-soundtracks#does-a-high-layer-jump-where-belts-soundtracks-meet|Does a high layer jump where BELT's soundtracks meet?]] | From 14 to 15, by one loop of 4.545 seconds. From 4 to 14 undecided. No link with the picture |
| [[test-log-soundtracks#are-the-belt-soundtracks-pieces-of-one-recording|Are the BELT soundtracks pieces of one recording?]] | Three of them |

### Disputed accounts, and how sounds were slowed

| Test | Answer |
| --- | --- |
| [[test-log-soundtracks#does-gens-pitch-return-or-stand-on-a-scale|Does GEN's pitch return, or stand on a scale?]] | Neither shown; the controls were narrowly missed. A slowed voice is undecided |
| [[test-log-soundtracks#do-mnats-results-on-the-third-channel-hold|Do mnat's results on the third channel hold?]] | Most do. One more picture in FORM 2, 25 steps in COEF, and an end in PORT that is not its loop |
| [[test-log-soundtracks#does-a-passage-of-limits-sound-16-return-and-can-paulstretch-be-told-apart|Does a passage of LIMIT's sound 16 return, and can Paulstretch be told apart?]] | A return after 35.63 seconds is likely. The program cannot be settled with the files held |
| [[test-log-soundtracks#do-two-paulstretch-runs-on-limits-own-sounds-give-its-returns|Do two Paulstretch runs on LIMIT's own sounds give its returns?]] | In three of five measures. A step of 2,048 samples fits, the program stays unknown |
| [[test-log-soundtracks#was-limits-sound-once-stored-at-a-low-sample-rate|Was LIMIT's sound once stored at a low sample rate?]] | None found near 2,400 a second; higher rates are not excluded |
| [[test-log-soundtracks#does-limits-sound-12-return-on-the-left-side-of-sound-16|Does LIMIT's sound 12 return on the left side of sound 16?]] | Likely, changed: five bursts at the same places. The criteria set beforehand were missed |
| [[test-log-soundtracks#which-chords-lie-under-runs-noise-and-which-song-are-they|Which chords lie under RUN's noise, and which song are they?]] | 24 chords in two parts, repeated. The song is not identified |
| [[test-log-soundtracks#is-the-song-in-run-another-sound-of-the-third-channel|Is the song in RUN another sound of the third channel?]] | No common recording. RUN's own sound very likely holds chords in one key |
| [[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|What were NEO and FORM before they were stretched?]] | FORM is a computer file with pictures in it. NEO is probably a recording |
| [[test-log-soundtracks#which-file-is-forms-sound-and-what-do-its-pictures-show|Which file is FORM's sound, and what do its pictures show?]] | Animated game pictures, two sets showing landscapes. Which game: not known |
| [[test-log-soundtracks#what-moves-in-forms-pictures-and-which-game-are-they-from|What moves in FORM's pictures, and which game are they from?]] | Two fixed landscapes; the game was not found |
| [[test-log-soundtracks#is-loyal-the-duet-of-taylor-davis-and-lara-de-wit|Is LOYAL the duet of Taylor Davis and Lara de Wit?]] | Yes, proven for the sixth that the public preview covers. The rest was not covered |
| [[test-log-soundtracks#is-roots-sound-made-from-locuss|Is ROOT's sound made from LOCUS's?]] | Yes, all of it, from LOCUS 12 |
| [[test-log-soundtracks#was-roots-sound-made-from-a-youtube-copy-of-locus-12|Was ROOT's sound made from a YouTube copy of LOCUS 12?]] | Yes, from the WebM version |
| [[test-log-soundtracks#are-sqen-resqen-wingset-and-lanyard-sums-of-two-overloaded-sounds|Are SQEN, RESQEN, WINGSET and LANYARD sums of two overloaded sounds?]] | Very likely for SQEN, RESQEN and WINGSET. Undecided for LANYARD |
| [[test-log-soundtracks#can-the-two-added-sounds-of-wingset-and-sqen-be-pulled-apart|Can the two added sounds of WINGSET and SQEN be pulled apart?]] | Not with a trained network. It passed 3 of 10 known sums, where 8 were required, and was not used on the videos |
| [[test-log-soundtracks#is-revis-soundtrack-two-overloaded-sounds-laid-over-each-other|Is REVI's soundtrack two overloaded sounds laid over each other?]] | They are the left and right channel of one stereo sound, added together. A stereo copy is held |
| [[test-log-soundtracks#is-neos-restored-sound-in-another-soundtrack-at-another-speed|Is NEO's restored sound in another soundtrack at another speed?]] | Not found in 556 soundtracks at 1/8 to 8 times the speed |
| [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|How were NEO, FORM, HARVEST, LIMIT and CLEAN stretched?]] | NEO and FORM by the method Audacity uses. LIMIT fits Paulstretch, not proven |

## Computer files, dates and archives <span id="dates-accounts-video-files-and-archives"></span>

### Season 15's computer files

| Test | Answer |
| --- | --- |
| <span id="which-files-are-the-season-15-noises"></span>[[test-log-files#which-files-are-the-season-15-noises|Which files are the season 15 noises?]] | JPEGs, and files played as phone sound |
| [[test-log-files#one-season-15-noise-is-an-unreal-file|One season 15 noise is an Unreal file]] | Yes, a fire effect |
| [[test-log-files#what-costs-the-fire-effect-its-exact-bytes-the-slowing-or-the-compression|What costs the fire effect its exact bytes, the slowing or the compression?]] | The slowing. Compression at the video's data rate adds almost nothing |
| [[test-log-files#which-share-of-each-file-is-played|Which share of each file is played?]] | From 7% to the whole, in nine files |
| [[test-log-files#five-more-unreal-files|Five more Unreal files]] | Yes, but the names in them are best guesses |
| <span id="do-season-15s-files-match-public-unreal-projects"></span>[[test-log-files#do-season-15s-files-match-public-unreal-projects|Do season 15's files match public Unreal projects?]] | No match |
| [[test-log-files#two-season-15-noises-hold-the-same-file|Two season 15 noises hold the same file]] | Yes, 621998 and 318834 |
| [[test-log-files#are-three-season-15-clips-gsm-sound|Are three season 15 clips GSM sound?]] | Not shown by this test |
| [[test-log-files#in-which-number-formats-were-the-season-15-files-played|In which number formats were the season 15 files played?]] | Six: unsigned and signed 8-bit, 16-bit, A-law, µ-law, GSM |
| [[test-log-files#can-the-bytes-of-a-file-be-read-from-the-gsm-clips|Can the bytes of a file be read from the GSM clips?]] | Not with the method tried, which failed on known files |
| [[test-log-files#can-the-season-15-jpegs-be-recovered|Can the season 15 JPEGs be recovered?]] | Only rough layers |
| [[test-log-files#is-61460-an-uncompressed-picture-and-what-is-8338|Is ♐61460 an uncompressed picture, and what is ♐8338?]] | Rows of 384 values, but not shown to be a picture. ♐8338 is JPEG 3 |
| [[test-log-files#season-26-repeats-season-15|Season 26 repeats season 15]] | 8 of 9 noises match |
| [[test-log-files#do-the-tests-on-the-season-15-noises-hold-against-controls|Do the tests on the season 15 noises hold against controls?]] | Yes. N25_CT13's picture of 2024 is the sound's own values |

### Searches of all soundtracks

| Test | Answer |
| --- | --- |
| [[test-log-files#is-a-public-project-the-source-of-belts-blueprint|Is a public project the source of ⊕BELT's Blueprint?]] | None among 452 repositories |
| [[test-log-files#which-names-in-belts-index-are-not-the-templates|Which names in ⊕BELT's index are not the template's?]] | A variable of 13 letters and a class ending in `Character_C`; neither fully read |
| [[test-log-files#can-the-letters-of-belts-index-be-read-more-exactly|Can the letters of ⊕BELT's index be read more exactly?]] | Yes, in three stretches: about one unit of 256 |
| [[test-log-files#what-was-added-to-the-first-person-template-in-belts-blueprint|What was added to the First Person template in ⊕BELT's Blueprint?]] | About 144 entries before the first box, and new kinds of boxes. The author's names cannot be read |
| [[test-log-files#can-broads-unknown-parts-be-read-and-has-crimps-left-side-a-clock|Can BROAD's unknown parts be read, and has CRIMP's left side a clock?]] | No to both |
| [[test-log-files#from-which-blueprint-does-the-index-in-belt-descend|From which Blueprint does the index in ⊕BELT descend?]] | The First Person template of the Unreal Engine; one sound was saved by version 4.9 or later |
| [[test-log-files#what-are-the-samples-of-brother-when-its-filter-is-undone|What are the samples of ⊕BROTHER when its filter is undone?]] | One sample of ⊕BROTHER 4 and 5 is very likely a list of numbers from a computer file. No speech found |
| [[test-log-files#do-the-other-soundtracks-of-brother-play-the-samples-of-belt-and-rate|Do the other soundtracks of ⊕BROTHER play the samples of ⊕BELT and ⊕RATE?]] | ⊕BROTHER 13 and 32 do. The other eight are undecided |
| [[test-log-files#do-the-cut-off-parts-of-broads-sound-hide-more-known-files|Do the cut-off parts of BROAD's sound hide more known files?]] | Hardly: 7.5 seconds more |
| [[test-log-files#what-lies-over-the-files-in-broad|What lies over the files in BROAD?]] | A noise-like layer below 480 Hz, source unknown; the files fill 64.8% of the sound |
| [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|What are the sounds of ⊕BELT and ⊕RATE in which every second value is constant?]] | The search index of an Unreal Engine Blueprint, version 4.8 or later |
| [[test-log-files#which-files-are-played-in-broad|Which files are played in BROAD?]] | Files of Microsoft Silverlight 5.1.20513.0, 45.6% of the soundtrack in this test (64.8% in a later one) and its end |
| [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|Are the other samples of ⊕BELT, ⊕BROTHER and ⊕RATE computer files?]] | Many in ⊕BELT and ⊕RATE very likely are: the same rows of values return at other rates. ⊕BROTHER cannot be tested directly |
| [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|Do other sounds play files of Shotcut, BLUI or Epic's library?]] | No. But BROAD ends with the beginning of a digital signature, later recognized as that of a file of Microsoft Silverlight |
| [[test-log-files#which-unreal-file-is-played-in-belt|Which Unreal file is played in ⊕BELT?]] | No match in 3,145 public files. It is one Blueprint saved by Unreal 4.8 to 4.10, one byte a value, not two as first reported |
| [[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|Which other soundtracks hold tables, as BRILL 49999 does?]] | ⊕BELT 12, 15, 19, 20 and 22: a list of contents as in Unreal Engine files. BROAD: many tables. BRINE 12: nearly equal rows |
| [[test-log-files#which-version-of-unreal-saved-the-blueprint-in-hull|Which version of Unreal saved the Blueprint in HULL?]] | Very likely 4.7, of February 2015. No public copy found. The sound is two pieces laid over each other |
| [[test-log-files#which-files-are-played-in-hull-and-broad|Which files are played in HULL and BROAD?]] | HULL: a Blueprint of the Unreal Engine 4. BROAD: its end is the end of a Windows file, later found to belong to Microsoft Silverlight |
| [[test-log-files#which-other-soundtracks-are-computer-files|Which other soundtracks are computer files?]] | Only FORM and season 15, by a test that misses many |
| [[test-log-files#do-other-soundtracks-hold-the-rows-of-a-picture|Do other soundtracks hold the rows of a picture?]] | No new picture. LOCUS holds tables with records of 10, 24, 28 and 38 bytes |
| [[test-log-files#which-other-soundtracks-are-files-played-slowly|Which other soundtracks are files played slowly?]] | BRINE is a 64-bit Windows program. LOCUS, ROOT and SLIM carry values that later tests read |
| [[test-log-files#which-other-soundtracks-are-files-opened-in-a-telephone-format|Which other soundtracks are files opened in a telephone format?]] | No new one in the long videos. ♐456844 is very likely VOX |
| [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|Which other soundtracks are files opened as VOX, and does SLIM's file hold HARVEST's recording?]] | Only SLIM and HARVEST. SLIM's recording was not found in HARVEST's file, nor anywhere else |
| [[test-log-files#which-other-soundtracks-hide-files-read-as-locus-is-read|Which other soundtracks hide files, read as LOCUS is read?]] | Only LOCUS, among 579 soundtracks. Ten known texts stand in LOCUS 2, 6 and 11 |
| [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|Which soundtracks play values at a steady rate?]] | DUAL 5,000 and JALVINSACH 933.57, both proven; LOYAL and PER likely. No new computer file |
| [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|Are the sounds that rest at the lowest value computer files?]] | CRIMP's right channel spells LIST. HULL and BROAD play values at a steady rate, later recognized as computer files. GOLDEN's sound repeats short pieces |

### LOCK

| Test | Answer |
| --- | --- |
| [[test-log-files#do-seven-main-results-survive-an-attempt-to-refute-them|Do seven main results survive an attempt to refute them?]] | None was refuted. BREADTH has 11 fitted numbers and not three; two criteria for LOCK's sound were not met |
| [[test-log-files#do-the-file-marks-in-locks-sound-show-hidden-files|Do the file marks in LOCK's sound show hidden files?]] | No. tukkek's marks return at 75 of 80 places, but patterns without a meaning are as frequent, and none lies at a file of its kind. That LOCK holds icons from a program was right |
| [[test-log-files#is-doom-3s-program-under-hearthstones-icon-at-210-in-lock|Is Doom 3's program under Hearthstone's icon at 2:10 in LOCK?]] | Yes, once Hearthstone's program is subtracted |
| [[test-log-files#where-does-doom-3s-program-end-in-lock|Where does Doom 3's program end in LOCK?]] | At about 27:22.6, 1.3 seconds before the sound ends, in the middle of its code. About 2,407,400 bytes are played |
| [[test-log-files#is-the-sound-beneath-the-voice-in-lock-another-held-sound-at-another-speed|Is the sound beneath the voice in LOCK another held sound at another speed?]] | No match at 1/8 to 8 times the speed. The right side is not a loop but a tone of 58.1 Hz, switched on and off about four times a second |
| [[test-log-files#what-lies-beneath-the-voice-in-lock|What lies beneath the voice in LOCK?]] | Another sound on both sides; source unknown |
| [[test-log-files#was-the-voice-in-lock-cut-into-the-finished-sound|Was the voice in LOCK cut into the finished sound?]] | Very likely: both sides stop together at 26.2 seconds and return at about 33.9 |
| [[test-log-files#what-happens-to-hearthstones-icon-in-lock-while-the-voice-speaks|What happens to Hearthstone's icon in LOCK while the voice speaks?]] | It is absent from about 0:26 to 0:34, and the program is 223 bytes further on after the gap |
| [[test-log-files#how-much-of-a-file-survives-being-played-as-sound-and-compressed|How much of a file survives being played as sound and compressed?]] | Enough to recognize it, not to restore it. Slowing helps mainly against strong compression |
| [[test-log-files#which-file-is-the-hearthstone-icon-in-locks-sound|Which file is the Hearthstone icon in LOCK's sound?]] | The game's own program of May or June 2015, played backward through the whole video |
| [[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|Can LOCK's Hearthstone icon be read in color?]] | Yes, at nine sizes. It is not a negative |
| [[test-log-files#where-do-locks-cube-ball-and-star-come-from|Where do LOCK's cube, ball and star come from?]] | From Doom 3. The left channel is its program file, played backward |
| [[test-log-files#do-pieces-of-locks-sound-lie-where-they-should-in-both-programs|Do pieces of LOCK's sound lie where they should in both programs?]] | Yes: 38 of 40 pieces for Hearthstone.exe and 29 of 40 for DOOM3.exe, in a search of the whole programs |
| [[test-log-files#is-unitys-player-in-locks-left-side|Is Unity's player in LOCK's left side?]] | Yes, version 4.6.5f1: 457 of 465 blocks. Other versions were not tested |
| [[test-log-files#are-both-programs-in-locks-left-side-when-they-are-tested-together|Are both programs in LOCK's left side when they are tested together?]] | Yes, in 50 of 50 and 80 of 80 passages, but almost no unused data was left |
| [[test-log-files#which-file-is-locks-right-channel|Which file is LOCK's right channel?]] | Not found. Very probably GSM. The Hearthstone icon is a Windows icon |
| [[test-log-files#is-locks-right-channel-another-file-of-the-hearthstone-folder|Is LOCK's right channel another file of the Hearthstone folder?]] | No match among 146 files. Files under 72,000 bytes could not be tested |
| [[test-log-files#are-forty-season-15-videos-locks-right-channel-at-full-speed|Are forty season 15 videos LOCK's right channel at full speed?]] | No. They share the method, not the content |

### LOCUS and SLIM

| Test | Answer |
| --- | --- |
| [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|Do season 15's Unreal files come from the same Pong game as HULL's?]] | Very likely: five files of one Pong project. The left paddle, ♐150399, is very likely the file in HULL |
| [[test-log-files#what-does-hulls-second-piece-say|What does HULL's second piece say?]] | Texts of the engine only; 0:12.1 to 0:15.9 cannot be read |
| [[test-log-files#are-both-pieces-of-hulls-sound-from-the-file-of-150399|Are both pieces of HULL's sound from the file of ♐150399?]] | Very likely. Each part of the second piece lies at one place in that file; the two overlap from 12.1 to 15.9 seconds |
| [[test-log-files#which-project-is-hulls-blueprint-from|Which project is HULL's Blueprint from?]] | Very likely a game of Pong built after a public tutorial of March 2015. The file itself was not found |
| [[test-log-files#how-wide-is-the-small-picture-in-rapids-bar|How wide is the small picture in RAPID's bar?]] | Very likely 148 pixels, in three columns; not a table of colors. Source not found |
| [[test-log-files#do-rows-46-to-91-of-rapids-bar-continue-the-color-picture|Do rows 46 to 91 of RAPID's bar continue the color picture?]] | No pixels of three numbers there; the earlier sign came from a white column. No row step found |
| [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|Were this project's tests against mnat's findings fair?]] | Not all. Five go to mnat, nine to this project, one to neither, three stay undecided |
| [[test-log-files#does-mnats-program-undo-goldens-stretch-better|Does mnat's program undo GOLDEN's stretch better?]] | No. It fails on GOLDEN, but finds the length of the pieces by itself where they lie at equal distances |
| [[test-log-files#do-the-entries-of-mnats-list-marked-worth-testing-hold|Do the entries of mnat's list marked worth testing hold?]] | Seven of 38 hold, five are checked in part, 24 are left. FOND and FEND share no part that was found |
| [[test-log-files#do-the-entries-of-mnats-list-that-nobody-had-looked-at-hold|Do the entries of mnat's list that nobody had looked at hold?]] | CRIMP's pictures and the titles yes, HULL's joint change no. 38 of 117 entries are left for later |
| [[test-log-files#do-seven-statements-of-mnat-on-tiles-borders-and-tones-hold|Do seven statements of mnat on tiles, borders and tones hold?]] | One confirmed, one answered before, four in part, one undecided |
| [[test-log-files#do-seven-more-of-mnats-entries-hold|Do seven more of mnat's entries hold?]] | Two confirmed, two in part, one already on a page, two undecided |
| [[test-log-files#do-mnats-entries-that-had-been-checked-only-in-part-hold|Do mnat's entries that had been checked only in part hold?]] | Most were already settled. Titles hold no hidden characters, BROTHER's drawing is no gray layer, BRILL 49999 does not end in a loop |
| [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|Do mnat's remaining findings on sounds and signs hold?]] | Eight hold, among them the AES tables in BROAD; seven do not or are less exact |
| [[test-log-files#which-texts-and-numbers-stand-in-hulls-blueprint|Which texts and numbers stand in HULL's Blueprint?]] | "LPaddle Speed", very likely, with the first letter chosen by sense, and two pairs of numbers that differ by a minus sign |
| [[test-log-files#do-mnats-findings-on-files-as-sound-hold|Do mnat's findings on files as sound hold?]] | Mostly yes. Five confirmed, one improved on, two refuted |
| [[test-log-files#is-the-silence-at-the-end-of-locks-right-channel-the-end-of-the-file|Is the silence at the end of LOCK's right channel the end of the file?]] | Not shown: 13 earlier silences, up to 85 seconds |
| [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|Do the silences of LOCK's right channel identify the file?]] | Not among 4,274 files; each silence is one held piece at the lowest height |
| [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|What are the values in the soundtracks of LOCUS and SLIM?]] | LOCUS: Windows programs, among them two of Command & Conquer 3 and part of a browser engine. SLIM: 16-bit numbers, as a later test showed |
| [[test-log-files#does-locus-2s-sound-hold-the-pictures-and-sounds-of-the-game|Does LOCUS 2's sound hold the pictures and sounds of the game?]] | Yes: three emblems and arrow buttons in color, and three short sounds |
| [[test-log-files#which-exact-files-are-played-in-the-soundtracks-of-locus|Which exact files are played in the soundtracks of LOCUS?]] | Three files of Command & Conquer 3 and one 64-bit `libcef.dll`. No public copy of these exact files was found |
| [[test-log-files#which-published-program-contains-the-libcefdll-of-locus|Which published program contains the libcef.dll of LOCUS?]] | Unreal Tournament, a game on Unreal Engine 4. Nine soundtracks match the public file. Its date of release is open |
| [[test-log-files#which-program-saved-the-wav-file-heard-in-locus|Which program saved the WAV file heard in LOCUS?]] | Audacity, on Windows. All its random noise was predicted from one number |
| [[test-log-files#does-the-dither-in-locus-6-follow-from-audacitys-rule-at-the-crc-32-table|Does the dither in LOCUS 6 follow from Audacity's rule at the CRC-32 table?]] | Yes, predicted 64 values at a time; mnat's places agree to one byte |
| [[test-log-files#can-the-places-of-locuss-soundtracks-be-found-from-the-noise-alone|Can the places of LOCUS's soundtracks be found from the noise alone?]] | Yes. All twelve, exact to the value, once the starting number of the noise is known |
| [[test-log-files#is-the-starting-number-of-locuss-wav-file-a-clock-reading|Is the starting number of LOCUS's WAV file a clock reading?]] | No ordinary use of Audacity would leave it. The agreement stays unexplained |
| [[test-log-files#does-the-likeness-of-the-noise-in-locus-6-depend-on-the-random-starting-memories|Does the likeness of the noise in LOCUS 6 depend on the random starting memories?]] | Yes, 0.881 to 0.994, but not the conclusion |
| [[test-log-files#do-brine-lock-and-the-fire-effect-end-where-audacitys-resampler-ends|Do BRINE, LOCK and the fire effect end where Audacity's resampler ends?]] | Yes, except for Doom 3 in LOCK. The edge names a method, not a program |
| [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|What is the data in the right channel of SLIM 0 and 1?]] | 16-bit numbers opened as VOX, likely an overloaded sound. Which one is unknown |
| [[test-log-files#does-the-publishers-own-update-hold-the-launcher-and-the-game-program-of-locus|Does the publisher's own update hold the launcher and the game program of LOCUS?]] | The launcher: yes, 270 of 271 blocks match. The game program could not be unpacked |
| [[test-log-files#is-root-locus-12-with-its-colours-changed|Is ROOT LOCUS 12 with its colors changed?]] | No. The stored picture is the same, and only the file's color label differs |

### BRINE and BRILL 49999

| Test | Answer |
| --- | --- |
| [[test-log-files#is-javafxs-web-library-played-in-brill-49999|Is JavaFX's web library played in BRILL 49999?]] | Yes, proven, as mnat stated. Java 8 update 66 fits; the nearest builds could not be compared |
| [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|Which copy of libcef.dll is played in BRINE?]] | `libcef.dll` 3.2272.2029, of February 2015: proven for three quarters of the sound. Several programs carried it |
| [[test-log-files#which-file-holds-the-rows-of-brine-12|Which file holds the rows of BRINE 12?]] | `Qt5WebKit.dll` of the video editor Shotcut: proven for a quarter of the sound. Most of the rest is very likely `libcef.dll` 3.2272, a browser engine |
| [[test-log-files#which-program-is-brines-64-bit-windows-program|Which program is BRINE's 64-bit Windows program?]] | 82 seconds of BRINE 0 hold data that is also in `Qt5WebKit.dll`, a web page engine. Its copy was found later, in the video editor Shotcut |
| [[test-log-files#what-is-the-noise-in-brill-49999|What is the noise in BRILL 49999?]] | Computer files. One is very likely an Unreal Engine package, at 2,400 bytes a second |
| [[test-log-files#does-the-second-copy-of-brill-49999-settle-its-voice-its-bytes-and-its-pictures|Does the second copy of BRILL 49999 settle its voice, its bytes and its pictures?]] | Hardly. 0 and 4 settled, the 9s open; seven more passages of the JavaFX library |
| [[test-log-files#do-mnats-claims-on-text-and-mirrored-passages-in-brill-49999-hold|Do mnat's claims on text and mirrored passages in BRILL 49999 hold?]] | Five of seven mirror points confirmed. The two WebKit texts were undecided here and confirmed by a later test |
| [[test-log-files#are-readable-texts-of-the-library-heard-in-brill-49999|Are readable texts of the library heard in BRILL 49999?]] | Yes: a style sheet and a script of WebKit, forward and backward, where mnat placed them |
| [[test-log-files#which-unreal-files-are-played-in-brill-49999|Which Unreal files are played in BRILL 49999?]] | The first is the file of season 15's ♐150399, proven. The second, with 622 objects, was not found |
| [[test-log-files#was-brill-49999-made-from-the-file-of-season-15-or-from-the-public-clip|Was BRILL 49999 made from the file of season 15, or from the public clip?]] | Very likely from the file itself, so its maker had the file and not only the public clip |

### CLEAN, CRIMP, GOLDEN and HOLDOUT

| Test | Answer |
| --- | --- |
| [[test-log-files#are-generation-and-hours-in-cleans-left-channel|Are "generation" and "hours" in CLEAN's left channel?]] | "Generation": five times better than the next word. "Hours": best, mark just missed |
| [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|What do the unclear lines of CLEAN's list say?]] | `!`, a curly quote, `#`, `$`, nothing, `x%x`, a curly quote; at the end ™ ® © |
| [[test-log-files#why-do-holdouts-23-blocks-differ-in-length|Why do HOLDOUT's 23 blocks differ in length?]] | They held 250 stored characters each, counting silent ones |
| [[test-log-files#does-the-order-of-the-template-explain-the-list-in-holdout|Does the order of the template explain the list in HOLDOUT?]] | No. The one box heard agrees with no public file |
| [[test-log-files#does-a-second-copy-settle-the-date-of-goldens-event-log|Does a second copy settle the date of GOLDEN's event log?]] | No. The copy is read better, but the date stays open |
| [[test-log-files#does-holdouts-blueprint-descend-from-the-first-person-template|Does HOLDOUT's Blueprint descend from the First Person template?]] | Undecided. One box number fits best, by a small margin |
| [[test-log-files#is-the-blueprint-in-holdout-the-one-whose-index-is-played-in-belt-and-rate|Is the Blueprint in HOLDOUT the one whose index is played in ⊕BELT and ⊕RATE?]] | Undecided. Unrelated Blueprints agree as well |
| [[test-log-files#which-file-was-holdout-cut-from|Which file was HOLDOUT cut from?]] | Very likely the search index of an Unreal Engine Blueprint. Which Blueprint is unknown |
| [[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|In what order were HOLDOUT's noises cut, and from what?]] | One after another from one long sound, a to z, then A to Z. Proven |
| [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|Does a search with short pieces name the file behind another sound?]] | ⊕BELT 6 and 18: a map of Unreal's Starter Content. Otherwise the kind of file only |
| [[test-log-files#which-of-three-dates-does-goldens-event-log-carry|Which of three dates does GOLDEN's event log carry?]] | Open: April 2016, then June 2015; March 2017 fits worst |
| [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|Can GOLDEN's event log be read better, and from which year is it?]] | Better: two logs, likely Windows 10. The date is open; April 2016 fits best |
| [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|What is the short pattern in CLEAN's left channel?]] | A text file: the characters of the old MS-DOS set, one to a line. Proven |
| [[test-log-files#does-crimps-word-go-on-after-a-pause-and-is-its-flicker-in-recover|Does CRIMP's word go on after a pause, and is its flicker in RECOVER?]] | Yes. Word and picture go on where they stopped, at all five pauses. The flicker is in RECOVER at 4.00 seconds |
| [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|What is under the repeated pieces of GOLDEN's sound?]] | A Windows event log: numbered records that name AppReadiness and SettingSync. Its pitch was raised 3.19 times |
| [[test-log-files#can-holdout-be-read-without-the-poem|Can HOLDOUT be read without the poem?]] | Yes, at 97.5% of the characters, in a third attempt. Eight capitals, q and z come out wrong |
| [[test-log-files#what-are-holdouts-one-second-pieces-and-do-they-hold-anything|What are HOLDOUT's one-second pieces, and do they hold anything?]] | A text: one second for each character. It is the poem, with two passages that were not known. Proven |

### Dates, accounts and video files

| Test | Answer |
| --- | --- |
| [[test-log-files#which-played-files-hold-uncompressed-pictures-hull-broad-brill-49999-brine-or-belt|Which played files hold uncompressed pictures: HULL, BROAD, BRILL 49999, BRINE or ⊕BELT?]] | BROAD: two icons of Silverlight at 29:29. None in HULL, BRINE and the readable part of ⊕BELT; BRILL 49999 open |
| [[test-log-files#are-there-uncompressed-pictures-in-the-files-played-in-hull-broad-brill-49999-brine-and-belt|Are there uncompressed pictures in the files played in HULL, BROAD, BRILL 49999, BRINE and ⊕BELT?]] | None was recognized; a later test found two icons in BROAD |
| [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|Who changed the speed of the videos, the creator or YouTube?]] | Very likely the creator's side for BRINE and all speeds under 30. Likely YouTube for LOCK, RELOCK and BRILL 49999 |
| [[test-log-files#were-any-of-the-videos-made-with-shotcut|Were any of the videos made with Shotcut?]] | No trace found. Shotcut did not change the speed of eight works. Most other copies cannot answer the question |
| [[test-log-files#posting-times-inside-tweet-numbers|Posting times inside tweet numbers]] | One queue. Failed posts were skipped |
| [[test-log-files#were-the-missing-tweets-ever-online|Were the missing tweets ever online?]] | At most 3%, 10% and 19%, in the three periods for which the count was saved |
| [[test-log-files#were-nils-gaps-already-there-in-june-2016|Were NIL's gaps already there in June 2016?]] | Yes, the same 102 |
| [[test-log-files#did-depth-go-straight-on-in-november-2016|Did DEPTH go straight on in November 2016?]] | No. It repeated 28154 to 28512 first |
| [[test-log-files#do-seven-short-recordings-change-the-pause-before-nils-tweets|Do seven short recordings change the pause before NIL's tweets?]] | Yes, by about a tenth of a second, as mnat published. On YouTube there is no such step |
| [[test-log-files#pauses-at-brills-missing-numbers|Pauses at BRILL's missing numbers]] | Longer, but that proves little |
| [[test-log-files#why-do-the-brill-files-change-at-21002|Why do the BRILL files change at 21002?]] | They are a better kind of YouTube copy. The videos did not change |
| [[test-log-files#the-second-channels-dates-and-its-link-to-the-first|The second channel's dates, and its link to the first]] | The first channel's own page linked to the Google+ page. Two dates corrected |
| [[test-log-files#who-ran-the-second-twitter-account|Who ran the second Twitter account?]] | Nothing ties it to the first |
| [[test-log-files#do-the-disputed-accounts-share-the-accepted-ones-file-habits|Do the disputed accounts share the accepted ones' file habits?]] | Cannot tell. ROOT is LOCUS 12 |
| [[test-log-files#which-repeats-are-a-change-of-speed|Which repeats are a change of speed?]] | 12 disputed works were made at 25 a second (proven where dots are clear, very likely in NODE and GEN). LOCUS, STEM, MOTH and CULLET were not: their dots are new |
| [[test-log-files#do-the-videos-state-two-different-picture-sizes|Do the videos state two different picture sizes?]] | No, in 100,564 files |
| [[test-log-files#is-there-data-in-the-videos-that-players-skip|Is there data in the videos that players skip?]] | No |
| [[test-log-files#do-four-statements-about-lengths-frame-rates-and-upload-times-hold|Do four statements about lengths, frame rates and upload times hold?]] | Partly: four numbered clips have 15 frames a second; three lost EL tweets are dated |

### What archives still hold

| Test | Answer |
| --- | --- |
| [[test-log-files#brills-116-gaps|BRILL's 116 gaps]] | The archives lack the same 116 |
| [[test-log-files#the-february-2016-list|The February 2016 list]] | 3 of 48,262 are missing |
| [[test-log-files#thumbnails-of-lost-videos|Thumbnails of lost videos]] | Gone |
| [[test-log-files#how-long-did-the-script-wait-between-two-clips|How long did the script wait between two clips?]] | Fixed waits, changed several times, 0.6 to 109 seconds |
| [[test-log-files#nil-and-depth-from-twitters-servers|NIL and DEPTH from Twitter's servers]] | Gone |
| [[test-log-files#are-the-copies-that-people-said-they-had-saved-still-reachable|Are the copies that people said they had saved still reachable?]] | One, without lost videos: a pack of the second channel's BRILL, with 99 new sound tracks and 98 preview pictures. The 2016 database is gone |
| [[test-log-files#the-communitys-old-database|The community's old database]] | No copy found |
| [[test-log-files#are-seven-reuploads-found-on-youtube-genuine|Are seven reuploads found on YouTube genuine?]] | Not decided for six. 230511 is very likely a copy of a known video |
| [[test-log-files#is-a-better-copy-of-any-video-already-held|Is a better copy of any video already held?]] | For BRINE yes, by a few decibels, and for LANYARD's picture. For most videos no |
| [[test-log-files#were-the-mp4-files-counted-as-second-copies-really-copies|Were the MP4 files counted as second copies really copies?]] | Not those of CLEAN and SLIM: they had been made here from the WebM. CLEAN's letters and list hold in YouTube's own MP4; the loop at its end stays undecided |
| [[test-log-files#which-tags-did-the-videos-have|Which tags did the videos have?]] | 101 of 314 second-channel videos had tags; the first channel's are unknown |
