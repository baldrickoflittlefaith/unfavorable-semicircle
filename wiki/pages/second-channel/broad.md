---
title: BROAD
family: Pictures
tags: [one pixel per frame, computer file as sound, in the 2022 answers, first published by mnat]
summary: "A million frames across ten videos, forming one faint, circuit-like picture of 1,000 × 1,000 pixels, whose subject is unknown. 64.8% of the sound is files of Microsoft Silverlight, an add-on for web browsers, played as if they were recordings."
date: 2017-03-30
until: 2017-04-04
count: "10"
held: "all"
group: second
state: solved
shows: "A faint, circuit-like picture, 1000 × 1000"
channel: "[[second-channel|Second channel]]"
length: "55:33 each"
sources: [BROAD]
evidence:
  - analysis/broad-rest/joint.txt | the wave solved as file plus layer
  - analysis/broad-rest/lead_check.txt | the share of the files, checked with a second program
  - analysis/broad-program/cover.tsv | which file plays when, with the bytes
  - analysis/broad-program/lead_check2.txt | the file's digest and the longer pieces, checked apart
  - analysis/broad-program/map.py | draws the map and makes the sound clip
  - analysis/hull-broad-bytes/lead_check2.txt | the text at the end, checked apart
  - viewer/build.py | compares the soundtracks, bit for bit
  - analysis/second-pages/widths.txt | the search for a row length
  - analysis/mnat-repo/files/small.txt | the tones as fractions of the rate
  - analysis/true-sizes-page/check.txt | the row lengths of the flat pictures
  - analysis/crimp-page/rates.py | finds the rate of the sound, which it is not given
  - analysis/crimp-page/rates.txt | its output, for HULL and BROAD
  - analysis/resting-low/grid.py | compares the places in a turn of eight values
  - analysis/resting-low/along-broad.txt | the tones along the whole sound
  - analysis/resting-low/fours.txt | the distances at which values are alike
---
::image Broad_combined.full.png | [[composites|Composite]] of the ten videos BROAD 0 to 9, with 1,000 rows

BROAD is ten videos of 100,000 frames each, 55:33 at 30 frames a second. Together they are one picture of 1,000 × 1,000 pixels, whose subject is unknown. Their common soundtrack plays files of a computer program.

::video series/broad-0

| Subject | Finding | Certainty |
| --- | --- | --- |
| Picture | 1,000 × 1,000 pixels, one for each frame | Proven |
| Subject of the picture | A faint pattern like a circuit | Unknown |
| "DOG" and "LUNA" in it | Tested, no better than chance | Unlikely |
| Sound | Values that change at one steady rate, 4,419.19 a second. The same in all ten videos | Proven |
| Source of the sound | 64.8% is [files of Microsoft Silverlight 5.1.20513.0](#silverlight) | Proven |
| A layer over the files | [Noise below about 480 Hz](#the-layer), source unknown | Proven that it is there |
| The other 35% | [Computer files too](#file-or-recording). Which ones is unknown | Very likely |
| A voice in the sound | [Three passages](#the-passages-that-resemble-a-voice) resemble muffled talk. All three play a program file, the last only in part | Unlikely |

## Size of the picture <span id="the-size-1000-1000"></span>

Two separate facts give the same size of 1,000 × 1,000 pixels. Ten times 100,000 frames is exactly 1,000 squared, as the community member hellajt noticed. In addition, frames 1,000 apart are more alike than those at any other distance from 300 to 1,100. They score 0.20, where 1 is identical, and the middle score of all these distances is 0.001[@1].

Because there are no repeated frames, [[true-sizes|every frame is a pixel]], and each video holds 100 rows.

## The picture

Many rows and columns are empty, which breaks the shapes into dots. Filling them brings the lines together:

::image analysis/pictures-study/gallery/broad-1000-rows-filled.png | The upper part of the picture, with the empty rows and columns filled in by this project. The white streaks near the lower edge of the whole picture lie outside this part
::image broad_narrow.png | The community's version, reduced to 978 × 568 pixels

The result looks like a faint circuit. The top left panel of [[golden|GOLDEN]] has a similar look.

The community member Broomstick could "almost see" the words "DOG" and "LUNA". Another, tukkek, pointed out that the game [DOTA](https://en.wikipedia.org/wiki/Defense_of_the_Ancients) has a hero called Luna who rides a dog, and that DOTA began as a mod of Warcraft 3, which shares its world with [[references#hearthstone|Hearthstone]]. [[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|Both readings were tested]] and neither is better than chance. DOG consists of four rows of seven pixels, with the empty rows between them left out. With up to two wrong pixels, words of three letters appear in 19 places of BROAD, and in 15 to 20 places of the mirrored or turned picture. LUNA fits at 0.681, and the word WILL fits elsewhere at 0.756.

::image analysis/drawn-letters/broad-dog-luna.png | The two cut-outs (left) and the same places in the untouched picture (right), where orange frames mark the part that was cut out

::image analysis/audit/broad-words.png | The two parts, enlarged from the community's copies ([DOG](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/broad_dog.png), [LUNA](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/broad_luna.png))

The [[answers|2022 answers]], likely from the creator, call it "layered noise/patterns, started from spiral shape looking a bit like the [Golden Record](https://en.wikipedia.org/wiki/Voyager_Golden_Record)", the picture said to be behind [[lock|LOCK]]. A comparison with LOCK's picture found no match, although a bent or cropped copy could be missed. No spiral has been recognized. [[test-log-pictures#do-the-lines-of-broad-run-along-a-spiral|A search for one]] along the directions of the lines could not decide the question.

The colors plotted in 3D make no known shape:

::cloud all/broad

## The sound

All ten videos have the same soundtrack, bit for bit in the saved copies. The community had noted this for BROAD 0 to 4, with the gap and the change described here. It is a mono thrum that grows stronger about sixteen minutes in, drops out for two seconds just before 33 minutes, and is silent for the last 2 minutes 15 seconds, from 53:18.

### The rate

A list of values can change only at the ticks of one clock. The moments at which the wave changes were therefore searched for a steady rhythm, by [[hull#how-the-rate-is-found|the method described at HULL]]:

::image analysis/crimp-page/broad-rate.png | The search for BROAD's clock. The upper graph shows 7 milliseconds of the sound, with the ticks of the clock found below as orange lines. The lower graph shows the strength of every rhythm in the moments of change, over 30 seconds from 31:40. [The place in the sound viewer](/wiki/sound-viewer#series/broad-0&t=1900&s=1&f=0-8000)

The last column is the control: the highest score of a sound of the same kind without a clock.

| Thirty seconds from | Strongest rhythm, a second | Times its surroundings | Control |
| --- | --- | --- | --- |
| 1:35 | 4,419.20 | 28.7 | 5.5 |
| 11:37 | 4,419.23 | 8.0 | 4.6 |
| 26:24 | 1,104.80, a quarter of the rate | 52.2 | 12.9 |
| 31:40 | 4,419.21 | 21.1 | 4.3 |
| 49:22 | 4,419.20 | 17.2 | 4.2 |

At 26:24 the rate itself is there as well, at 23.8 times. Stretches of 300 seconds give it more exactly, as 4,419.19[@2].

### Files of Microsoft Silverlight <span id="silverlight"></span><span id="the-end-a-windows-program"></span>

The sound is proven to play [[test-log-files#which-files-are-played-in-broad|four files]] of Microsoft Silverlight 5.1.20513.0, a version of July 2013[@7]. [Silverlight](https://en.wikipedia.org/wiki/Microsoft_Silverlight) was a free add-on that let web browsers play video and run programs. [[test-log-files#what-lies-over-the-files-in-broad|Together the four files fill 64.8% of the soundtrack]][@4]. The same files read backward fit nowhere.

::image analysis/broad-program/map.png | Plan of the files played in the course of the sound, according to the first test, which named the file in 45.6% of the 12,432 quarter seconds with enough sound to compare. A later test raised the share to 64.8%
::sound analysis/broad-program/broad-then-file.mp3 | Five seconds of BROAD from 31:40, followed by the same bytes of `agcore.dll`, played by this project at the same rate

| File | Its purpose in Silverlight | Quarter seconds explained, first test |
| --- | --- | --- |
| `agcore.dll` | The main library | 4,778 |
| `System.Windows.dll` | Windows, buttons and text for programs | 493 |
| `Silverlight.ConfigurationUI.dll` | Texts and pictures of the settings window, among them [two icons that can be drawn from the sound](#silverlight-icons) | 334 |
| `System.Runtime.Serialization.dll` | Storing data | 52 |

<details class="data" markdown="1"><summary>The files of Silverlight, and how they are taken from Microsoft's disc</summary>

Microsoft offers this version on [the disc of Visual Studio 2013](https://download.microsoft.com/download/A/F/1/AF128362-A6A8-4DB3-A39A-C348086472CC/VS2013_RTM_PRO_ENU.iso) (3 GB). The free program [7-Zip](https://www.7-zip.org) takes the installer from the disc and the four files from the installer, without running it:

```
7z e VS2013_RTM_PRO_ENU.iso packages/Silverlight/5.0_DRT/Silverlight_Developer.exe
7z e "-t#" Silverlight_Developer.exe 2.7514_1.cab
7z e 2.7514_1.cab silverlight.7z
7z e silverlight.7z Silverlight.msp
7z e Silverlight.msp PCW_CAB_Silver
7z e PCW_CAB_Silver coreDLL System.WindowsDLL
7z e PCW_CAB_Silver silverlightconfigurationuiDLL systemruntimeserializationDLL
mv coreDLL agcore.dll
mv System.WindowsDLL System.Windows.dll
mv silverlightconfigurationuiDLL Silverlight.ConfigurationUI.dll
mv systemruntimeserializationDLL System.Runtime.Serialization.dll
```

The commands after the first were run again on December 26, 2026, on a kept copy of the installer. The four files have the checksums stated with the programs in the box "Check it yourself".

</details>

The source was found from the last 0.4 seconds before the silence, from 53:17.955, which had been read first. They hold the end of a **manifest**, a standard text that says which rights a program needs, the filler `PAPADDINGXXPADDING` that Microsoft's tools write behind it, and the beginning of a signature. A digital **signature** shows who made a file and that nobody has changed it since. Of 63,947 files compared, a single one ends in this way.

<span id="the-signature"></span>The signature makes the identification certain. It contains a **digest**, 20 bytes calculated from the whole file, so that another file has another digest. At its place in BROAD:

| Compared | Likeness |
| --- | --- |
| The digest of `Silverlight.ConfigurationUI.dll` | 0.997[@3]; 0.991 in a check by separate code |
| The best of 7,142 other signatures | 0.760 |
| The best of 20,000 other orders of the same 20 bytes | 0.851 |

The certificate in the signature, read earlier, was valid from September 4, 2012, to December 4, 2013, which agrees with July 2013.

<span id="silverlight-icons"></span>`Silverlight.ConfigurationUI.dll` stores the Silverlight emblem without compression, at 48 × 48 and 16 × 16 pixels. [[test-log-files#which-played-files-hold-uncompressed-pictures-hull-broad-brill-49999-brine-or-belt|Both are proven to be in the sound]] and can be drawn from it at the calculated places, from 29:29.1 to 29:31.2 and from 29:31.3 to 29:31.5[@5]. Their [[words#term-match-correlation-or-likeness|likeness]] to the genuine icons is 0.696 and 0.710; at 2,000 other places of the sound it is at most 0.162 and 0.348. They are part of the program file. A blind search missed the larger one.

::image analysis/file-pictures/broad-icons.png | The two icons decoded from BROAD's sound, each above the same icon in the genuine file. The first four columns are the four values of a pixel, and the fifth combines them in color

mnat found the source independently and published it on December 24, 2026. The [findings of the next day](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) name four libraries, two of them with the same version, with 60% to 64% of the sound[@6]. They also list the opening of a Windows program at value 7,770,078 and a Microsoft signature at 4,592,919, without naming their files. The map above explains both. The first is 29:18.3, within 60 values of the calculated beginning of `Silverlight.ConfigurationUI.dll`. The second, at 17:19.3, is the signature of `agcore.dll`, which ends at 17:21. The tables for the encryption method [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) that mnat found [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|are confirmed]]: calculated from the published standard, they stand at 9:17.6 to 9:19.8, within `agcore.dll`.

A first check of the four files missed its criterion, with 25 of 30 places where 27 were required; a later test passed.

The version was found on the installation disc of Microsoft's programming tool Visual Studio 2013. Because Silverlight was also given out by itself, the files do not show that Visual Studio was used. They were several years old when BROAD was posted.

### The part not explained <span id="file-or-recording"></span><span id="file-or-recording-for-the-rest"></span>

The other 35% match none of the 189 files of this version. Three observations suggest that they are files as well:

- At 74 places the values [[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|repeat in rows of a whole number]], mostly 8, 10, 12, 16, 18 or 24.
- The whole soundtrack keeps to 4,419.19 values a second, although the clock jumps many times where pieces were joined. The parts of the files do not stand in their order in Silverlight.
- In the second half, short pieces of `System.Windows.dll` and `System.Runtime.Serialization.dll` continue in these stretches, but BROAD lacks bytes that the held files have. Another build of the two files would give this.

Counting the cut-off values only as a bound places heavily cut stretches much better, but it adds only [[test-log-files#do-the-cut-off-parts-of-broads-sound-hide-more-known-files|7.5 seconds]]. Most of the unknown sound is hardly cut off, so the cutting does not hide its files.

::image analysis/mnat-round10/clipped.png | Effect of the cut-off parts. The left graph shows how often the right place in the files is found again. The right graph shows that the unknown stretches are cut off less than the known ones

::image analysis/table-rows/broad-rows.png | Four of the tables, drawn with one row to a line and time running downward. Upright bands are places in the row that keep their value. At a wrong length (right) they vanish

mnat [suggested a musical layer](https://github.com/MaheshNat/unfavorable-semicircle) between 15:00 and 48:00, because 46 tones are whole multiples of 12.2755 a second, in simple musical ratios, with a chime at 1,105. The rate of the bytes explains them without music, since 4,419.19 ÷ 360 is 12.2755, and 4,419.19 ÷ 4 is 1,104.8. Bytes that repeat in rows of 3, 4, 5, 6, 8, 9, 10 or 12 give exactly such tones, since all these numbers divide 360. [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|No tone was found]] that suits only one of the two explanations, so music is not excluded.

### The layer over the files <span id="the-layer"></span>

Wherever a file plays, a second, steady noise is proven to lie over it. It is found below about 480 Hz only. The two are added, and the sum is cut off where it exceeds the range of a byte. A calculation with these three steps [[test-log-files#what-lies-over-the-files-in-broad|agrees with the soundtrack at a likeness of 0.991]]. With the file moved by 200 bytes it is 0.809.

::image analysis/broad-rest/separation.png | Separation of BROAD's sound at 25:30. From top to bottom, the graphs show the wave, the bytes of the file, what is left when they are taken out, and the loudness of all three by pitch

The layer does not repeat, does not follow the file that plays at the same moment, and was not found in the files of Silverlight or in 1,221 other sounds held here. Its origin is unknown. It explains why the first test found less: comparing only the sound above 520 Hz, where the layer is absent, raised the share from 45.6% to 64.8%.

### The passages that resemble a voice

A search of every soundtrack for missed speech picked out passages that rise and fall like muffled talk. These resemble it most:

::sound analysis/voice-hunt/clips/03-BROAD-7m29-cleaned.mp3 | BROAD from 7:29, with the noise reduced
::sound analysis/voice-hunt/clips/03-BROAD-7m29-original.mp3 | The same passage from 7:29, as it is in the video
::sound analysis/voice-hunt/clips/05-BROAD-10m17-cleaned.mp3 | BROAD from 10:17, with the noise reduced
::sound analysis/voice-hunt/clips/04-BROAD-49m22-cleaned.mp3 | BROAD from 49:22, with the noise reduced

| Evidence | Bearing on a voice |
| --- | --- |
| The rise and fall of the sound | For, but weak: the search picked the most speech-like places out of 145.5 hours of sound |
| No speech program could read a word | Against, but weak: very distorted speech would give the same |
| The owner of this project listened | Speech is unlikely but not impossible, and anything there would be extremely garbled |
| The known file | Against. At 7:29 and 10:17 the sound [[test-log-files#which-files-are-played-in-broad|plays `agcore.dll`]], a program library, which holds no speech. It has 36% and 49% of the energy there. At 49:22 `System.Runtime.Serialization.dll` is found in 55 of 79 windows, with 3% of the energy. The rest is mostly the [layer](#the-layer), in which speech is not excluded |
| Tones, at 49:22 | Against: tones at a quarter and half of the rate stand at 6.8 and 8.1 times their surroundings, as in a file of four-byte numbers. A plain recording does not have them |

A voice is therefore unlikely in all three. No sign was found that the sound reads [[poem|the poem]]: [[test-log-sound#do-other-videos-read-the-poem|no two neighboring lines]] fit any of the three passages. A single line could have been missed.

## Date, name and mirrors

BROAD ran from March 30, 2017, the day after [[hull|HULL]], to April 4. Nothing followed for 38 days, until [[lanyard|LANYARD]]. The name shares a root with [[breadth|BREADTH]].

Mirrors, which are copies posted by other people: [0](https://youtu.be/pyxlwyGrvPI), [1](https://youtu.be/oYn8rNQxlCo), [2](https://youtu.be/iK4Zf3eGEwY), [3](https://youtu.be/vG40u3OFTd0), [4](https://youtu.be/EHeIMy7TvOI), [5](https://youtu.be/jWc3-9pE4Jw), [6](https://youtu.be/h-bQJxa26t4), [7](https://youtu.be/8KFRu4IzcC0), [8](https://youtu.be/6FLRRkIP7Yc), [9](https://youtu.be/I1n5TaloJZ0)
