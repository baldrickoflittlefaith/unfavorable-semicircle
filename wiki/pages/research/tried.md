---
title: What the community tried
names: [list of things accomplished tried, list of things tried, list of ideas]
also: {test-log: }
tags: [found by the community, tables and lists]
order: 5
summary: "The attempts that the community recorded before this project, grouped by the question they were meant to answer. For each: the method in one sentence, what came of it, and what is known now."
sources: [List_of_Things_Accomplished_Tried, List_of_Ideas, HARVEST, LOCK, HOLDOUT]
evidence:
  - analysis/holdout-file/text.txt | the text read from HOLDOUT
---
[[what-is-this|Unfavorable Semicircle]] is a series of more than 180,000 abstract videos, posted from 2015 on: short clips with one color and one spoken letter, and long videos of changing colors and noise. Since 2016 volunteers have tried to find out what they contain. This page lists their attempts by the question behind them.

Laying the colors out in rows gave pictures, using them as positions in space gave shapes, and drawing the sound as an image gave the icons of two computer games. Attempts to find a coded message gave nothing, except where the sound turned out to be [[text-in-sound|plain text]], which this project read in December 2026.

In the tables, the second column gives what the community found, and the third what this project added in December 2026. It is empty where nothing was added. [[coverage]] shows, for every video, which techniques this project has tried. Names of people are those of members of the community, and names in capitals are titles of videos or series. The list comes from a [2016 Reddit guide](https://www.reddit.com/r/UnfavorableSemicircle/comments/4cv2e9/unfavorablesemicircle_start_here/) that the community kept adding to. The [[words|glossary]] explains recurring terms.

## Pictures and shapes in the colors <span id="pictures"></span><span id="pictures-and-shapes-in-the-colours"></span>

The question was whether the plain colors, shown one after another, form something. In many videos the colors are the pixels of a picture, and in some the corners of a 3D shape.

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **[[composites|Composites]].** One picture is made from a whole video | **Worked.** Tomas F began in April 2016. Pictures in many videos, among them [[lock|LOCK]] and its copy [[relock|RELOCK]]: see [[composites]] | [[true-sizes|The true sizes]] of many of them, and [[making-composites#calculated-width|a calculation of the row length]] from the colors alone |
| **3D composites.** The red, green and blue of each color are used as a place in space | **Worked**, first for [[breadth|BREADTH]], then for [[dual|DUAL]], [[locus|LOCUS]] and [[fend|FEND]]. For others it was unclear whether a shape was meant | [[3d-composites|Thirteen shapes]], among them [[stem|STEM]], [[cullet|CULLET]], [[diagonal|DIAGONAL]] and [[point|POINT]]. The four videos of [[slim|SLIM]] send [[slim#the-surface|one closed surface]] about six times. Its colors do not show it, and it was recovered from the way its corners are connected. Most are lists of small faces and not loose points |
| **Splitting a composite into layers.** Pixels of one kind are shown without the others | Done for [[harvest|HARVEST]] by tukkek. [A beginner's guide](https://imgur.com/a/decomposing-guide-xto0OgC) exists | One of its panels is [[harvest#taking-the-picture-apart|two pictures woven together]] |
| **Other places in the frame.** A composite is made from one chosen pixel of each frame, not from its main color | [One experiment](https://www.unfavorablesemicircle.com/lock_heatmap_composites.pdf) on LOCK, based on a map of where its black dots fall | The dots are [[lock#do-the-frames-hide-anything-else|as even as chance predicts]] |
| **Video scopes.** Graphs show how bright each column of a picture is | Clear structure in a few videos, noise in others: see [[video-scopes]] | |
| **Rebuilding videos from scratch,** to learn how they were made | **Worked**: see [[making-composites]] | [[how-it-was-made|How the videos were made]] and [[programs|with which programs]] |

## Codes and messages in the frames <span id="codes-in-the-frames"></span>

The question was whether the frames hold more than their picture. No code or message has been found in this way.

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **XOR of a whole series.** Its videos are compared bit by bit, so that equal parts cancel and only differences remain | Done by Piecat. Regular strips in [[fond|FOND]] | Explained: they are only [[fond#xor|repeated frames]] [@fond-7] |
| **Steganalysis.** Statistical tests look for data hidden inside a picture | [Run on LOCK and part of BRINE](https://www.reddit.com/r/UnfavorableSemicircle/comments/4khjim/steganalysis_results_on_incomplete_brine_lock/). Fiddlerblue's program reported hidden data in both, but also in unrelated pictures | |
| **Piet.** A picture is run as a program in Piet, a language written in colored blocks | Suggested for [[delock|DELOCK]] on [February 28, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/486taw/), by a user whose account has since been deleted, and tried by piecat on March 2. It [did not get far](https://www.reddit.com/r/UnfavorableSemicircle/comments/48n3p0/ufsc_attempting_to_run_delock_as_a_piet_code/) | [[test-log-letters#does-a-picture-speak-as-a-piet-program-or-as-bits-of-characters|60 pictures were run]], each in eight ways. None puts out text. mnat had tried LOCK |
| **Timing.** The length of time for which each picture is shown is read as a code | [Done](https://www.reddit.com/r/UnfavorableSemicircle/comments/48gv41/analysis_of_delock_image_durations/) for DELOCK by tomasfra in March 2016, no meaning found | |
| **[4D color barcodes](https://www.reddit.com/r/UnfavorableSemicircle/comments/49s59l/patent_4d_color_barcode_for_high_capacity_data/).** The colors are taken for a patented barcode that stores much data | Suggested by proggR in March 2016, not shown | |
| **Statistics on LOCK.** The brightness of its frames was counted and searched for patterns | electrojustin, November 2021: dark and bright frames come in runs. [Notebook](https://colab.research.google.com/drive/1NAhrJauh9A68kW-Jb2XqYDN6uZz8AlF9?usp=sharing), [data](https://drive.google.com/file/d/1leBHpNLow7Uw383cl7GD-GW_pQRBg2hb/view?usp=sharing) | Explained: the runs [[lock#do-the-frames-hide-anything-else|come from the picture]] |
| **Encoding errors.** The faults in the video files were examined for a purpose | According to the 2022 [[answers|answers]] of an account that is likely the creator's, the errors were made on purpose: "a bit of datamoshing," which means damaging a video file for the effect. See [[exploits]] | |

## Origin of the sounds <span id="sound"></span>

Two old songs were recognized by ear. The other sources were found by undoing a change of speed or by comparing sounds.

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **Searching archives of old records** for a song that is heard | **Worked.** [[retio|RETIO]] through archives of [wax cylinders](http://cylinders.library.ucsb.edu/index.php) and [78s](http://adp.library.ucsb.edu/), then DELOCK and [[redloc|REDLOC]] | |
| **Undoing a slowing that leaves the pitch unchanged,** thought to be that of the sound editor Audacity | **Worked** for [[neo|NEO]], whose sound was 30 seconds slowed to seven and a half minutes. What it was is unknown | The method agrees with Audacity's, but [[programs#slowing-without-a-change-of-pitch|other programs use it too]] |
| **Changing pitch or speed** until something is recognized | No general recipe. Some tracks turn into sounds from other videos. LOCUS, played several hundred times faster, sounds like a data transmission | Four cases are explained. LOCUS's sound is [[locus#files-in-the-sound|four computer files]].<br>HARVEST holds REDLOC slowed 2.05 times and a recording slowed 70.56 times.<br>[[clean|CLEAN]] slows [[clean#the-left-channel|a list of characters]], played as sound, about 4 times at most steps.<br>[[rate|⊕RATE]] begins with [[test-log-soundtracks#is-the-music-of-brother-one-score|the notes of ⊕BROTHER 16, played again]] with samples 1.132 times slower and at a tempo 1.144 times slower |
| **Making out the speech** in [[crem|CREM]] by ear | Partial transcripts that disagree | Very likely [[poem|the poem]] |
| **Sorting the clips of [[depth|DEPTH]]** by their sound | tomasfra counted 100 different sounds on June 17, 2016, or soon after. They are cut from one longer recording or a few | All 100 are in order. Copies in the video [[574016]] and, under the noise, in [[brine|BRINE]] placed 27 of them, and [[depth#order-of-the-sounds|the random number generator that selected the files]] gives the order of all [@depth-4]. What the recording says, if anything, is unknown |
| **Reading the labels in a file.** One copy of [[love|LOVE]] is labeled LAME 3.99.5, the name of a program that makes MP3s | Its origin was an open question | Likely the site used to download that copy added the label. The copy held here has none. The sound [[love|was an MP3 once]], though. At least [[soundtrack-measurements#soundtracks-once-stored-as-mp3|20 of the soundtracks held]], one of them only in part, were MP3s, and 5 more very likely |

## Data, signals and text in the sound <span id="data-in-the-sound"></span>

The question was whether the noise carries information. In many videos it does, although not as a signal made for sending, because computer files and texts were opened as if they were sound. The first signs were pictures that the community saw in the sound of LOCK.

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **The sound as a file.** The sound is taken for the bytes of a computer file | [Suggested by Babokon](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i7rgh/) in May 2016: "look at the sound not as audio, but as a file with data stored inside it." In May 2017 Freezepond asked on Discord about exporting the sound as a picture or a program | **Right** for several videos: see [[season-15-files]] and [[lock-sound]] |
| **Audio composites.** The heights of the sound wave are drawn as light and dark pixels in rows | **Worked** for LOCK and others, first by N25_CT13 in December 2023: see [[audio-composites]]. noxxy suggested on February 10, 2024, that the pictures lie in a program file, and tukkek wrote a script the next day to search for the start of one. The marks it found in April 2024 [[test-log-files#do-the-file-marks-in-locks-sound-show-hidden-files|come from the form of the sound]], not from files | The pictures in LOCK's sound are icons and other images stored in [[lock#the-program-of-hearthstone|the program files of two games]], which were played as sound |
| **Listening to [[holdout|HOLDOUT]].** The community noticed that the kind of noise changes only on whole seconds, "as if the audio is segmented" | Something else was thought to lie in the noise. Nothing was read | Read on December 24, 2026: [[holdout#the-poem-in-the-noise|each second is one character]]. 34 different noises stand for 24 small letters, 9 capitals and the space, and spell the poem about eight times. All 5,495 seconds with sound fit one text of 708 characters [@holdout-1]. [[test-log-files#what-are-holdouts-one-second-pieces-and-do-they-hold-anything|The text is proven]], and so is the order of the 23 blocks from which the sound was joined. That they were [[programs#joined-files|numbered files, joined in the order of their names]], is very likely |
| **Working out [[fend|FEND]]'s pulses** as letters | N25_CT13 thought of an alphabet | Read: the sound is [[text-in-sound|text]] |
| **[FSK](https://en.wikipedia.org/wiki/Frequency-shift_keying).** The sound is decoded like that of a modem, which sends data as two or more tones | [Proposed](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b3c5n/theory_audio_is_fsk_encoded_data_stream/) by aceoyame in March 2016, nothing decoded. In February ewleonardspock had [thought of a dial-up modem](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hak5/) | [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|A search with detectors tried on real modem calls]] found no message. The data part of a fast modem would not be recognized |
| **GSM.** LOCK's right channel is read as GSM audio, the sound format of mobile telephones | Suggested by N25_CT13 in November 2024. Nothing decoded | The format is very likely right, but the file is unknown. Once the slowing is allowed for, it [[test-log-sound#does-locks-right-channel-repeat-in-gsm-blocks|repeats in blocks of about 160 samples]], as GSM does. [[test-log-files#which-file-is-locks-right-channel|2,748 files]], and then [[test-log-files#is-locks-right-channel-another-file-of-the-hearthstone-folder|146 more]], were compared with it, and later [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|1,326]] and [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|4,274]]. None matches. The file likely has about 213,000 to 220,000 bytes |
| **Radio signals.** LOCK is put through decoders for [slow-scan TV](https://en.wikipedia.org/wiki/Slow-scan_television) or fax, which send pictures, or [PSK](https://en.wikipedia.org/wiki/Phase-shift_keying), which sends data | Slow-scan TV was [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/46lgn0/) on February 19, 2016, by a user whose account has since been deleted. piecat [tried](https://www.reddit.com/r/UnfavorableSemicircle/comments/4btk38/) in March. Nothing readable | |
| **Morse.** LOCK is slowed down four times and heard as Morse code | Princeton King read "fear" in January 2022. No record was found of anybody else reading it | |

## Meaning of the spoken letters and numbers <span id="letters-names-and-numbers"></span>

In most short clips a voice says one letter or digit. No message has been found in them.

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **Transcribing** the spoken characters | Begun by bruccoli and yohan12 with [the 1s and 0s](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/) in February 2016. Tomas F [transcribed most of the numbered videos](https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/partial_bulk_transcription_of_numbered_videos/) and [[brill|BRILL]] from March | Done again and corrected, by [[unknown-voice#which-sound-is-which|matching each clip to its place in the full reading]] |
| **Looking for a message** in the transcripts | Nothing | Nothing. In five series on Twitter [[posting-machine#random-numbers|a random number generator]] selected the characters. For YouTube see [[letters]] |
| **Statistics** on the [[original-series|original numbered series]] | electrojustin, November 2021: [notebook](https://colab.research.google.com/drive/1q0DmzKY7eztm-nfwFjRrgRq5BvzMG_hn?usp=sharing), [data](https://drive.google.com/file/d/1zt7h4mA1zBIy42wpXoOuMS0NzXvtliS2/view?usp=sharing) | |

## Meaning of the names <span id="names"></span>

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **Anagrams.** The letters of a title are put in another order | Many threads, nothing of substance | |
| **How the title words were chosen** | | [[names-and-numbers#how-the-words-were-chosen|Tested]]: the words are shorter and more common than an even draw from a dictionary. Otherwise undecided |
| **The name "Unfavorable Semicircle"** was searched for a meaning | The 2022 answers say it was "designed to be weird/mysterious," and that it "implies ½ of the picture is only ever seen." They do not explain this further | |
| **BRILL as a known word:** Brill tagging, a method of labeling words, or the [Brill Building sound](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bpzpl/the_brill_building_sound_by_1962_the_brill/), a style of pop music | No link found | |
| **[[cab|CAB]] as a file ending.** The clips are read as parts of a `.cab` file, an archive of files | [Suggested by its_safer_indoors](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c7822/all_cab_videos_zip_file/) in March 2016, and looked at by mechaPantsu and piecat | Explained: the bytes are [[sequence|the letters of one word]] |

## Relations between the videos, and their posting <span id="files"></span>

| Method | What the community found | Added in December 2026 |
|---|---|---|
| **Comparing BRILL, BRINE and the rest** by their frames | **Answered**: their frames show parts of [[brill-family|one picture]] | [[numbered-second-channel|Ten numbered videos]] are BRINE again |
| **Comparing LOCK with the numbered videos** | melezov, March 2016: [over 90% had no match](https://www.reddit.com/r/UnfavorableSemicircle/comments/4951kc/) | |
| **Studying the times of posting** | **Answered**: a script did it, as its_safer_indoors [showed for Twitter](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ql0qk/) in June 2016. See [[posting-machine]] | |
| **Comparing the lengths of FOND's videos.** YouTube gave 27:45, but they played for 23:45 | Some minutes seemed to be missing or hidden | None are hidden: the picture ends at 23:45 and the sound at 27:45. The last four minutes repeat earlier sound. See [[fond]] |

## Suggested and not carried out <span id="still-open"></span>

- **Composites:** laying them over one another, or putting separated layers back together in different colors. The first was done in part by this project, which [[test-log-pictures#subtracting-one-long-video-from-another|subtracted 253 pairs of long videos]] from each other and [[test-log-pictures#do-other-pictures-share-scattered-pixels-and-what-is-the-grain|looked for pixels shared between pictures]]. Only the known piece of DUAL in GOLDEN was found.
- **3D composites** of just the interesting part of a picture, or with the colors described in another way than by red, green and blue (RYB, CMY, HSV or HSL). The second was tried on [[dual|DUAL]], and [[test-log-colours#do-duals-points-fit-another-colour-system-or-four-inks|did not show which fits best]].
- **More audio composites,** and more scopes, including [vectorscopes](https://en.wikipedia.org/wiki/Vectorscope), which draw the colors of a picture on a wheel.
- **One subject at different zooms.** It was to be checked whether some composites show this. [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|A comparison of all pairs]] at their true sizes and at others found only the known families. Pieces that cover a quarter of a picture or less were often missed.
- **Distortion and [[dc-offset|DC offset]],** a wave that does not rest at the middle: how they were made, and why. Where text is played as sound, the text itself gives the offset.
- **HARVEST, SLIM and [[rapid|RAPID]] together.** Amazing Doctor proposed that they belong together. Half of the idea, that HARVEST and RAPID are the same length, does not fit the copies held here (9:43:20 and 2:18:53). HARVEST and SLIM do share a method: each has a computer file in its sound, very likely opened in the same telephone format, VOX. [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|SLIM's file was not found in HARVEST's]].

This project's own [[failed-attempts|failed attempts]] have a page of their own. Ideas about the purpose of the videos are compared in [[theories|Theories]], and [[investigation#wrong-turns|How it was investigated]] lists those that did not hold.
