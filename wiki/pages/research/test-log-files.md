---
title: "Test log: computer files, dates and archives"
tags: [computer file as sound, game file, method]
order: 12
section: test-log
summary: How to repeat every test on season 15's computer files, the posting times, the accounts, the video files, and what archives still hold.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

`NOISE` is `analysis/season15/inputs/noise.pkl`: the 91 different clips of the [[original-series|original series]] that are not a spoken character. `python3 -I clips.py` in WORK/hunt/audio makes it again. It needs the videos.

**Season 26** is the community's name for 15 videos that [[original-series#there-was-no-season-26|belong to earlier seasons]]. Entries that name it were written before this was known.

## Season 15's computer files

### Which files are the season 15 noises?

Season 15 has noises in place of the voice. This test asked what kinds of file they were made from. Some are JPEG pictures, some are Unreal Engine files and some were played as telephone sound (GSM). No public copy of the pictures was found.

**Question:** what kinds of file were [[season-15-files|played as sound]], and do any match a public file?

- **Date:** December 23, 2026. **Status:** Repeated for the JPEG headers (identical). The GSM pattern was also checked with separate code.
- **Inputs:** 27 clips, list `season-15-files`. The public Unreal files (646 MB) are not kept in the project.
- **Run:** in `analysis/season15/files/`, `sh run.sh TMP HEADS`. The JPEG part alone is `python3 hdr.py ../inputs/noise.pkl`. The separate GSM check is `python3 -I gsm_check.py`.
- **JPEG:** the standard headers were tried at 12,417 places in each of three clips. The best fits are 0.85, 0.81 and 0.73. Elsewhere it is typically 0.05 or less.
- **One file, two formats:** a shift of 224 bytes fits in all ten pieces tested.
- **GSM blocks:** two clips move on 1 time in 16.1 and 14.0. The separate check gives 15.9 and 15.0, once near-silent stretches are left out. With them in, it gives 10.9 and 9.3.
- **GSM files:** 2.7 million comparisons with 7,996 public files. The best is 0.20, so no match.
- **Unreal files:** 28 million comparisons with 9,361 public files. The best is 0.69, against a file of the wrong size, so no match. The fire effect scored 0.99.
- **Reading what the Unreal files use:** 23 of 24, 45 of 47 and 73 of 108 entries. With the data shuffled, at most 17, 35 and 46.
- **Could not see:** only the first 4,000 bytes of each clip were compared directly. Unreal's own 4.7 templates were not checked separately. Nobody has searched the web for the JPEGs.
- **Raw results:** `analysis/season15/files/`

::evidence analysis/season15/files/run.sh | every command

### One season 15 noise is an Unreal file

One noise looked like a file from the Unreal game engine. This test compared it with the genuine file, a fire effect. They agree at 0.990 over 8,284 bytes, and 9,325 other Unreal files reach 0.44 at most, so the source of that sound is known exactly.

**Question:** is clip 0ab8597b the file `Blueprint_Effect_Fire.uasset` [[season-15-files|played as sound]]?

- **Date:** December 23, 2026. **Status:** Repeated. The same scores.
- **Inputs:** list `unreal-fire`: `NOISE`, a genuine file of 8,332 bytes, and 12 saved copies of the same effect from public projects. The 12 copies are named by their Git hashes. They are not kept in the project's repository, since they belong to Epic Games and to the projects' authors. The names are listed in `analysis/season15/ue4/controls.txt`.
- **Method:** undo the change from 5,000 to 44,100 samples a second, then compare bytes at every place.
- **Run:** `python3 -I analysis/season15/ue4/fire_match.py NOISE analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset`, then `python3 -I analysis/season15/ue4/fire_control.py NOISE analysis/season15/ue4/genuine/*.uasset analysis/season15/ue4/controls/*`
- **Result:** 0.990 over 8,284 bytes. The simpler second test gives 0.966 for the genuine file and at most 0.230 for the others.
- **About the comparison:** one of the 12 copies is the genuine file again, and one is too small to compare. That leaves 10, and **all 10 are other versions of the same fire effect**, not unrelated files. They are 12,333 to 45,096 bytes long, so not of similar size.
- **Unrelated Unreal files:** 9,325 were compared later the same day (`analysis/season-15-page/fire_check.py`). The highest score is 0.44. The file's 16-byte serial number also matches the noise (typical error 15.2; best of 200,000 random numbers 42.0).
- **Raw results:** `analysis/season15/ue4/fire_control.txt`, and `fire.txt` saved again

::evidence analysis/season15/ue4/fire_match.py | the match
::evidence analysis/season15/ue4/fire_control.py | the comparison

### What costs the fire effect its exact bytes, the slowing or the compression?
Nearly all of the loss comes from the slowing. At the data rate of the video, compression adds almost nothing.

**Question:** in the [[season-15-files#the-fire-effect|fire effect]] played by ♐917263, only about a third of the bytes return exactly. Does this come from the slowing of the sound or from its compression?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the genuine file of 8,332 bytes, and the sound of ♐917263. Bytes 0 to 47 were left out, because they are missing from the video.
- **Method:** the file was slowed with libsoxr to 5,000 values a second in each channel, compressed as AAC at three data rates, and read back in the same way as the video.
- **Run:** `python -B analysis/audio-composites-page/fire.py`

| Sound | Likeness to the file | Bytes returned exactly |
| --- | --- | --- |
| Slowed only | 0.994 | 34% |
| Slowed, AAC at 256 kilobits a second | 0.996 | 40% |
| Slowed, AAC at 128 | 0.995 | 36% |
| Slowed, AAC at 64 | 0.979 | 28% |
| Not slowed, AAC at 128 | 0.950 | not stated |
| The video, at 126 | 0.994 | 35% |

- **Result:** the video returns as many bytes as the file that was slowed and never compressed. Of the bytes that are zero in the file 57% return exactly, of the others 7%.
- **Could not see:** the effect of YouTube's own encoder, which was not at hand; other files.
- **Raw results:** the output of `fire.py` in `analysis/audio-composites-page/`

### Which share of each file is played?
From about 7% to the whole.

**Question:** how much of each file known by name is played in the videos, with no byte counted twice?

- **Date:** December 25, 2026. **Status:** calculated from saved places.
- **Inputs:** the places of the pieces in nine files, from the earlier tests. Those in the files of *Command & Conquer 3* were published by mnat and are not checked here.
- **Run:** `python3 -B analysis/audio-composites-page/share.py`

| File | Video | Share played |
| --- | --- | --- |
| Fire effect | Season 15 | 99.4% |
| `Hearthstone.exe` | LOCK | 21.2% |
| `DOOM3.exe` | LOCK | 41.3% |
| `libcef.dll` | BRINE | 18.6% |
| `Qt5WebKit.dll` | BRINE | 10.9% |
| `jfxwebkit.dll` | BRILL 49999 | At least 7.4% |
| `libcef.dll` | LOCUS | 58.1% |
| `CNC3.exe` | LOCUS | 100% |
| `cnc3game.dat` | LOCUS | 77.2% |

- **Could not see:** passages that have not been recognized. The share of `jfxwebkit.dll` is therefore a minimum.
- **Raw results:** `analysis/audio-composites-page/share.txt`

### Five more Unreal files

After one noise proved to be an Unreal file, this test examined five more. They have the inner structure of Unreal files. The names read from them are best guesses, chosen from names that public files use.

**Question:** are five other season 15 clips Unreal files too, and what names do they hold?

- **Date:** December 23, 2026. **Status:** Incomplete. The names were compared with the opening parts of 22,567 public files (646 MB). **Those are not kept.** Their addresses are in `analysis/season15/ue4/kept/urls.txt`, and the names taken from them in `analysis/season15/ue4/vocab.pkl`.
- **Inputs:** `NOISE`, clips 8f9439bb, d23dbbbe, d66ea459, fa8ce465 and ff765913.
- **Method:** undo the change of speed and YouTube's compression, find the name table by its lengths, then pick the known name that fits best.
- **Run:** in a folder with `vocab.pkl` and `firbase.npy`: `python3 -I names.py CLIP MAXBYTES SETTINGS PENALTY NOISE`. **The settings for each clip were not written down in one place.** `SCR=1` scrambles the letters, as a check.
- **Result:** the tables are where an Unreal Blueprint has them. The names are best guesses.
- **Could not see:** names that no public file uses. These are marked "?".
- **Raw results:** `names_*.txt` in `analysis/season15/ue4/`, and the working files in `kept/`

::evidence analysis/season15/ue4/names.py | reads the names

### Do season 15's files match public Unreal projects?

If the files in season 15 came from a public project, the project might identify more of them. This test compared their sizes and content with 45 projects. Matches were as rare as chance gives.

- **Date:** December 23, 2026. **Status:** Repeatable. The JPEG pictures were compared later, as below.
- **Inputs:** sizes of 18,956 files in 45 of 191 public projects, and 2,968 whole files. The lists are kept out of the public copy, because they hold account names.
- **Method:** file size within 40 bytes, or 66 for the GSM clips. For two GSM clips, also whether each block begins as it should.
- **Run:** steps 1 to 4 and 10 in `analysis/unreal/README.txt`
- **Result:** no match for [[season-15-files|season 15]]. Size hits are about as common as chance. The best GSM scores are 0.197 and 0.154, where a true match scores at least 0.68.
- **Could not see:** the other 146 projects, and Unreal's own installer, which needs an account.
- **Pictures and phone recordings:** the JPEGs were compared with 670 pictures, best 0.487, 0.488 and 0.184, where true matches score 0.33 or more. The best ones were looked at and are different. Two GSM clips were compared with 2,968 whole files, best 0.197 and 0.154, where a true match scores at least 0.68.
- **Raw results:** `sizes.txt` and `gsm.txt` in `analysis/unreal/results/`

### Two season 15 noises hold the same file

This test asked whether one computer file was used for two different noises, and found that it was: 621998 and 318834 hold the same file of about 148,000 bytes, played in two ways. That also confirms that 621998 is telephone sound (GSM).

**Question:** do any other season 15 noises hold the same file as the ones played as [[season-15-files|phone sound]] (GSM)?

- **Date:** December 23, 2026. **Status:** Confirmed by a second, simpler check.
- **Inputs:** clips 318834 and 621998, and season 15's other noises. Clip 318834's noise (25 videos) was missing from `analysis/season15/inputs/noise.pkl`, so earlier season 15 tests did not cover it.
- **Method:** a GSM player produces a new block of sound only where a 33-byte piece of the file starts with a byte from 208 to 223. Those positions, read from the phone sound, were compared with the level of every other noise at the same positions, at shifts of up to 3,000 bytes.
- **Run:** `nice python3 -I analysis/season-15-page/gsm_same_file.py`, then `python3 -I analysis/season-15-page/lead_check.py`
- **Result:** 318834 against 621998, one value for each byte, scores 16.0 at shift 0, the predicted shift. The highest score among the other noises is 4.6, in 473,018 comparisons. In the second check, the marked positions are louder than the others 80.7% of the time at shift 0, and 44.1% to 57.5% at the other shifts from −1,000 to 1,000.
- **Meaning:** both clips hold one file of about 148,000 bytes, and 621998 is GSM sound.
- **Could not see:** the content of the file. Rows of 48 bytes over about 6,000 bytes (`rows48.txt`) suit a JPEG, but one Unreal file has rows of 48 too.
- **Raw results:** `analysis/season-15-page/gsm_same_file.txt`, `lead_check.txt`

### Are three season 15 clips GSM sound?

Three clips repeat every 160 samples, as telephone sound (GSM) does. This test tried to confirm that by rebuilding the blocks. It could not, so at this stage the repeat length was the only evidence. A [[test-log-files#two-season-15-noises-hold-the-same-file|later test]] confirms telephone sound for another clip, 621998.

**Question:** three clips repeat every 160 samples. Are they files decoded as GSM phone sound?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** `NOISE`, clips f47ccf3f, 5e1085c4 and 6c5ca3fd.
- **Method:** decode files of all zeros, all ones and short repeats as GSM, and compare one settled block with the clips.
- **Run:** `python3 -I analysis/season15/gsmtest.py NOISE FOLDER`
- **Result:** no match. The best is 0.54, and a random block reaches 0.76.
- **Could not see:** real files. The repeat length is the only link to GSM.
- **Raw results:** `gsmtest.txt`, saved again

::evidence analysis/season15/gsmtest.py | the test

### In which number formats were the season 15 files played?

Season 15's noises are computer files opened as sound. This test measured the number format of each one again, and found six formats in the noises that hold a file.

**Question:** by which rule did the bytes of each file become heights of the wave?

- **Date:** December 23, 2026. **Status:** Run once. The formats were known in part from earlier tests.
- **Inputs:** the noises of [[season-15-files|season 15]], one video for each noise.
- **Method:** the fixed labels of a JPEG file, and the rows of 28 and 68 bytes in an Unreal file, were sought in four one-byte formats: unsigned, signed, A-law and µ-law. 1 is identical and 0 unrelated.
- **Run:** `analysis/season-15-page/rules.py`
- **Result, JPEGs:** ♐192733 fits unsigned 8-bit (0.84, next 0.67). ♐958540 fits A-law (0.80, next 0.55), and ♐86016 too (0.73, next 0.59). In ♐657683 and ♐183263 the average miss at the label is smallest in µ-law (0.093 and 0.124; next 0.184 and 0.274).
- **Result, ♐318834:** bytes from 208 to 223 lie at 0.25 on average. Plain 8-bit sound would give about 0.50 after the blur, signed −0.23 and A-law 0.00. No format of the four fits.
- **Limits:** in the two long JPEG noises a single label fits as well at other places. The evidence there is the label, then about 6,144 bytes in rows of 48, then the next label.
- **Raw results:** `rules.txt` in the same folder

### Can the bytes of a file be read from the GSM clips?

Two clips of season 15 are probably files played as the sound of an old mobile phone. This test tried to turn the sound back into the file. The method failed on known files, so the clips were not read.

**Question:** ♐621998 and ♐781246 are probably files played as [[season-15-files|phone sound]] (GSM). Can the files' bytes be read back from the sound?

- **Date:** December 23, 2026. **Status:** Failed on known files, so the clips were not read. The criteria were written first. One improved method was tried after the first.
- **Inputs:** the two clips; a Windows program, an Unreal Engine file and a JPEG, decoded as GSM and compressed with AAC at 94 kbit/s, as the clips are. Hashes are in `sources.txt`. The files are not kept.
- **Method:** each repeated block was averaged. The 76 numbers of its GSM frame were then sought by decoding candidates exactly as libsndfile does and comparing the sound. The decoder's state was carried from frame to frame.
- **Run:** the scripts in `analysis/gsm-bytes/`. The commands are at the end of `CHECKS.txt`.
- **Result, reading:** 55.0% of the bits were right in the middle frame of the program and 58.7% in that of the Unreal file, where chance is 50%. At least 80% were right in 0 and 2 of 50 frames. The criterion was 25 of 50.
- **Result, format:** the best GSM frame leaves 0.81% of the sound of ♐621998 and 0.41% of ♐781246 unexplained (medians), against 0.27% and 0.43% for known GSM and 4.73% for a control that is not GSM. ♐781246 passes the mark (78% of blocks, mark 70%). ♐621998 does not (52%).
- **Check of the decoder:** 3,000 random frames, none different from libsndfile.
- **Why it failed:** the search often misses the true numbers, one misread frame spoils the next, and arbitrary bytes overload the decoder. With the true state given before each frame, 4 and 12 of 50 frames reach 80%. A good fit does not show that a frame is right.
- **Could not see:** whether a better search would succeed. Started at the true numbers, the search kept at most 85% of the bits as the median of 17 frames. YouTube's own encoder was not reproduced.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

::image analysis/gsm-bytes/frames.png | Left: the share of the sound that the best GSM frame leaves unexplained, one dot for each block. Right: the share of bits read correctly in 50 frames of two known files. "With help" means that the true state of the decoder was given before each frame. Black bars are medians

### Can the season 15 JPEGs be recovered?

Some noises are JPEG pictures, so the pictures might be recovered. This test decoded what survives in the sound. Rough layers of brightness come out, but no picture can be recognized.

- **Date:** December 23, 2026. **Status:** Repeated. 99.7% or more of the blocks came out the same.
- **Inputs:** list `season-15-jpeg-recovery`.
- **Run:** in `analysis/season15/jpeg-recovery/`, `sh run.sh EMPTYFOLDER`. About ten minutes.
- **Brightness steps:** found for caf5ccfe, and for d7eb3980 above row 111. The two agree in 99.4% of blocks.
- **New JPEGs:** a77b5c54 and 425f50ca each hold a 6,144-byte scan of raw bits, the size for 1024 × 1024.
- **Failed checks:** decoding without the one-bit layer (0 to 5%, needed 80%). The first decoder's smoothness (75 to 83%, needed 98%), so it was dropped. 425f50ca and 58d1586a agreed no better than several chance shifts.
- **Partly passed:** the right one-bit map beat wrong ones in only one of four runs.
- **No result:** 06c77a84's brightness steps, after 4,096 combinations, and the corner mark in d7eb3980. Averaging copies did not help: they are identical, or carry 94% the same errors.
- **Could not see:** overall brightness, fine detail, or the first three rows of the coarse scan.
- **Raw results:** `analysis/season15/jpeg-recovery/results/`

::evidence analysis/season15/jpeg-recovery/CHECKS.txt | the checks, in the order they were written
::evidence analysis/season15/jpeg-recovery/results/checks.txt | their results

### Is ♐61460 an uncompressed picture, and what is ♐8338?
♐61460 has rows of 384 stereo values but does not meet the criterion for an uncompressed picture. ♐8338 is JPEG 3.

**Question:** mnat reported rows in two sounds of [[season-15-files|season 15]] and left the kind of file open. Are they pictures?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** the 30 clips with the noise of ♐832347, which include ♐61460, and the 16 with that of ♐86016, which include ♐8338.
- **Method:** the sound was restored and read as left, right, left, right. In an uncompressed picture a value resembles its neighbor sideways about as much as downward. The criterion asked for half as much, for dots of 1 to 4 bytes, in both halves.
- **Run:** `copies8.py`, `rows8.py WORK` and `draw8.py WORK` in `analysis/mnat-round8/`
- **Result, copies:** all 30 clips are the same sound bit for bit, and so are all 16. Agreement between copies is therefore no evidence for a reading.
- **Result, rows:** 384 is the best length on each side and in each half, 0.41 to 0.48, at 2.4 to 4.1 times the next length that is not its double.
- **Result, picture:** 0.13 sideways against 0.35 downward in the first half, 0.22 against 0.34 in the second, 0.18 against 0.37 in the whole. The first half does not meet the criterion.
- **Control:** nine held pictures in four layouts, sent through the same compression, pass 36 of 36 times. Random rows that partly repeat pass 0 of 12.
- **Rival explanation:** a buzz whose shape drifts passes 12 of 12, so a pass would not have proved a picture.
- **Failed checks:** a pulse fitted on the 184 known bytes of JPEG 1 did worse on JPEG 2 and 3 than the plain imitation and was not used. Nine control pictures were used, not the twelve planned.
- **Could not see:** compressed pictures.
- **Raw results:** `CHECKS.txt`, `copies8.txt`, `rows8.txt` and `rows-61460.png` in the same folder

### Season 26 repeats season 15

Before season 26 was known to be a mistake, this test compared its noises with season 15's. Eight of nine are the same, which is explained by the videos having belonged to season 15 all along.

**Question:** are season 26's noises the same as season 15's?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** `NOISE`.
- **Method:** compare each season 15 clip with every other clip at the best shift.
- **Run:** `python3 -I analysis/season15/same.py NOISE`
- **Result:** 8 of season 26's 9 noises match one at 1.0.
- **Could not see:** clips at another speed.
- **Raw results:** `same15.txt`, saved again

::evidence analysis/season15/same.py | the test

### Do the tests on the season 15 noises hold against controls?

Two tests on the noises of [[season-15-files|season 15]] had been published without a control. Both hold, and the picture made by N25_CT13 in 2024 was reproduced from the sound.

- **Question:** do rows of 28 or 68 bytes occur in noises that are not Unreal files, and is N25_CT13's picture of ♐970558 made of the sound's own values?
- **Date:** December 23, 2026. **Status:** Run once. The first control wrongly included the fire effect at the wrong speed. It was corrected and run again.
- **Inputs:** the 19 noises of season 15, the genuine fire effect, and N25_CT13's picture.
- **Method:** in stretches of 1,500 bytes the distance from 8 to 120 bytes with the best [[words#term-match-correlation-or-likeness|likeness]] was found. A stretch counts if this distance is 28 or 68 with a likeness of 0.4 or more. The picture was compared with the sound's values, taken in threes as red, green and blue, 16 pixels wide.
- **Run:** `controls.py` and `worked.py` in `analysis/season-15-page/`
- **Result, rows:** of 13 noises not known to be Unreal files, none has more than one such stretch. The fire effect shows both distances, at the same byte places in the noise and in the genuine file.
- **Result, picture:** the likeness is 0.994. The picture begins five rows before the JPEG layer. Its brown is an effect of a bit pattern in the file, bytes 146, 73 and 36, and not a color of the original.
- **Raw results:** `controls.txt` and `worked.txt` in `analysis/season-15-page/`

## Searches of all soundtracks

### Is a public project the source of ⊕BELT's Blueprint?
None was found among 452 repositories.

**Question:** does a public project of the time hold a box number that [[belt|⊕BELT]] plays and the template does not have?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** 452 repositories made before June 2017, from nine searches of GitHub; 831 packages of 56 of them, with 469 different indexes.
- **Method:** all box numbers were compared with 439 stretches of 32 values in ⊕BELT and [[rate|⊕RATE]].
- **Run:** `fetch.py`, `packages.py` and `compare.py` in `analysis/mnat-round6/`
- **Result:** 35,225 numbers were new. The best reaches a likeness of 0.80; invented numbers reach 0.79, and stretches read backward 0.83. The template's numbers had reached 0.96 to 0.98. No index with three or more of the template's boxes holds `GetObjectClass`, `Make Vector` and `SwitchEnum` together.
- **Could not see:** 39 repositories whose file list could not be fetched, packages above 4 MB, projects outside GitHub, and results beyond the first hundred of each search.
- **Raw results:** `projects.txt` in the same folder

### Which names in ⊕BELT's index are not the template's?
Two are located and neither is fully read: a variable with a name of 13 letters, and a class whose name of 24 letters ends in `Character_C`.

**Question:** do the [[test-log-files#can-the-letters-of-belts-index-be-read-more-exactly|sharper letters]] show names that the First Person template does not have?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the three stretches with an error under 1.5 units, and two of ⊕BELT 14 for the class.
- **Method:** the engine stores some titles as a pattern, the name of a gap and a filling. Known patterns were compared with the sound, then the fillings with all public names of their length.
- **Run:** `forward.py`, `class24.py`, `titles.py`, `variable.py` and `version.py` in `analysis/mnat-round6/`
- **Result, variable:** ⊕BELT 20 holds the title `Set {PinName}`, which belongs to a box that sets a variable. The filling has 12 small letters and one capital. None of 1,441 public names of that length fits (best error 8.4).
- **Result, class:** the last 11 letters are `Character_C` in both stretches (errors 2.1 and 1.6). None of 20,000 other orders of the letters fits as well. `FirstPersonCharacter_C` with two letters in front is excluded (error 10.7).
- **Result, template:** the title `InputAction {InputActionName}` is filled with `Jump` (error 1.1; `Fire` 8.1).
- **Result, box numbers:** `0D550275` and `85B233A8` were found again by solutions that did not know them (errors 1.4 and 0.8; best invented number 5.3 and 5.4).
- **Controls:** 13 unknown strings, backward and shuffled: none read.
- **Failed:** the variable's name was not read. `Set {PinName}` did not meet its criterion by 0.03 of the error, although the best other order of its letters is three times worse.
- **Changed after looking:** the patterns were compared because the lengths of the strings had been seen to agree.
- **Rival:** the variable may belong to a tutorial that is not among the public files.
- **Raw results:** the `.txt` files of the same names

### Can the letters of ⊕BELT's index be read more exactly?
Yes, in three stretches. There the middle error of a letter is 0.9 to 1.3 units of 256, against 2.5 to 8 before.

**Question:** does solving all values of a sound at once give sharper letters than a filter?

- **Date:** December 25, 2026. **Status:** run once, not repeated by a second program.
- **Inputs:** the single playings behind the averaged stretches of [[belt|⊕BELT]] and [[rate|⊕RATE]] that hold at least five known names; the names of 1,387 public indexes.
- **Method:** after [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s program for [[poem|the poem]]. A sound is taken as a sum of equal pulses, one for each byte. Speed, pulse and noise are fitted on known values: every second byte is 0, and field names are public. All bytes are then solved together. Public strings that fit are taken as known, and the sound is solved again. Every error was measured on names left out of the fit.
- **Run:** `solve.py`, `tune.py`, `run_grow.sh`, `readall.py` and `planted2.py` in `analysis/mnat-round6/`
- **Result:** the middle error is 0.88 in ⊕BELT 16, and 1.01 and 1.33 in two sounds of ⊕BELT 20. The criterion was 1.5. All other stretches stay above it.
- **Control:** of 2,400 public names planted with the real errors, 61 were read, all correctly. A first run with 400 names read 9, too few for the mark, and was enlarged before any unknown string was read.
- **Failed:** the first form of the program, in every sound. It gave weight to pitches at which nothing is recorded.
- **Changed after looking:** the form was chosen by its error on eight stretches, which include the three that passed.
- **Could not see:** 97% of planted names are not read even at this error. An unread name is therefore no evidence.
- **Raw results:** `CHECKS.txt`, `grow-even.txt`, `grow-odd.txt`, `planted.txt` and `planted2.txt` in the same folder

### What was added to the First Person template in ⊕BELT's Blueprint?
About 144 entries before the first box and several hundred more after it, among them kinds of boxes that the template does not have. No name chosen by the author could be read.

**Question:** the index in [[belt|⊕BELT]] [[test-log-files#from-which-blueprint-does-the-index-in-belt-descend|descends from the First Person template]]. Which of its boxes, variables and comments are not the template's?

- **Date:** December 25, 2026. **Status:** run once, not repeated by a second program. Size of the addition: very likely. Names: not readable.
- **Inputs:** 71 averaged stretches of ⊕BELT and ⊕RATE; 1,387 public indexes, five of them of the template family.
- **Method:** a filter from sound to byte was fitted on the field names of the index. The running number of each entry was read and compared with the public lists. Values were compared with all public names of their length, and read freely by letters and by words.
- **Run:** `letters.py`, `read.py`, `entry_numbers.py`, `words5.py`, `names6.py`, `class24.py` and `shift.py` in `analysis/mnat-round5/`
- **Result, size:** the first two boxes of the template stand 144 entries later than in the nearest public list (143.9, 144.4 and 145.1 from three starts). A variable takes about nine entries, which would make about 16 more variables. The three comment boxes stand about 890 entries later, with an uncertainty of 256.
- **Result, kinds:** `GetObjectClass`, `Make Vector`, `K2Node_SwitchEnum`, `K2Node_VariableSet`, `K2Node_DynamicCast` and `K2Node_ComponentBoundEvent` are in none of the five template lists. `K2Node_SwitchEnum` and the last two are in ⊕RATE. That ⊕RATE and all ⊕BELT soundtracks play one file is not shown.
- **Result, class:** a class of 24 letters ends in `Character_C` (likely). The template's has 22 letters.
- **Controls:** 165 of 602 values were named; backward 1, with shuffled names 8.
- **Failed:** the free reading. Of 399 public names planted with the real errors, none met the criterion. The limit for the controls of the named values was 8, and they gave 9. The class name did not meet its criterion in one of two stretches; [[test-log-files#which-names-in-belts-index-are-not-the-templates|with sharper letters]] it passes in both. Eight fields stood in order where 10 were required for the shift of 144.
- **Changed after looking:** three forms of the filter were tried. Names under 10 letters were dropped.
- **Rival:** another edition of the template, or a tutorial project based on it, that is not among the public files held.
- **Could not see:** the author's names; whether all stretches come from one file.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Can BROAD's unknown parts be read, and has CRIMP's left side a clock?
No to both.

**Question:** mnat reads cut-off sounds by treating the limit as a bound. Which other sounds can be read so?

- **Date:** December 25, 2026. **Status:** run once. The first run on [[broad|BROAD]] used a wrong limit and was corrected.
- **Inputs:** the sounds listed in `rails.txt`, from the WebM copy, the MP4 copy or both; for BROAD both copies of BROAD 0 and the known places of the files of Silverlight; for the clock CRIMP, HULL and BROAD 0.
- **Run:** `rails.py`, `broad_free.py` and `crimp_clock.py` in `analysis/mnat-round4/`
- **Result, reach:** HULL, BROAD, GOLDEN, [[crimp|CRIMP]] and the left side of BRILL 49999 are cut off. LOCK, RELOCK, BRINE, LOCUS 2 and 9, ⊕BELT 20, ⊕RATE and CULLET are not, so the rule adds nothing there.
- **Result, BROAD:** where the file is known, 21% of the bytes are read within 10 units (likeness 0.63, 0.95 required). The unknown 35% can therefore not be read without the file.
- **Result, CRIMP:** the left side has no steady rate of values from 300 to 21,000 a second. Its lines are multiples of a tone of 22.6 Hz. The same test finds the known rates of HULL and BROAD.
- **Could not see:** season 15 and BRILL 49999, where several files are mixed, were not tested.
- **Raw results:** `rails.txt`, `broad_free.txt`, `crimp_clock.txt`

### From which Blueprint does the index in ⊕BELT descend?
From the character of the First Person template of the Unreal Engine (proven). Numbers that the engine gives to single boxes return in it.

**Question:** does any public Blueprint share a box with the one whose search index is played in [[belt|⊕BELT]]?

- **Date:** December 25, 2026. **Status:** run once; the box numbers were found again with a second, separately written program.
- **Inputs:** 71 averaged stretches ("strands") of the sounds of ⊕BELT and ⊕RATE; the indexes of 1,387 public Blueprints with 60,037 different box numbers. A box number has 32 signs, is drawn once when a box is made, and is kept only in copies of the box.
- **Method:** the heights of whole strings were compared with all public names of the same length.
- **Run:** `belt_names.py`, `belt_long.py`, `belt_file.py`, `belt_order.py`, `belt_guid.py`, `belt_version.py`, `belt_family.py` and `coordinator_check.py` in `analysis/mnat-round4/`
- **Result:** six strings of 32 signs in ⊕BELT 0 and 20 are public numbers, five different ones, with a mean error of 1.5 to 3.0 units a sign. All five occur only in files made from the First Person template: 5 of 20 public indexes with a box for jumping, none of the other 1,367. They stand in the template's order.
- **Second check:** all 143,819 stretches of 32 values were compared by plain correlation with all public numbers. Five places, with four of the numbers, reach 0.956 to 0.980. The best invented number reaches 0.904, and the best number on sound read backward 0.909. The next place, at 0.936, is a sixth number (`11CCF795…`), and it too stands only in the template's family. The fifth number, `0D550275…`, reaches 0.886 and is not confirmed by this check. Its fifth number was confirmed [[test-log-files#which-names-in-belts-index-are-not-the-templates|later]].
- **Result, version:** one sound of ⊕BELT 10, at 0:02.9, holds `ESpawnActorCollisionHandlingMethod`. All 17 public files of version 4.9 with a box that spawns an actor have this name; all 18 of version 4.8 have an older one. The sound was therefore saved by version 4.9 or later.
- **Controls:** 60,037 invented numbers and strings read backward stay at an error of 4.4 or more. Of 2,151 strings of 12 letters or more, 396 were named; with shuffled letters, or backward, none.
- **Rival:** a frame common to all Blueprints explains the likeness of whole stretches, but not the numbers.
- **Failed:** the first test, with short names, because these match by chance; naming one file; a test of the order of whole stretches, in which unrelated indexes score as high.
- **Changed after looking:** the limit of 12 letters. The box numbers were seen first and tested afterward.
- **Could not see:** which game or project it is. Of the 62 strings of 32 signs, 56 match no public number; some may only be badly read.
- **Raw results:** the `.txt` files of the same names; times in `belt_places.txt`

### What are the samples of ⊕BROTHER when its filter is undone?
One sample in ⊕BROTHER 4 and 5 is very likely a piece of a computer file: a list of rising numbers. In the eight undecided soundtracks no sample of ⊕BELT or ⊕RATE and no speech was found, which does not exclude either.

**Question:** all soundtracks of [[sn-brother|⊕BROTHER]] went through one filter, and [[rate|⊕RATE]] holds one of them without it. What are the samples when the filter is undone: speech, music, computer files, or samples of [[belt|⊕BELT]] and ⊕RATE?

- **Date:** December 24 and 25, 2026. **Status:** run once, step by step. The list was checked with a second program on the sound as posted; the search was not.
- **Inputs:** both sides of the 11 soundtracks; ⊕RATE; 2,521 samples of ⊕BELT and ⊕RATE; 821 of their sounds with a known rate of values.
- **Method:** the criteria were written first. The filter was undone with at most 25 dB of gain, from 40 to 2,300 Hz. Pieces of 0.1 to 0.3 seconds were compared as waves at every quarter semitone from −36 to +24. The repeats of the sample with lines at 375.8 Hz were averaged and read as rows of 8 values.
- **Run:** `sh analysis/sn-restored/run.sh PY REFS SILERO`, about 3 hours. Written afterward; not run from start to finish.
- **Known case:** on parts of ⊕BROTHER 16 not used to estimate the filter, the likeness to ⊕RATE rises from 0.74 to 0.86 (left) and from 0.73 to 0.87 (right). The level error falls from up to 11 dB to at most 2.5 dB outside the two dips.
- **Result, the list:** one sample of 0.9 seconds is played 43 times in ⊕BROTHER 5 and 15 times in ⊕BROTHER 4. It has 3,006.7 values a second in rows of 8. One value of the row climbs over 100 rows, jumps from the highest to the lowest height, as a signed byte does after 127, and later two values four apart do the same. ⊕BELT 0 and 14 hold lists of the same form with other numbers.
- **Second check:** `check_posted.py` uses the sound as posted and single repeats. The tone of the rows changes its sign at the first jump in 42 of 43 repeats, and after the second in 39 to 43.

::image analysis/sn-restored/rows.png | Left: the sample of ⊕BROTHER 5 and 4 in rows of 8 values, and its two moving numbers. Right: a list of the same form in ⊕BELT 0

| Pieces matched with ⊕BELT and ⊕RATE | Result |
| --- | --- |
| ⊕BROTHER 13 | 22 of 140 |
| ⊕BROTHER 32 | 22 of 68 |
| ⊕BROTHER 16 | 20 of 156 |
| The eight undecided soundtracks | 0 of 592 |

- **Control:** played backward, 12 of 955 pieces met the basic marks, with a likeness of up to 0.61. A match had to exceed that.
- **Result, among one another:** ⊕BROTHER 0, 2, 4, 5, 15, 45 and 48 share samples, also at other speeds, and 13, 16 and 32 share others. This division was seen, not predicted.
- **Speech:** at eight speeds from 1/4 to 8 times, a speech detector scores the restored sound no higher than the same sound backward, apart from differences of 0.03 or less. Speech made by this project was found in 180 of 180 windows at normal speed or faster, and in 75 of 108 at slower speeds.
- **Failed:** the list climbs by 1.04 to 1.05 a row, where 1.00 was predicted; in ⊕BELT 0 it climbs by 0.98 to 1.00. Of 120 samples put in by this project, 62, 55 and 39% were found at twice, the same and half the loudness of the rest. The list was not confirmed in ⊕BROTHER 0, 2, 15, 45 and 48, where weak traces of it stand.
- **Changed on the way:** one search had wrong speeds, was repaired and then stopped for time; a comparison of the values replaced it. A tagger of sounds was left out for lack of memory. All changes are dated in `CHECKS.txt`.
- **Could not see:** quiet samples, plain buzzes, very short sounds, anything above 2,300 Hz, and speech cut into syllables. The pieces judged stand for 30% of the time of the longer sounds in the eight soundtracks.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/sn-restored/`

### Do the other soundtracks of ⊕BROTHER play the samples of ⊕BELT and ⊕RATE?
Two of the ten do: ⊕BROTHER 13 and 32. Many of the shared samples are very likely pieces of computer files. For the other eight nothing was found, which decides nothing.

**Question:** ten soundtracks of [[sn-brother|⊕BROTHER]] hold nothing above about 2.35 kHz, so a file in them cannot be recognized by its steady rate. Do they play the samples of [[belt|⊕BELT]] and [[rate|⊕RATE]]?

- **Date:** December 24, 2026. **Status:** run once, step by step. Matches were checked with a second program, and two of them with a third.
- **Inputs:** both sides of the ten soundtracks; 2,521 samples of ⊕BELT and ⊕RATE of 0.2 seconds or more, 322 of them judged files; 20 soundtracks of other series.
- **Method:** the criteria were written first. Pieces of 0.08 to 0.15 seconds were filtered like ⊕BROTHER and compared as waves at every speed from 1/8 to 4 times. The file samples were laid over all ten soundtracks. For all samples, one example of each group of equal sounds in ⊕BROTHER was laid over the samples. A match needs a likeness of 0.5, more than any control, and must lose 40% of it at 1.5% off speed.
- **Run:** `sh analysis/snb-overlay/run.sh WORK AU TEXT PY PYTORCH`. Written afterward; not run from start to finish.

| | Real | Backward | Other soundtracks |
| --- | --- | --- | --- |
| File samples, places matched | 1,279 | 0 | 0 |
| All samples, pieces of ⊕BROTHER matched | 52 of 625 | 0 of 625 | 1 of 1,287 |

- **Result:** all matches are in ⊕BROTHER 13 and 32. File samples explain about 10% of the time of ⊕BROTHER 13 and 45% of ⊕BROTHER 32. These are lower limits.
- **Second check:** `confirm.py`, written apart, confirms 46 of the 47 best matches and 42 of 48 drawn blindly.
- **Third check:** `coordinator_check.py` repeated the best file match of each soundtrack without any equalizer. Both reach 0.80 at the stated place and speed; the same samples backward reach at most 0.65 and 0.68 anywhere.
- **Speeds:** the samples run at 53 different rates. 43 lie within 0.035 semitone of 44,100 a second lowered by quarter semitones; chance gives 15. If the whole sound had been slowed 10 or 20 times, they would lie 0.113 semitone away, where 4 are found and chance gives 8. A slowing by whole quarter semitones, such as 8 or 16 times, would not show.
- **Known cases:** the sample shared by ⊕BROTHER 32 and ⊕BELT was found (0.77; backward 0.47). Of 200 samples of ⊕RATE, 92 were found in ⊕BROTHER 16 at the known speed, none backward.
- **Failed:** of 160 samples put into ⊕BROTHER's sound by this project, 66% were found at twice the loudness of the rest, 48% at the same loudness and 20% at half. The criterion was 80%.
- **Changed on the way:** the search was split in two to save time. The first cut was lowered after the known cases. Buzzes matched backward as well (up to 0.88), so pieces that repeat themselves or are the same backward were left out; this rule was set before the real result was read. The blind draw was added after the first results. All changes are dated in `CHECKS.txt`.
- **Could not see:** quiet samples, plain buzzes and very short sounds. In the eight soundtracks without a match only 13 to 26% of the time could be judged in the second search. That a sample is a file rests on [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|the earlier test]].
- **Raw results:** `CHECKS.txt`, `matches.tsv` and the `.txt` files in `analysis/snb-overlay/`

::image analysis/snb-overlay/overlay.png | Above: ⊕BROTHER 13 and 32 with the samples of ⊕RATE and ⊕BELT that match them. Below: the rates of the matched samples against quarter semitones under 44,100

### Do the cut-off parts of BROAD's sound hide more known files?
Hardly. Counting a cut-off value only as a bound places heavily cut stretches much better, but it names the file of only 7.5 further seconds, because most of the unknown sound is hardly cut off.

**Question:** The sound of [[broad|BROAD]] plays files of Silverlight so loud that the highest and lowest values are cut off. A public repository on these videos treats such values as "at least this high" instead of as measured values. Does that place more of the 35% whose file is unknown?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the joined sound of BROAD, the 189 files of Silverlight held by this project, and the places already known. [[diagonal|DIAGONAL]] was left out, because no file played in it is known.
- **Method:** the criteria were written first. The cut-off values were rebuilt from the values around them and from what is known of the sound's makeup, and never allowed below the limit. The rebuilt sound was searched for in every byte of all files. The 30 best places of each half second were then compared a second time, where a cut-off value counts as an error only if the file stays below the limit.
- **Run:** `complete.py`, `completed.py`, `clipped.py` and `placed.py` in `analysis/mnat-round10/`. Each explains itself in its first lines; `commands.txt` holds the full lines.
- **Result, known stretches:** in 593 half seconds whose place was hidden from the search, a plain comparison finds 92.7% of the places and the new one 96.5%. Where more than 80% of the values are cut off (36 half seconds), the share rises from 47% to 86%.
- **Result, unknown stretches:** 21 of 3,945 half seconds lie on a line with a neighbor. Together they last 7.5 seconds, 0.23% of the sound. All but one second belong to `agcore.dll`, at 0:00.5 to 0:01.75, 4:01.25 to 4:01.75, 4:04 to 4:05.5, 15:33.25 to 15:34.75 and 15:58.25 to 16:00. The second from 48:44.25 belongs to `System.Runtime.Serialization.dll`.
- **Why so little:** in the middle unknown half second only 20% of the values are cut off. There the search finds 93 to 97% of known places. The unknown sound is therefore not made of stretches of half a second or longer of these 189 files at the known speed.
- **Control:** with the files reversed, none of 937 half seconds lies on a line. In the search over the whole sound, 6 of 3,437 windows of 1.9 seconds and 16 of 27,235 windows of 0.23 seconds did.
- **Failed checks:** three criteria were not met. At a given place the right file already led in 98 to 100% of cases, so nothing was left to raise. The new places were to cover at least 1% of the sound. The reversed files were to give no line in the search over the whole sound.
- **Could not see:** pieces shorter than half a second, files not held, files changed before they were played, and other speeds. The reversed files were laid on 937 of the 3,945 half seconds, among them all with more than 40% cut off.
- **Raw results:** `CHECKS.txt`, `clipped-known.txt`, `completed.txt`, `placed.txt` and the picture `clipped.png` in `analysis/mnat-round10/`

::image analysis/mnat-round10/clipped.png | Left: how often the right place in the files is found again when it is hidden. Right: how much of the sound is cut off in the known and in the unknown stretches

### What lies over the files in BROAD?
A steady, noise-like layer below about 480 Hz, of unknown origin. No file of Silverlight tested fits it. With the layer taken into account, known files are found in 64.8% of the soundtrack instead of 45.6%.

**Question:** in many stretches of [[broad|BROAD]] the known file explains only part of the wave. What is the rest?

- **Date:** December 24, 2026. **Status:** run step by step; the share was measured again by the lead with separate code. That the wave is one file plus a layer: proven. The source of the layer and the remaining 35%: open.
- **Inputs:** BROAD's soundtrack from the WebM, the 189 files of Silverlight 5.1.20513.0, and 1,221 sound files held here.
- **Method:** the known file was fitted and taken away. The remainder lies below about 480 Hz, so the files were then compared with the sound above 520 Hz only. Last, the wave was solved as file plus layer, cut off at the lowest and highest value.
- **Run:** `sh analysis/broad-rest/run.sh BROAD.npy FILES WORK TORCH`. Written afterward; not run from start to finish.

| Test | Result | Control |
| --- | --- | --- |
| File plus layer, cut off: likeness to the wave, 531 windows of ½ second | 0.991 | File moved by 200 bytes: 0.809 |
| The same: share of the energy above 520 Hz explained | 97.5% | 18% |
| Known files above 520 Hz, 3,409 windows of 1.85 seconds | 64.6% | Files reversed: 0 |
| The layer predicted from the file playing at that moment | 0 to 3% | Expected by chance: about 1% |
| The layer compared with itself at every distance | 0.29 at most | Reversed: 0.28 |
| The layer as a file at 800 to 1,300 values a second | 0.168 at most | Reversed: 0.159. A file hidden there on purpose: 0.925 |
| The spectrum of the layer in 1,221 sound files | 0.64 at most | BROAD itself: 0.988 |

- **The layer:** its spectrum is constant, with tops at 217 and 275 Hz and a steep edge at 476 Hz. In places it also holds tones, at about 171 and 343 Hz, and short bursts.
- **A second Silverlight file at the same rate** is excluded: it would need energy above 520 Hz, and only 2.5% is left there.
- **The other 35%:** the same rate, since the upper edge of the sound is the same (2,115 to 2,122 Hz), but none of the 189 files. In the second half, short pieces of `System.Windows.dll` and `System.Runtime.Serialization.dll` continue there with bytes missing. Another build of these files would give this, and so would the compiled copies that Silverlight makes on a user's computer.
- **Checked apart:** `lead_check.py` drew 120 places of 3 seconds by lot. A place counts if its two halves independently choose the same file and neighboring places in it. 68 do (57%; 55 to 75% had been asked) and none with the files reversed. Places where the file changes within the 3 seconds are lost.
- **Failed checks:** the first solver did not meet its criteria (0.937 and 77.5%), and the second failed on sums made for the test. The third passed those (0.747 to 0.750 for a true 0.75) and was then run on BROAD. The marks were not changed.
- **Changed on the way:** the idea that the layer is the same file through a filter was tested and dropped. The limit of 480 Hz was first seen in the data. The range of rates was widened after the criterion was set.
- **Could not see:** whether the layer has a rate of its own; a source outside these files; the layer's true shape where the wave is cut off, which is 42% of the time.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/broad-rest/`

::image analysis/broad-rest/separation.png | BROAD at 25:30: the wave, the bytes of `System.Windows.dll` taken out of it, and the layer that is left. Bottom: loudness by pitch

### What are the sounds of ⊕BELT and ⊕RATE in which every second value is constant?
The search index of an Unreal Engine Blueprint, played one byte a value. A Blueprint is a program drawn as boxes and lines. The engine keeps a list of its texts, so that they can be searched.

**Question:** in 187 sounds of [[belt|⊕BELT]] and [[rate|⊕RATE]] every second value stays at one level. Is this text stored in two bytes a letter, and what kind of file is it?

- **Date:** December 24, 2026. **Status:** run step by step, then checked by the lead with separate code. The kind of data: proven. Version 4.8 of the engine or later: very likely.
- **Inputs:** 815 sounds with a steady rate from `analysis/sn-clock/`; 200 public words fixed beforehand; 94 names used by the engine, chosen after the first result; 10,767 public Unreal packages.
- **Method:** the constant values were taken as zero, and playings of the same recording averaged. Public names were laid on every place, and 2,000 other orders of their letters likewise. Criteria were written before each step.
- **Run:** `sh analysis/belt-text/run.sh WORK SNWORK SCRATCH PYTHON`. Written afterward; not run from start to finish.

| Test | Result | Control |
| --- | --- | --- |
| Engine name `FindInBlueprintManager`, likeness 0.9 or more | 1,216 places, in 138 of the 187 sounds | Best of 2,000 other orders of its letters: 0 places |
| First list, 188 words | `K2Node_CallFunction`, error 3.8 steps of 256 | Its best other order: 6.9. Read backward: 0 words |
| Second list, 94 names | 18 fit better than all orders of their letters | Read backward: 0 |
| Whole strings filled by a listed name | 204 of 3,434 | Names with shuffled letters: 13 at most |
| Most common distances between strings | 5 places in 48%, 14 in 19% | In public packages 56% and 22%. Plain two-byte text would give 3 |

- **Why every second value is constant:** the engine stores each byte of this index as a character of two bytes, the second of which is 0.
- **Version:** from the class of a box to the word `EdGraphSchema_K2` there are 204 places in 14 of 15 cases. Public packages have this distance from version 4.8 on; in 4.7 it is mostly 270. [[test-log-files#is-the-blueprint-in-holdout-the-one-whose-index-is-played-in-belt-and-rate|A flag in each entry]] supports 4.8 or later in a second way.
- **Checked apart:** `lead_check.py` used 8 sounds of ⊕BELT and 12 windows of ⊕RATE that had been drawn by lot before the name was known. The name led all 2,000 other orders of its letters in 8 of 8 and in 9 of 12; 5 and 6 had been asked. All orders score high, 0.95 to 0.98 at best, because the constant values alone give most of the likeness. The name leads by 0.004 to 0.014.
- **Rival:** another file that holds the same index, such as the engine's own store of all Blueprints. Not excluded.
- **Criteria not met:** five. The rule for text accepted only 2 of 12 pieces of text inside programs (9 of 10 asked). Heights of a landscape passed as text in 2 of 22 cases (1 of 20 allowed). The number before a string followed its length with a correlation of 0.55 to 0.64 (0.8 asked). The usual distance between strings occurred in 48% (over half asked). The name was to fit within 6 steps in 300 strings and did in 280. The count of places in the table was set after seeing this.
- **Could not see:** the order of the parts; which Blueprint it is; and whether the index and [[test-log-files#which-unreal-file-is-played-in-belt|the list of contents in ⊕BELT 20]] come from one file. How many of the words present the test finds is unknown.
- **Not read:** strings that match no public name, since they could name a person or a project.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/belt-text/`

### Which files are played in BROAD?
BROAD plays files of Microsoft Silverlight 5.1.20513.0, an add-on for web browsers. They make up at least 45.6% of the soundtrack in this test and [[test-log-files#what-lies-over-the-files-in-broad|64.8% in a later one]]. One of them ends it.

**Question:** which signed file is played at the end of [[broad|BROAD]], from 53:17.955 to 53:18.34, and does the same source explain the 53 minutes before?

- **Date:** December 24, 2026. **Status:** run step by step, then checked by the lead with separate code. The last file, its version, and `agcore.dll` in the rest: proven. The other 54%: open.
- **Inputs:** BROAD 3; 63,947 different files from Microsoft's free installers and from packages held here, with addresses and checksums in `files.txt`. None was run.
- **Method:** a file had to hold two manifests in a row, 78 letters of filler and a signature directly behind them. One file did. Its digest, 20 bytes calculated from the whole file and found in its signature, was laid on the sound. Then all 189 files of the same installer were laid on the whole soundtrack.
- **Run:** `sh analysis/broad-program/run.sh BROAD.npy WORK PY TORCH`. Written afterward; not run from start to finish.
- **Result, the end:** `Silverlight.ConfigurationUI.dll`, 851,128 bytes. Likeness 0.99 to 1.00 over 1,760 values.

| File | Pieces of ¼ second | Where in BROAD |
| --- | --- | --- |
| `agcore.dll` | 4,778 | 0:04.8 to 17:21 and 31:13 to 46:45, with gaps |
| `System.Windows.dll` | 493 | 22:36 to 26:45, and short pieces |
| `Silverlight.ConfigurationUI.dll` | 334 | 29:18 to 30:51, 51:47 to 53:16, and the end |
| `System.Runtime.Serialization.dll` | 52 | 48:11 to 49:31 |

- **Control:** these and 8 weak pieces are 5,665 of 12,432 pieces with sound. The same files reversed: none.
- **Checked apart, the rest:** `lead_check.py` drew 30 seconds of BROAD at random from these stretches and laid the bytes on the sound of an MP4 made by this project from the WebM. The stated place led all 80 other places in 30 of 30 cases. The criterion asked for three times the best other place in 27 of 30, and 25 reached it: **mark missed**. All five misses are in `System.Windows.dll`, whose rows resemble one another.
- **Checked apart, added afterward:** with pieces of up to 12 seconds, `System.Windows.dll` scores 0.34 to 0.66 at all nine stated places, and at most 0.04 to 0.50 at the best of 500 others in each case.
- **Checked apart, the digest:** 0.991 at its place in the sound. The best of 20,000 other orders of the same bytes reaches 0.851. Two earlier runs gave no result through faults of the check: the wrong digest, and a copy that runs 3 milliseconds apart.
- **Rival:** another version of Silverlight. The digest excludes it for the last file. `agcore.dll` of 5.1.20513.0 fits for 155 seconds without a step, and that of 5.0.61118.0 needs many. Versions 5.1.20125.0 and 5.1.20913.0 could not be obtained.
- **Criterion not met as written:** the bytes before the manifest were to give the proof. The sound is cut 97 bytes before it, so the digest and the file's other parts replaced them.
- **Fault, corrected:** the manifest holds "asm.v3". An older program had taken it for "v2", and the first searches missed the file for that reason.
- **Could not see:** the other 54%, and what lies over the file in many places, where it explains only half of the wave or less. [[test-log-files#what-lies-over-the-files-in-broad|Both were examined later]].
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/broad-program/`

### Are the other samples of ⊕BELT, ⊕BROTHER and ⊕RATE computer files?
Many in ⊕BELT and ⊕RATE very likely are. They are rows of separate values played at a steady rate, and the same values return at other rates. ⊕BROTHER could not be tested directly; [[test-log-files#do-the-other-soundtracks-of-brother-play-the-samples-of-belt-and-rate|a later comparison]] found the same samples in two of its soundtracks.

**Question:** [[belt|⊕BELT]], [[sn-brother|⊕BROTHER]] and [[rate|⊕RATE]] are built from short samples. Are these pieces of files, played one byte a value, or ordinary sound?

- **Date:** December 24, 2026. **Status:** run once. A random draw was checked by the lead with separate code.
- **Inputs:** 5,619 single sounds of ⊕BELT, 1,812 windows of a quarter of a second of ⊕RATE; 2,340 test sounds and 800 chirps made by this project.
- **Method:** a file played slowly is a row of values joined by straight lines, so the wave bends only at the values. Every likely rate was tried. The numbers in files often have 2, 4 or 8 bytes, which gives tones at whole eighths of the rate.
- **Run:** `sh analysis/sn-clock/run.sh WORK PYTHON HEADS`. Written afterward; not run from start to finish.

| | ⊕BELT | ⊕RATE |
| --- | --- | --- |
| Examined | 5,619 sounds | 1,812 windows |
| With a steady rate | 339 | 482 |
| Also with numbers of 2, 4 or 8 bytes, at a usual rate | 177, in all 11 recordings | 215 |
| Pairs with the same 200 values at two rates | 682 | 2,777 |
| The same, one of them read backward | 0 | 0 |

- **Usual rates:** half of the 217 different rates in ⊕BELT lie within 0.02 semitone of 44,100 a second lowered by quarter semitones; chance is 16%. In ⊕RATE 63% lie on a second such ladder, 0.13 semitone lower. The ladders were noticed in ⊕BELT and not foreseen.
- **Shared:** 41 of 161 sounds of ⊕RATE hold the same values as a sound of ⊕BELT.
- **Controls:** bytes of real files were recognized in 161 of 180 cases, sounds slowed without steps in 0 of 360, chirps in 16 of 800. Ordinary noise that was recorded digitally and then slowed has a steady rate too, so the rate alone does not show a file. None of those test sounds had numbers of 2, 4 or 8 bytes.
- **Checked apart:** `lead_check.py` drew 12 of the 177 sounds and 12 without a rate, with criteria set first. It found the stated rate in 12 of 12 and none in 12 of 12. In 8 of the 12 each value resembles the one two places later, as in numbers of two bytes. The same check on ⊕RATE (`lead_check_rate.py`) gave 12 of 12 and 12 of 12, and the likeness two places later in all 12. Those 12 windows are not all different sounds, because the recording repeats itself.
- **Rival:** short synthetic waves of 8 or 16 values. They would repeat exactly. The rows seen change from one to the next, but only a few were looked at.
- **Failed:** three criteria were not met: chirps (2% against 1%), the exactness of the rates in some pairs, and known pieces shorter than 0.37 seconds.
- **Changed on the way:** the mark for likeness was raised from 0.7 to 0.9 and the range of rates limited, both after first results.
- **Later result, December 24, 2026:** 187 of these sounds [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|are the search index of an Unreal Blueprint]].
- **Could not see:** rates above 21,000 or below 5,000 values a second, and ⊕BROTHER, which holds nothing above 2.35 kHz: only 2 of 270 test pieces were found after the same treatment. A sound without a rate is not shown to be ordinary sound.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/sn-clock/`

### Do other sounds play files of Shotcut, BLUI or Epic's library?
None of the unidentified sounds matches a file in these packages. The test did show that [[broad#the-signature|BROAD]] ends with the beginning of a digital signature, a mark that shows who made a program. It is very likely that of a program by Microsoft. **Later result, December 24, 2026:** [[test-log-files#which-files-are-played-in-broad|it is that of a library of Microsoft Silverlight]].

**Question:** do the sounds that look like computer files play another file of a program already tied to the videos?

- **Date:** December 24, 2026. **Status:** run step by step. No file found. BROAD's signature: proven, checked twice with separate programs.
- **Inputs:** Shotcut 15.09 to 16.05 (nine versions), the Unreal add-on BLUI 2.0, 2.1, 2.3 and 2.4, Epic's `libcef.dll`, the files fetched for [[brine|BRINE]], and programs held from the search for LOCK's right channel: 3,117 different files. For BROAD's end also six free installers by Microsoft. Addresses and checksums are in `files.txt`. None was run.
- **Method:** pieces of 4,096 values were laid on every place of every file, in the sound's own number format. Sounds in the telephone format GSM were compared by which of their blocks are valid.
- **Run:** `analysis/program-files/run.sh`. Written afterward; not run from start to finish.

| Sound | Best result | Test sounds found again |
| --- | --- | --- |
| [[broad|BROAD]], 162 pieces | no file | 12 of 12 |
| [[lock-sound|LOCK]], right side | 0.223 of 1,326 files; the criterion was 0.5 | 6 of 6 |
| ♐621998 and ♐781246 of [[season-15-files|season 15]] | 0.212 and 0.208 of 1,236 files | 5 of 6, 6 of 6 |
| Season 15's Unreal files and JPEG pictures | no file | 12 of 12 each |
| [[slim|SLIM]] 0 and 1; [[harvest-sound|HARVEST]]'s slow layer | no file | 12 of 12 each |
| [[brill-49999|BRILL 49999]], both files | no file | 12 of 12 for a strong file, 3 of 12 for a faint one |
| [[belt|⊕BELT]] 20 | no file | 12 of 12 |

- **Control with real cases:** BRINE 4 and 5, LOCUS 9 and season 15's fire effect were found at their known bytes, at 0.91 to 0.99.
- **BROAD's end:** the filler PADDINGXX is 78 letters long. A signature block follows at once and runs for about 1,300 values, to the silence at 53:18.34. Its first certificate is the one in Microsoft's installer of Visual C++ 2012 Update 4, with a likeness of 0.985. It belongs to Microsoft's time stamp service and was valid from September 4, 2012, to December 4, 2013.
- **Checked apart:** the certificate ends in 256 random bytes, a seal. The place was fitted on the earlier bytes only, and 203 bytes of the seal were then read in BROAD 3, 5 and 8, which share one soundtrack. They agree at 0.875. The criterion set beforehand was 0.9, so it was narrowly missed. The seal of another Microsoft certificate gives 0.002, and 10,000 shuffles at most 0.268. (`lead_check.py`)
- **Rivals:** a program by another company could carry Microsoft's time stamp. Among the programs held here, 4 of 73 different signatures by other makers do, against 10,500 of 10,787 by Microsoft (`who_stamps.py`). These programs were not chosen at random. The signer's own certificate would come after the end of the sound, so the maker is very likely, not proven. A cut exactly where the filler ends is not excluded either.
- **Failed:** the mark for a lead passes over files whose neighboring versions are also held; a looser rule was added after the results. It gave two coincidences between regular tables and no find.
- **Could not see:** files under 4,096 bytes (72,000 for LOCK, 100,000 for the two noises), packages still compressed, 862 plug-ins in the GSM test, and which program ends BROAD.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/program-files/`

::evidence analysis/program-files/run.sh | every command
::evidence analysis/program-files/files.txt | the files compared, with addresses and checksums
::evidence analysis/program-files/second.txt | BROAD's certificate, by a second program
::evidence analysis/program-files/lead_check.py | the separate check of the seal
::evidence analysis/program-files/lead_check.txt | its result

### Which Unreal file is played in ⊕BELT?
Five soundtracks of ⊕BELT play one list of contents from a file of the Unreal Engine 4, one byte a value. The file was not found. Whether the other samples are files was undecided here; [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|a later test]] found many that very likely are.

**Question:** which file is it, and are the other samples of [[belt|⊕BELT]], [[sn-brother|⊕BROTHER]] and [[rate|⊕RATE]] computer files too?

- **Date:** December 24, 2026. **Status:** run once, step by step. That a value is one byte was checked with a second program; the rest was not.
- **Inputs:** 87 places in ⊕BELT 12, 15, 19, 20 and 22 [[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|where position + size gives the next position]]; the first 90,000 bytes of 11,061 public packages, of which 3,145 gave a usable list; the file lists of 32 public projects.
- **Method:** the criteria were written first. A short filter turned the wave into bytes and was tested on rows left out. Readings were compared with each other, and the sizes with genuine files. Eight genuine lists were played, compressed and read in the same way.
- **Run:** `bash analysis/belt-unreal/run.sh WORK HEADS TREES NOISES HULL.npy PYTHON TORCHPYTHON`. Written afterward; not run from start to finish.
- **Result, form:** a row is 68 one-byte numbers, not 34 two-byte numbers as first reported. The layout is that of Unreal Engine 4; that of version 3 is excluded.
- **Checked apart:** `lead_check.py` reads the raw wave, without the filter. If a value were two bytes, the two bytes of the position would be one height and move together. They do not (correlation 0.04). The second rises evenly by 180 levels of 256 over the 141 rows, at 0.996; the sizes predict 168.
- **Result, list:** ⊕BELT 20 holds 141 entries, 178 to 413 bytes long, at positions from about 2.40 to 2.45 million. In the tests with genuine lists the last byte of a size was off by 1.3 in the middle case, and positions by up to 131,000.
- **Result, one file:** most of the 59 separate readings are the same rows at other speeds. Their likeness is 0.9 to 1.00, against at most 0.65 read upward.
- **Result, kind:** the sizes agree with those of a Blueprint, a program drawn as boxes and lines: calls of functions, and the joints between boxes. Very likely.
- **Result, version:** 4.8 to 4.10, likely. Version 4.7 fits far worse.
- **Result, match:** none. The best list agreed in 17 of 24 rows, and as often with the sizes read upward. [[hull|HULL]], [[season-15-files|season 15]] and [[brill-49999|BRILL 49999]] very probably play other files, from about version 4.7.
- **Rival:** several files of the same make would obey the same rule, but would not give identical rows.
- **Failed:** the search for the other samples among season 15's noises and HULL. Pieces read backward matched as well as forward (0.997), and 10 of 24 test pieces were found, against a mark of 20. It decides nothing.
- **Changed on the way:** the first test lists included some with a single size and were replaced after the result was seen. Both results are kept.
- **Could not see:** lists beyond the first 90,000 bytes of a package; lists of fewer than about 30 rows; the exact version.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/belt-unreal/`

### Which other soundtracks hold tables, as BRILL 49999 does?
Five soundtracks of ⊕BELT play a list of contents as the Unreal Engine writes it into its files. BROAD holds many tables of an unidentified kind, and BRINE 12 two runs of nearly equal rows.

**Question:** which soundtracks are computer files that contain rows of a fixed length?

- **Date:** December 24, 2026. **Status:** run once; the list in [[belt|⊕BELT]] 20 checked with a program written apart. A list of positions and sizes in ⊕BELT 20: proven. That it is Unreal's: very likely. Rows in [[broad|BROAD]] and [[brine|BRINE]] 12: proven.
- **Inputs:** 581 soundtracks, 237.4 hours; 142 test sounds made by this project; season 15's 91 noises; 119 voice and music sounds; one genuine Unreal package.
- **Method:** each stretch was laid out in rows of every length from 0.14 milliseconds to 7.9 seconds. Candidates were tested for sharp limits, whole numbers of values, independent columns, and the rule position + size = next position.
- **Run:** `sh analysis/table-rows/run.sh WORK PYTHON TORCHPYTHON`. Written afterward; not run from start to finish.
- **⊕BELT 20:** 141 rows of 34 two-byte numbers, 5.2625 milliseconds each, from 4:34.46. **Corrected later:** [[test-log-files#which-unreal-file-is-played-in-belt|68 one-byte numbers]]. In an Unreal package each entry of the list of contents has 68 bytes, and the position stands two numbers after the size. The rule was written down before the values were read.
- **⊕BELT 20, checked apart:** `lead_check.py`, straight from the video. **Evenness** here is 1 if the position minus the predicted position is the same in every row, and near 0 if it is spread evenly; the **gain** is the evenness less that found without the size. Of all 1,156 pairs of columns the rule fits best at the predicted distance of two, and there in 140 of 140 steps, where chance gives 28. The evenness is 0.96, and 0.41 without the size. The rule's gain is 0.55; the best pair elsewhere has 0.15, rows read upward 0.24, and 60 shuffles at most 0.32. The first form of this check assumed full loudness and gave only 0.05; the loudness was then taken from the sound.
- **⊕BELT 12, 15, 19 and 22:** the same rule at several speeds. Of 10,854 runs of rows tried in these series and some others, 87 passed, all in the five soundtracks, and none with the rows read upward. Many of the 87 overlap. With rows of 33 and 35 numbers 56 and 52 pass, because rows cut slightly too short or too long keep the two columns two apart. A pass therefore shows the size and the position, not the row length.
- **BROAD:** 74 places with rows, mostly of 8, 10, 12, 16, 18, 24, 32, 36 or 48 values. 86% of 214 row lengths are whole at 4,419.2 values a second, and at most 40% at other rates.
- **BRINE 12:** 78 nearly equal rows of 432 bytes from 1.987 seconds, then 34 of 256 to 10.598 seconds. That they are copies of one piece of program code is likely; one of two predictions for it failed.
- **Rival for ⊕BELT:** another kind of file with a list of positions and sizes in entries of 68 bytes. The columns that should be zero in Unreal's entries are near zero, which speaks against it.
- **Failed:** BROAD as a Windows object file; ⊕BELT 10 and 20 against season 15's noises (0.43 and 0.38, mark 0.6); the control with rows of 33 and 35 numbers, for the reason given above. The length of 34 therefore rests on ⊕BELT 20 alone.
- **Fault, corrected:** the ends of 51 soundtracks had been searched only in part; the missed 26 minutes were searched. **Fault, not corrected:** `broad_read.py` reads BROAD's heights with a wrong scale, so the values it prints in the test for object files are wrong. The row lengths are not affected.
- **Could not see:** [[harvest|HARVEST]] under its buzz; tables much fainter than another sound; which packages ⊕BELT plays.
- **Raw results:** the `.txt` files in `analysis/table-rows/`

### Which version of Unreal saved the Blueprint in HULL?
The Blueprint was very likely saved by version 4.7 of the Unreal Engine, of February 2015. No public copy was found. The sound is two pieces laid over each other.

**Question:** which engine version saved the file played in [[hull|HULL]], and is it public?

- **Date:** December 24, 2026. **Status:** run step by step, not repeated by a second program. Version 4.7: very likely. Public file: not found, and the search outside was small.
- **Inputs:** HULL's sound; the first 90 kB of about 11,000 public Unreal packages of known versions; 9 more fetched.
- **Method:** public files are turned into the wave they would give and laid on the sound. Each wording and each order of fields is dated by counting public files. Criteria were written before most steps; where results were already known, `CHECKS.txt` says so.
- **Run:** `sh analysis/hull-blueprint/run.sh TORCH_PYTHON PYTHON HULL.npy HEADS WORK`. Written afterward; not run from start to finish.
- **Not older than 4.7:** from 0.12 to 0.79 seconds stands the search index of a Blueprint, 615 letters, with a misfit of 1.48 bytes. None of 348 public Blueprints of 4.6 has such an index, and 160 of 499 of 4.7 have. The sentence "This node is disabled ..." is in none of the 348 and in 91 of the 499.
- **Not newer than 4.7:** the fields of a joint fit at 13 places with a middle misfit of 9.0 as 4.7 stores them, and 39.5 as 4.8 does.
- **Two pieces:** from 12.14 to 15.9 seconds two pieces are added. Their sum has a likeness of 0.843. With the second piece taken from elsewhere it is 0.492, and one louder piece gives 0.746.
- **Control:** files of other versions, played in the same way, were told rightly in 11 of 11 cases. Of four from 4.7, three were told as 4.5 or 4.6. That measure therefore does not separate these; only the index and the sentence do.
- **Rival:** two different Blueprints, one for each piece. This is not excluded, but each piece gives 4.7 by itself.
- **Public file:** none of 735 search indexes held ends as HULL's does. Outside, the server refused after 9 files.
- **Failed:** three criteria were not met, among them the one for "both pieces are one package."
- **Could not see:** the engine's own templates and samples, projects without a license, numbers typed into the boxes, versions between 4.7 and 4.8.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/hull-blueprint/`

### Which files are played in HULL and BROAD?
HULL's sound is, for the most part, a Blueprint of the Unreal Engine 4, a program drawn as boxes and lines. BROAD's sound ends with the end of a Windows file. **Later result, December 24, 2026:** the file and much of the rest [[test-log-files#which-files-are-played-in-broad|belong to Microsoft Silverlight]].

**Question:** which kind of file is played in the soundtracks of [[hull|HULL]] and [[broad|BROAD]]?

- **Date:** December 24, 2026. **Status:** run step by step, then checked with a program written apart. HULL from 0.8 to 12.1 and from 15.9 seconds, and the end of BROAD: proven. The rest of BROAD was open and is now partly known, as stated above.
- **Inputs:** the WebM copies; 12 genuine Unreal packages; public texts of many file formats; 743,543 strings for comparison.
- **Method:** a known text is turned into the wave it would give at the known rate and laid on every place of the sound. The misfit is given in bytes (root mean square). Criteria were written before each step.
- **Run:** `sh analysis/hull-broad-bytes/run.sh PYTHON WORK GENUINE_LIST WORDS HELD_LIST`. The list of steps was written afterward and has not been run from start to finish.
- **HULL, first part:** at 14 places stand the fields of a pin, the point where a line enters a box: the words K2Node, Target and Target, each with its length before it and a zero after it. The misfit is 3.9 to 6.2. With the fields moved by one value it is at least 29.6.
- **HULL, last part:** near 18.3 and 18.5 seconds stands a text of 83 letters that the engine writes itself: "This node is disabled and will not be called. Drag off pins to build functionality." Misfit 6.6 and 5.4; its words in 1,000 other orders at least 35; at a rate 0.5% off 11.7 to 13.0.
- **HULL's rate:** 1,829.725 values a second to the end. From 15.9 seconds the sound is about 2.85 times louder and cut off at full height, and from 12.1 to 15.9 seconds [[test-log-files#which-version-of-unreal-saved-the-blueprint-in-hull|two pieces are added]]. The clocks of the two pieces lie about 0.43 of a value apart, which had hidden the rate there.
- **HULL's opening:** from 0.09 to 0.79 seconds, text with two bytes to a letter (misfit of the zeros 0.80; shifted by one value 13.6). It is [[test-log-files#which-version-of-unreal-saved-the-blueprint-in-hull|the search index of the file]].
- **BROAD:** from 53:17.955 stands the manifest of a Windows program, a standard text of about 330 characters that says which rights the program needs. Misfit 2.9; at a rate 0.5% off 14.9; its words in other orders 35.9. The filler PADDINGXX follows (2.3), and then, as found later the same day, [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|the beginning of a digital signature]].
- **Check written apart:** `lead_check2.py`, straight from the videos, by correlation.

| Text | Score | Best of its other orders |
| --- | --- | --- |
| HULL, the pin | 0.992 | 0.772 of 300 |
| HULL, "This node is disabled ..." | 0.990 | 0.527 of 300; four other sentences of that length 0.34 to 0.41 |
| BROAD, two lines of the manifest | 0.996 | 0.843 of 200 |
| BROAD, end of the manifest with the filler in its usual form, PAPADDINGXX | 0.997 | 0.908 to 0.978 for eleven other forms of the join |

- **Rival:** an overloaded recording cannot give these texts. It is not excluded for the rest of BROAD, where only the steady rate and rows of equal length speak for a file. BROAD's clock jumps many times, so the sound was cut and pasted after it had been slowed, and the rest need not be the same file.
- **Failed on the way:** single bytes cannot be solved without a known text (misfit 3.6 in HULL, 5 to 9 in BROAD). Three tests with short words did not meet their criteria, and so did 14 single names in the separate check (`lead_check.txt`). In BROAD no list of Windows functions, no machine code and no picture or sound header was found.
- **Could not see:** bytes under about 57 and 83 in HULL's loud parts; how far back the last piece of BROAD runs; which Blueprint and which program they are.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/hull-broad-bytes/`

### Which other soundtracks are computer files?

**Later result, December 24, 2026:** [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|HULL and BROAD]] are very likely files; this test did not find them.

FORM and season 15's noises are computer files played as sound. This test looked for the exact tones that such files give in every other soundtrack. No new one was found, but the test misses all compressed files and about two thirds of the others.

**Question:** season 15's noises and [[form|FORM]] are files played as sound. Are any others?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** the 579 different soundtracks in `analysis/depth-elsewhere/list.tsv`: left, right and their difference. One 3-second block in three for those over 15 minutes.
- **Method:** files with records of equal size give tones at the playing speed divided by a whole number, and repeat at whole widths. Both were counted and compared with 200 wrong playing speeds. The threshold was fixed on known files and 104 ordinary sounds.
- **Run:** `bash analysis/file-sounds/run.sh EMPTYFOLDER UNSTRETCHED PYTHON`
- **Result:** FORM 0 and 1 pass, and FORM 2 nearly does. Ten season 15 clips show a single whole width. So does [[crimp|CRIMP]]'s right side, which is a plain pulse every 60 ms. [[recover|RECOVER]] nearly passes, on one tone of 2,450 Hz. No new file was found.
- **Controls:** 0 of 104 ordinary sounds pass. Of 50 sounds made from uncompressed files, 18 pass or show one width. Of 30 made from compressed files or compiled Python, none do.
- **Second check:** `lead_check.py`, written separately, compares the loudness at those pitches with 199 wrong speeds. Of 31 soundtracks tried, the three FORMs stand out, and RECOVER by its one tone.
- **The same file twice?** Nothing links FORM, CRIMP and season 15's clips.
- **Failed on the way:** the first full run was discarded, because a rounding fault made slow sounds pass. The first mark for "same file" was too weak and was replaced. None of the 15 known season 15 files passes the full mark, because they are too short.
- **Could not see:** compressed files, short files, files without equal records, and files played slowly. The test expects 8,000 to 48,000 values a second. It gives "no" for both sides of [[lock|LOCK]], for [[harvest|HARVEST]] and for [[cullet|CULLET]], which other tests have shown to be files or text played at 300 to 5,000 bytes a second. A "no" here therefore says nothing about slow files.
- **Later result, December 25, 2026:** [[test-log-files#which-other-soundtracks-are-files-played-slowly|the survey of slowly played files]] has since covered this gap. It examined all 579 soundtracks, each side apart, at 20 to 8,000 values a second, and found LOCK, HARVEST, CULLET, FEND, BRINE and LOCUS. It missed [[quot|QUOT]], a known text, and did not recognize HULL and BROAD as files.
- **Raw results:** `CHECKS.txt`, `survey.tsv` and the `.txt` files in `analysis/file-sounds/`

### Do other soundtracks hold the rows of a picture?
No new picture was found. The method found the known pictures in LOCK and FORM 2 without a hint. In four parts of LOCUS it found tables whose records are 10, 24, 28 and 38 bytes long.

**Question:** a picture stored without compression and played as sound repeats itself roughly once in every row. mnat's program for [[lock|LOCK]] (`lock.rs`) uses this to find the length of a row. This project had drawn sounds in rows for seven soundtracks or series only. Does any other hold a picture?

- **Date:** December 25, 2026. **Status:** run twice, with two rules. The marks of each were written before its run.
- **Inputs:** 205 sound files, one for each distinct soundtrack that is not only the usual voice, both sides separately. After the first hour the second run read three neighboring stretches of four seconds in every 72 seconds.
- **Method:** the likeness of the sound with itself was measured at distances of 64 to 20,000 samples (44,100 a second). A distance counts if it stays the same in three stretches running and the likeness falls over 2 and 8 rows, which it does not in a steady tone. The sound was then drawn in rows of that length and looked at. A picture needs edges over at least 10 rows in both directions.
- **Run:** `scan18.py`, `rows18.py`, `draw18.py`, `rows_plants.py`, `rows2.py`, `rows2_read.py` and `rows2_draw.py` in `analysis/mnat-round18/`
- **Result:** 130 sides have a lasting distance. 109 distances over 200 samples were drawn. Only three show a picture, all known: Doom 3's color cube in LOCK's left side, the rows of LOCK's right side, and [[form|FORM]] 2. The others are tones, rhythms, repeated notes and tables.
- **Result, [[locus|LOCUS]]:** one byte lasts 245 samples there. The distances are 2,450.25 samples in LOCUS 6, 5,880.29 in LOCUS 11, 6,859.80 in LOCUS 4 and 9,309.22 in LOCUS 13. These are 10.00, 24.00, 28.00 and 38.00 bytes. The drawings show upright stripes, as a table with equal records gives. The files were already known to be Windows programs.
- **Control:** of 40 photographs turned into sound by this project and compressed, the second rule finds 38 (32 asked).
- **Failed checks:** the first rule found 13 of 40 and was replaced. It passed over sounds whose neighboring rows are too much alike.
- **Could not see:** rows over 0.45 seconds, such as those of the icons in LOCUS 2, short pictures in the parts that were passed over, pictures of under 12 seconds, and compressed pictures. Distances of 1,250 and 5,000 samples are the edges of the ranges searched and mean nothing.
- **Raw results:** `CHECKS.txt`, `rows18.txt`, `draw18.txt`, `rows2_plants.txt`, `rows2_read.txt` and `rows2_draw.txt` in the same folder

::image analysis/mnat-round18/rows.png | Four sounds in rows of the distance found, drawn by this project. LOCK, left: Doom 3's color cube, slanted because the distance found is not the length of its rows. LOCK, right: the known rows. LOCUS 13: a table with records of 38 bytes. BROTHER 1: a tone, no picture

### Which other soundtracks are files played slowly?

**Later result, December 24, 2026:** HULL and BROAD, not found here, [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|play lists of values at 1,829.73 and 4,419.19 a second]].

BRINE is a computer file played as sound, 5,000 values a second. Two of its videos hold part of a 64-bit Windows program. LOCUS's values, unknown here, were [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|read later]]: they are very likely Windows programs as well. A stretch of BRINE 0 [[test-log-files#which-program-is-brines-64-bit-windows-program|was named later]].

**Question:** which soundtracks, besides the known ones, are files or text played slowly?

- **Date:** December 23, 2026. **Status:** Run once, in batches.
- **Inputs:** 579 soundtracks, each side separately, plus BRINE 14. Comparisons: 84 sounds made by this project and 7 ordinary Windows programs.
- **Method:** the criteria were written first. Look for a sharp upper edge, a steady clock, repeating records, and values that gather on few heights. For BRINE, read the values and test for a program's table of functions: the end of each function should match the beginning of the next.
- **Run:** the scripts in `analysis/slow-files/`, in the order extract, survey, values, fourth, judge, bytes5k, table_scan, join.
- **Result:** all 15 distinct [[brine|BRINE]] sounds run at 5,000 values a second. BRINE 0 and BRINE 3 hold a function table (0.76 from one row to the next, at most 0.07 further on). [[locus|LOCUS]] and ROOT carry values at 360 a second and SLIM 0's right side at 285, contents unknown. RELOCK was not shown to be a file by this test; [[test-log-sound#were-relocks-silences-inserted-into-its-sound|a later one]] found a rate of about 2,773 values a second under the silences. Its steady rate of 61.0 [[test-log-sound#how-often-is-relocks-sound-switched-off|is that of short silences]], which fill a sixth of each period.
- **Controls:** 39 of 40 stepped test sounds were found. The first clock test found none of 10 smooth byte sounds; a second found all 10 and passed none of 10 music and noise sounds. Steady tones pass it wrongly.
- **Second check:** seven ordinary 64-bit programs give 0.70 to 0.81 on the table test. Shuffled rows and rows of 11 or 13 give no table. A program written apart from the others (`lead_table.py`) read BRINE 0 and BRINE 3 again. In rows of 12 values, the fourth and eighth columns, which are always 0 in such a table, vary least: 0.3 and 0.4 of the ordinary spread. The end of one row matches the beginning of the next at 0.61 to 0.80, and its own beginning at -0.1 to -0.3. In BRINE 0 all of this stops at 21 seconds. In BRINE 3 it starts at 76 seconds.
- **Failed on the way:** the first record test missed BRINE and was dropped. The second clock test was designed after seeing BRINE. The survey misses QUOT, a known text. The join of BRINE 3 to BRINE 0 passes one of three measures.
- **Could not see:** which program it is, exact bytes, values above 8,000 a second, and smooth bytes in sounds without a sharp upper edge.
- **Raw results:** `CHECKS.txt` and the `.tsv` and `.txt` files in `analysis/slow-files/`

### Which other soundtracks are files opened in a telephone format?

HARVEST's slowed layer is a file read as VOX ADPCM. This test looked for VOX, GSM and other raw formats in the unexplained soundtracks. No new file was found in a long video. One season 15 noise, ♐456844, is very likely VOX and not the similar IMA.

**Question:** which unexplained soundtracks are ordinary files opened in a raw format of the library libsndfile?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** 144 soundtracks: 112 unidentified or grouped with them, 19 known, 13 of voice, speech or music. Long ones were read in three stretches of 60 s.
- **Method:** the criteria were written first, and several were changed on the way. A program, a sound file and a picture were read in 13 formats at four speeds and saved as AAC and Vorbis. The properties that survived were then measured in the soundtracks.
- **Run:** `bash analysis/phone-formats/run.sh WORK PROJECT PYTHON`, about 1.5 hours
- **Result, long videos:** none identified. In RESET_STRANGE_YD and HOLDOUT, 11 to 20% of the large steps exceed 75% of full height. VOX allows 71.0%, and test files gave 0.2% at most.
- **Result, LOCK:** the right channel repeats every 11,814.80 samples in three stretches of 400 s ([[test-log-files#do-pieces-of-locks-sound-lie-where-they-should-in-both-programs|a finer measurement]] gives 11,815.4), and 0.1 to 0.4% of its power lies above the limit for GSM blocks of that length.
- **Result, ♐456844:** its spectrum differs from VOX test files by 0.34 dB on average and from IMA by 2.01 dB. ♐657683, the same file at one byte a point, shows no filter that could explain the difference (0.14 dB).
- **Comparisons:** 104 copies of ordinary sounds, half of them used to set the marks. In the other half, without steady tones, none of 46 passed as VOX or GSM and 2 passed as DWVW.
- **False alarms:** 16 of the 112 soundtracks passed a first mark for VOX, GSM or DWVW. Fourteen failed the second test. The other two, ♐223900 and ♐859927, have the same sound as the known ♐781246 and ♐621998.
- **Failed checks:** the first criteria were set by steady tones and had to be replaced. A first verdict on ♐456844 was withdrawn, because filtered IMA gave the same search error. Three further tests on it failed their own controls, and one did not meet its criteria. The survey missed LOCK's right channel until longer stretches were read.
- **Could not see:** plain numbers, floats, and u-law or A-law by format alone; VOX at 44,100 points a second unless the file is packed; short passages between the stretches.
- **Raw results:** `CHECKS.txt`, `table.txt`, `summary.txt`, `follow.txt`, `followgsm.txt` and the `s15*.txt` files in `analysis/phone-formats/`

::image analysis/phone-formats/formats.png | Left: the spectrum of ♐456844 (dashed) follows test files read as VOX ADPCM, not those read as IMA ADPCM. Right: in HARVEST's slowed layer the steps between points end near the largest step that VOX allows. In RESET STRANGE YD and HOLDOUT they go on beyond it

### Which other soundtracks are files opened as VOX, and does SLIM's file hold HARVEST's recording?
Only SLIM 0, SLIM 1 and HARVEST carry the steady tone that an overloaded sound file makes when it is opened as VOX, a telephone sound code. SLIM's file was not found in HARVEST's, but the middle of HARVEST's file cannot be read well enough to exclude it there.

**Question:** Which soundtracks are computer files opened as VOX ADPCM, and is the recording in SLIM's right channel the one in HARVEST?

- **Date/Status:** December 24, 2026. Run once, step by step; the full script has not been run from start to finish. Other files: none found. Same recording: not found, open for the middle of HARVEST.
- **Inputs:** 581 soundtracks, 237.4 hours, of which 21 are silent. 278 test files made by this project. HARVEST's numbers as decoded in `analysis/harvest-bytes/`.
- **Method:** The highest 16-bit number, opened as VOX, gives one peak in every four values, at a fixed share of the full range. Every clock from 20 to 24,000 values a second was searched for this tone. Slow rises, the largest step VOX allows and its step table were tested as well. SLIM's numbers, as highest, lowest or between, were then compared with HARVEST's and with all other soundtracks.
- **Run:** `bash analysis/vox-search/run.sh WORK HARVESTBYTES PYTHON`, about 3 hours. Marks in `CHECKS.txt`.
- **Result, tone:** SLIM 0 at 285.001 and SLIM 1 at 284.999 half bytes a second, with heights of 0.530 and 0.528 of the range. HARVEST at 4,999.999, height 0.604. No other soundtrack passes.
- **Result, SLIM and HARVEST:** highest likeness 0.28 at the usual sampling rates, backward 0.29. At speeds from 0.25 to 4, at most two of six pieces fall in line.
- **Result, SLIM and other soundtracks:** highest likeness 0.41 over the whole length of 559 soundtracks, backward 0.38.
- **Result, SLIM 0 and 1:** no shared passage of 2,000 numbers or more. The clock does not run on from one video to the other (129 and 40 degrees off), so they are not one slowed sound cut in two.
- **Controls:** All 48 overloaded test files opened as VOX were found, with heights of 0.50 to 0.53 or 0.62 to 0.74 depending on how the values are joined. IMA gave 0.66 to 0.70 or 0.84 to 0.99. A piece of HARVEST with SLIM's losses was found at its true place with 0.77.
- **Second check:** `second.py`, written apart and without a spectrum or decoder, gives heights of 53.3% and 53.2% for SLIM 0 and 1 and 68.1% for HARVEST. Test files gave 53.6% and 67.8% for VOX, and 70.2% and 88.6% for IMA.
- **Third check:** `lead_check.py`, written apart, looks in blocks of 20 seconds for a line at a quarter of the clock that is ten times stronger than at eight wrong clocks. SLIM 0 has it in 22 of 36 blocks, SLIM 1 in 30 of 36 and HARVEST in 359 of 359; SLIM 0's left side, JALVINSACH, CLEAN 1 and GOLDEN have it in none. HOLDOUT has a line at 1,250 Hz in all 275 blocks, but not the height that VOX gives, so an ordinary tone is not excluded there.
- **False alarms:** the left side of CLEAN seemed to have the same four-value turn. Its peaks climb by one byte step a turn, which VOX cannot do. [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|It was later read as text]] with a turn of three. RECOVER's right side passed the step test only at the band edge of its coder.
- **Failed on the way:** HARVEST's height misses the preset mark by 0.006, because other sounds widen its range. A test of the largest rise failed on this project's own files and was withdrawn.
- **Could not see:** VOX at 44,100 values a second; most uncompressed pictures at 5,000 and 8,000 a second; programs at 285; short passages without the tone between the six places sampled. In HARVEST: unreadable seconds, about 173 to 307 s of the file, and a mix of its two channels.
- **Raw results:** the `.txt` files and `scan.jsonl` in `analysis/vox-search/`.

::image analysis/vox-search/tone-heights.png | Clock and height of the steady tone with one peak in every four values. Left: test files made for this project, opened as VOX (blue) and as IMA (orange). Right: every soundtrack with 30 or more matching passages. Blue marks the known VOX files; the gray ones have no steady clock or, like CLEAN, are not VOX

### Which other soundtracks hide files, read as LOCUS is read?
Texts that stand in very many computer files were looked for in all 579 different soundtracks, in the way LOCUS has to be read and in similar ways. They were found only in LOCUS, at ten places in LOCUS 2, 6 and 11.

**Question:** which soundtracks other than the known ones are computer files opened as sound?

- **Date:** December 23 and 24, 2026. **Status:** finished with cuts. Negative outside LOCUS for the parts read. A file elsewhere is not excluded.
- **Inputs:** 579 different soundtracks (`analysis/depth-elsewhere/list.tsv`), 91 noises of season 15, and 78 test sounds made by this project.
- **Method:** each soundtrack was tested for a steady clock between 50 and 48,000 values a second. The values at each clock, and the samples at the file's own rate, were compared with the heights that 93 texts would have in 33 ways of reading, forward and backward. A find had to miss by at most 0.2 of the text's spread, and by at most half as much as the best of 20 mixtures of the same bytes. 12.7 million scores.
- **Run:** `analysis/file-chains/run.sh` lists the steps. They were run one by one, not as one script.
- **Result:**
    - LOCUS 2: the known sentence "This program cannot be run in DOS mode." at the start, and two manifests at 3:49:15 and 5:32:22. A manifest is a text inside a Windows program that states what it needs.
    - LOCUS 6: two copyright notices of the compression library zlib at 2:05:06 and 2:29:20, the table of the checksum CRC-32 at 2:07:27, the first line of an XML text at 2:08:05, and a manifest at 4:14:20.
    - LOCUS 11, the same sound as LOCUS 9: the XML line at 0:42:05 and 3:17:53.
    - No find in any other soundtrack.
- **Controls:** 58 of 60 test sounds with a file gave a true text, and none of 18 without one. The 91 noises gave none.
- **Second check:** `second.py`, with its own table for A-law, found all ten places again. The first sentence is the weakest: it misses by 2.7 units of 128, and the next best place by 4.4. The others miss by 2.2 to 5.7, the next best by 13.1 to 25.3.
- **Third check, a prediction:** `lead_check.py`. The search had compared 192 bytes of the CRC-32 table. The table has 1,024, which follow from a formula. The other 832 were calculated and looked for alone in ten minutes of sound. They were expected at 7,648.330 seconds and stand at 7,648.330, with a likeness of 0.974. The best other place has 0.43, a table for another checksum 0.17, and 20 shuffled tables at most 0.18.
- **The manifests confirm the borders of the files.** Windows programs usually keep their manifest near the end. The two in LOCUS 2 stand 9,403 bytes before the end of the first file and 6,975 bytes before the end of the second, as [[test-log-files#which-exact-files-are-played-in-the-soundtracks-of-locus|measured earlier]] from other parts of the sound.
- **Version of zlib:** not settled. From 1.2.0 on, zlib usually keeps seven more tables behind the first. They do not follow in LOCUS 6 (at most 0.35). The table may therefore come from an older version, from a build without them, or from another library: many programs use CRC-32.
- **Failed on the way:** the first mark was too loose and was tightened on the test sounds. Two backward matches in LOCUS 6 met the criteria and were judged false afterward. [[dual|DUAL]]'s 5,333.3 values a second were not confirmed: no such clock was seen in ten stretches.
- **Could not see:** outside LOCUS, 51 of 268 readings at a clock covered only a part of a long soundtrack, 1% of [[harvest|HARVEST]] and 10% of DUAL. At the file's own rate mostly the first 21 to 24 seconds were read. Files without any of the 93 texts, and those whose clock was missed (11 of the 60 test sounds), stay unseen.
- **Raw results:** `CHECKS.txt`, `clock.tsv`, `hits.txt`, `second.txt`, `lead_check.txt` and `kind.txt` in `analysis/file-chains/`

### Which soundtracks play values at a steady rate?
DUAL's machine noise runs at exactly 5,000 values a second and JALVINSACH's noise at 933.57. JALVINSACH is a slowed recording, and DUAL is most like one. No new computer file was found.

**Later result, December 25, 2026:** [[diagonal#the-sound|DIAGONAL]]'s sound [[test-log-colours#do-mnats-findings-on-the-3d-shapes-hold|has a clock of 802.109 ticks a second]], which this test did not report. Its negative answers are therefore weak for sounds that stand at full height nearly all the time.

**Question:** a computer file played as sound, such as [[broad|BROAD]] or [[brine|BRINE]], has a steady rate of values. Which soundtracks have one between 80 and 12,000 a second, and is it that of a file?

- **Date:** December 24, 2026. **Status:** run once, step by step. The rates of DUAL, JALVINSACH and BERING are proven, those of LOYAL and PER likely.
- **Inputs:** 581 soundtracks, whole length, both channels, of which 21 are silent. For comparison, sounds made by this project.
- **Method:** where one value gives way to the next, the wave bends. The squared change and the fourth power of the wave therefore have a steady tone at the rate. Their spectra were averaged over stretches of 30 seconds. Each hit was tested for keeping step from start to end, for an end of the spectrum at half the rate, and for a plain tone as the cause.
- **Run:** `bash analysis/value-rates/run.sh PYTHON EMPTYFOLDER`. The list of steps was written afterward and has not been run from start to finish.

| Sound | Values a second | Keeps step (1 is perfect; chance) | Fall of the spectrum at half the rate |
| --- | --- | --- | --- |
| [[dual|DUAL]] | 5,000.000 | 1.00 (0.20) | 74 dB |
| [[jalvinsach|JALVINSACH]] | 933.5705 | 0.83 (0.14) | 15 dB |
| [[bering|BERING]], by a member of the community | 5,512.000 | 0.99 (0.42) | 45 dB |
| [[loyal|LOYAL]] | 7,285.675 | 1.00 (0.25) | none |
| [[per|PER]] | 9,669.334 | 0.99 (0.53) | none |

::image analysis/value-rates/steady-rates.png | Left: the moment at which the values change, followed through four soundtracks. Middle: DUAL's machine noise ends at 2,500 Hz, the handshake in front of it does not. Right: LONE has a tone at 1,294 Hz and no such end

- **BROAD:** 4,419.20 stands in 94 of 107 stretches, and a quarter of it, the sign of numbers of four bytes, in 38.
- **Second check:** `lead_check.py` searches four separate quarters of each sound with another signal, the size of the second difference, over all rates. The five rates are among the five strongest lines in every quarter.
- **Rival:** a slowed recording has a steady rate too. JALVINSACH is one, and LOYAL, a song, very likely another. In LOYAL and PER a faint tone stands at the rate itself, so a whistle in an overloaded sound could also be the cause.
- **False alarm:** LONE has a line at 2,588 that passes the test of keeping step. It is twice a tone of 1,294.000 Hz. That test alone is therefore no proof.
- **Controls:** the right rate, or half or twice it, is among the 40 strongest lines in 46 of 52 known cases, and is named without help in 30. None of 18 pieces of music and speech is given a rate. All 48 sounds made with held values or file bytes were found, but only 1 of 16 smooth ones.
- **Failed on the way:** the first rule for setting aside the sound coder's own tones would have hidden DUAL's rate. It was changed after the lines had been seen. The test for an end of the spectrum was added after the hits were known.
- **Could not see:** smooth sounds joined smoothly, sounds under about 25 seconds, and rates above 12,600.
- **Raw results:** `CHECKS.txt`, `final.tsv` with one row for each sound, `lead_check.txt` and the other `.txt` files in `analysis/value-rates/`

### Are the sounds that rest at the lowest value computer files?
**Later result, December 24, 2026:** [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|GOLDEN's sound holds records of Windows event logs]], at 171.474 values a second. Its pitch was raised, and its length was not changed. [[hull|HULL]] is a file of the Unreal Engine 4, and 64.8% of [[broad|BROAD]] is files of Microsoft Silverlight (both proven).

CRIMP's right channel spells the word LIST. HULL and BROAD play lists of values at a steady rate, as a computer file opened as sound does. GOLDEN's sound was lengthened by repeating short pieces. LOYAL, DIAGONAL and CRIMP's left channel look like overloaded sounds.

**Question:** are DIAGONAL, LOYAL, CRIMP, HULL, BROAD 0, GOLDEN and FOLD text or other files played as sound?

- **Date:** December 24, 2026. **Status:** run once, step by step. LIST, the rates of HULL and BROAD, and GOLDEN's repeats: proven, the first three also by a second program. That HULL and BROAD are files: very likely. GOLDEN's source: likely. All three were settled later, as stated above.
- **Inputs:** the WebM copies; CLEAN 1 as the known case; signals and files made by this project; an English word list.
- **Method:** criteria were written before each step, and changes are dated. The wave was solved for values from 0 to 255 on a grid, and the rate found from the drift of the best start. CRIMP's levels were compared with known bytes sent through the same kind of compression.
- **Run:** `sh analysis/resting-low/run.sh PYTHON OUTDIR en_US.dic OURFILE`. Written afterward; not run from start to finish.
- **Result, CRIMP right:** 819 pulses (823 by a later count that includes those cut by a pause), one every 60 milliseconds, at four levels, 75.80, 72.90, 82.66 and 83.84 on the scale of bytes. L, I, S and T are 76, 73, 83 and 84. A full run has 50 pulses of one letter, and the order L, I, S, T is kept throughout. The four bytes, made into sound here and compressed, agree within 0.05; every neighboring byte misses by 0.69 or more.
- **Result, HULL:** 1,829.76 values a second (later measured as 1,829.725). Values are alike at distances that divide by 4, as in files of four-byte numbers.
- **Result, BROAD:** 4,419.20 values a second. The test for distances of 4 passes at one of eight places.
- **Result, GOLDEN:** each piece of 36.64 milliseconds begins with the last two thirds of the one before. Without the repeats the pitches end at 82 to 84 Hz, which would give about 173 values a second. The [[test-log-sound#is-goldens-sound-a-text-file|older test for text]] read the wave with the repeats in it, so its "no" does not cover the source.
- **Result, others:** LOYAL and DIAGONAL have no upper edge of pitch between 40 and 7,500 Hz, and stand at one of the two ends for 93 to 97% of the time. FOLD has no grid at 3,570 to 3,930 values a second.
- **Second check:** `lead_check.py` uses another method for each. For CRIMP it takes only the ratios of the differences between the levels, which no change of volume can alter: -0.370 and 0.861, where LIST gives -0.375 and 0.875. By the ratios alone 52 of 439,400 strings of capitals fit as well; the heights themselves leave LIST. For the rates it searches the moments at which the wave changes for any steady tone between 300 and 7,000 Hz. In HULL the strongest is 1,829.67 and 1,829.75, in two of three stretches. In BROAD it is 4,419.20, 4,419.21 and 4,419.23 in three of four, and exactly a quarter of it, 1,104.80, in the fourth.
- **Controls:** CLEAN gives its known rate (0.97, 0.98). Noise cut off in the same way gives at most 0.22. Of 2,916 English words of four letters LIST is nearest; four random levels have a word as near in 0.4% of tries.
- **Rival:** for LIST, a generated pulse of four loudnesses, which would have to hit four bytes that spell a word. For HULL and BROAD, a slowed recording with held values, which has a steady rate too.
- **Failed on the way:** the first edge test, the first solver, a reading of GOLDEN as enlarged pixels, and three marks for CRIMP. LIST was seen by eye first, and the controls came afterward.
- **Could not see:** files made much too loud, which look like the last three sounds; files at 44,100 values a second; exact bytes; and what lies between CRIMP's letters. The level there, about 11, fits line ends (13 and 10 by turns, about 10,000 a second) and also a constant value. A single letter with one 13 and one 10, each held for 20 milliseconds, is excluded.
- **Raw results:** the `.txt` files in `analysis/resting-low/`

## LOCK

### Do seven main results survive an attempt to refute them?
None of seven was refuted, but one rests on more fitted numbers than its page had stated, and the order of marks and results cannot be shown to outsiders.

**Question:** do the main results of this wiki survive tests designed to refute them, with new programs and with a rival explanation stated beforehand?

- **Date:** December 25, 2026. **Status:** run once; two tests were repaired after a first run, as noted below. The tests were made by the same AI model as the results and are no outside review.
- **Inputs:** the public videos; pages of transcripts saved by the Internet Archive in 2016 and 2017; the program files of Hearthstone and Doom 3; satellite maps of water. HARVEST's colors, LOCK's decoded sound and BREADTH's mesh after its third step were taken from this project's earlier files.
- **Method:** for each result the best rival explanation was written down with what it predicts. A program written afresh then tested a case in which the claim and the rival differ.
- **Run:** the programs in `analysis/refute/`; predictions, outcomes and missed marks in `PREDICTIONS.txt`

| Result | Test | Outcome |
| --- | --- | --- |
| [[posting-machine#random-numbers|Random letters on Twitter]] | The generator against transcripts saved in 2016 and 2017 | NIL 30,009 of 30,009, POINT 5,804 of 5,804. Moved by one place: 2.7% |
| [[breadth#the-steps-in-blender|BREADTH's steps in Blender]] | 3,053 rings that no fit had used | 95.4% in order; with other starting numbers 17.6% and 32.9% |
| [[harvest#the-reservoir|HARVEST's reservoir]] | All positions in two map tiles, about 2.3 billion | Likeness 0.297 at the stated place, 0.169 at the next best |
| [[lock-sound|Program files in LOCK]] | 80 passages at random places | On one line: Doom 3 66%, Hearthstone 63% and 77%; other programs and versions 12 to 31% |
| [[had-the-originals|LOCK's picture of 2022]] | Only pixels that the video does not show | 0.107 and 0.119 for the quarter turn, at most 0.081 and 0.073 for 620 other moves |
| [[holdout|HOLDOUT's text]] | The noises grouped without a text, then compared with 20,000 other passages | The poem fits completely, the best other passage 41% |
| [[dual#the-sentence-in-the-sound|DUAL's sentence]] | 821,531 other passages laid on the 17 heights | Misfit 0.0096 for the sentence, 0.437 for the best other |

- **Failed checks:** both marks for LOCK's sound were missed: at least 70% on the line, and under 5% for other programs. 19 of the 21 passages of Doom 3 off the line fit equally well on it, because they repeat within the file; those of Hearthstone are not all explained. The first test of BREADTH without fitted regions gave 27% where 60% had been predicted, because of a fault in its window. Repaired, it gave 80.6%.
- **Corrections that followed:** BREADTH's calculation has 11 fitted numbers besides the scale, where its page had named three settings. The single shape in [[season-17|season 17]] was lowered from likely to possible. The two programs in LOCK, graded proven before, are graded very likely, because their criteria were missed and no later test with a new criterion has been passed.
- **Could not see:** whether criteria were set before results. Of 291 files with such marks, none was committed to the project's record before the results of its folder. CREM, the voice, the sizes of the pictures and the seasons were not tested again.
- **Raw results:** the `.txt` files in `analysis/refute/`

::evidence analysis/refute/PREDICTIONS.txt | predictions, changes and outcomes
::evidence analysis/refute/marks_history.txt | marks and results in the project's record

### Do the file marks in LOCK's sound show hidden files?
They do not. The marks return when the steps are repeated, but patterns without a meaning are as frequent, and none of the marks lies at the beginning of a file of its kind. The suspicion behind them, that LOCK's pictures are icons from a program, was right.

**Question:** in April 2024 tukkek turned [[lock-sound|LOCK's sound]] into bits and found the first bytes of file types in it, the mark of a UTF-32 text 65 times. On December 25, 2026, tukkek asked the community to check the odds. Are these marks signs of files?

- **Date:** December 25, 2026. **Status:** run step by step. The counts are settled. That no file whatever is hidden in LOCK is not shown.
- **Inputs:** LOCK; tukkek's archive of April 7, 2024 (80 extracted files and a list of places) and ten pictures of September 2, 2026, both from the community's Discord; `Hearthstone.exe` of June 12, 2015, and `DOOM3.exe` 1.3.1, only read; 37 other soundtracks.
- **Method, the steps:** the archive does not say how sound became brightness. The 2,352 brightnesses in the list were compared with the sound. They are the left channel at 480 values a second, one for every 100 samples, with brightness = 1/2 − height/2. A bit is 1 from 0.4 upward, and every place is searched. No row length is needed.
- **Method, comparison:** the same count in LOCK backward, at other cut-offs, in other soundtracks, in 20 artificial noises, and for patterns of the same form that mark nothing.
- **Run:** see `commands.txt`. `checks/lock-sound/lock_marks.py` repeats the main counts from the video alone.
- **Result, repetition:** all 2,352 brightnesses agree within 0.053, where rounding alone allows 0.05. 99.6% of the bits agree with the archive. 75 of the 80 marks return at the same place, among them the JPG mark, the icon mark and 62 of the 65 UTF-32 marks.

| In LOCK, 789,475 bits | 16-bit marks (three kinds) | UTF-32 | Icon | JPG |
| --- | --- | --- | --- | --- |
| tukkek's list | 13 | 65 | 1 | 1 |
| Repeated here | 12 | 64 | 1 | 1 |
| Expected from fair coins | 36 | 0.00018 | 0.00018 | 0.00018 |
| Expected if each bit is 1 by chance as often as in LOCK (82.7%) | 0.8 | 0.000000005 | 0 | 0.001 |
| LOCK's stretches of equal bits, shuffled 200 times | 2.2 | 14 (6 to 23) | 0.2 | 0.03 |
| LOCK backward | 2 | 11 | 0 | 0 |

- **Result, odds:** 32 fair coins give one given pattern once in 4,294,967,296 throws. LOCK offers 789,444 places, so the chance of finding one given mark is 0.018%, or 1 in 5,400, and of any of the three long ones 0.055%. The 1% given by tukkek is right for about 43 million places. The first figure, 0.0000001%, is about four times the chance at a single place. The odds are therefore small, and the calculation was sound, but a sound is not a row of coins: neighboring values are alike.
- **Result, patterns without a meaning:** UTF-32's mark is 15 ones and then 17 zeros. That is a place where the sound stays high and then stays low. The same with 8 to 24 ones is found 52 to 256 times each, and 15 ones 64 times. Of the 36 orders of the stretches in JPG's mark, 7 are found, and JPG is one of them. A pure tone of 10 waves a second, which holds nothing, gives 599 UTF-32 marks in a minute.
- **Result, other soundtracks:** cut at the same share of ones, 12 of 37 (two of which have the same recording) hold UTF-32 marks, 12 icon marks, 1 a JPG mark, and 18 any of them. Five have more UTF-32 marks for their length than LOCK. With one bit for each sample, 36 of 37 soundtracks, LOCK included, hold a long mark.
- **Result, places:** one bit covers 100 samples, about three bytes of each program, so a file's first four bytes cannot appear as 32 bits. Without any loss, at one byte to a bit, the method also gives none of the true marks. 30 of the 80 marks lie in Doom 3's [[lock-sound#the-table-of-letters|table of letters]], whose rows return every 448 bytes, 19 in its color cube and wheel, and 12 near its icon and mouse pointers. The icon mark lies in the table of letters and the JPG mark in the color cube. No mark lies at a file of its own kind.
- **Result, likeness of the portions:** the ten pictures show how evenly the bytes are spread along each extracted file. Every file runs from its mark to the end of LOCK. The portions are therefore the same data with different beginnings: all bits agree. The last 17.5 minutes are in all ten. Ten portions that begin at random places look equally alike (0.589 on average, 0.601 for the ten).
- **What was right:** on March 19, 2024, tukkek wrote that the Hearthstone picture is an icon embedded in the game's program files and that other pictures in the sound could be icons at several sizes. Doom 3's icon is there at 16, 32 and 48 pixels, and Hearthstone's at nine sizes. noxxy had suggested a program file on February 10, 2024.
- **Failed checks:** noise with LOCK's mixture of tones was expected to hold UTF-32 marks and held none in 20 tries. LOCK has more than its shuffled stretches give, because its tables and pictures repeat. Ten marks lie within 16 bytes of the beginning of a picture in `DOOM3.exe`, where shifted places give 0.4 on average and at most 7. This passed the criterion set beforehand, although none is of the right kind: eight are UTF-32 marks at mouse pointers, small pictures of black and white areas.
- **Could not see:** files stored in another way; the program with which tukkek changed the rate, which explains the five marks that did not return. The other cut-offs that tukkek tried are not recorded.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/lock-fingerprints/`

::image analysis/lock-fingerprints/portions.png | Above: the ten portions as posted, each stretched to the full width. Below: the same ten at their places in LOCK. They are one curve. Drawing by this project

::evidence analysis/lock-fingerprints/reproduce.txt | the steps, compared with the archive
::evidence analysis/lock-fingerprints/compare.txt | the odds and all counts
::evidence analysis/lock-fingerprints/real_places.txt | the marks beside the true files in the two programs
::evidence checks/lock-sound/lock_marks.py | counts the marks from the video alone

### Is Doom 3's program under Hearthstone's icon at 2:10 in LOCK?
Yes. With Hearthstone's program subtracted, the piece fits `DOOM3.exe` best at exactly the calculated byte.

**Question:** of 40 pieces of [[lock-sound|LOCK's left side]], 11 did not fit Doom 3's program at the calculated place. Ten are zeros or lie in pictures with like rows. Why does the piece at 2:10 fail?

- **Date:** December 25, 2026. **Status:** run once. The criterion was written first.
- **Inputs:** LOCK's left channel; `Hearthstone.exe` build 9166; `DOOM3.exe` 1.3.1.
- **Method:** Hearthstone's bytes were laid out as a wave at their known clock, fitted with 81 delays of 8 samples, and subtracted. The rest was compared with every byte of `DOOM3.exe`. Mark: within 3 bytes of the calculated place.
- **Run:** `python3 -B analysis/lock-sound-page/second/under_icon.py LOCK.f32 Hearthstone.exe DOOM3.exe`
- **Result:** byte 5,643,966, the calculated one, at 0.27; elsewhere at most 0.13. Before the subtraction it scored 0.10 and was missed.
- **Controls:** with Hearthstone's bytes from a wrong place the piece is missed at 0.11, and with bytes not reversed at 0.09.
- **All 40 pieces:** 29 are found as heard, and 30 after the subtraction. Of the other ten, eight are zeros, one lies in the cube (6:50) and one in the wheel (7:30).
- **Could not see:** whether a third sound remains.
- **Raw results:** `CHECKS.txt` and `under_icon.txt` in the same folder

### Where does Doom 3's program end in LOCK?
The program stops at about 27:22.6, in the middle of its code. The other sound of the left channel goes on for another 1.3 seconds. The end of the video therefore does not cut it off.

**Question:** is `DOOM3.exe` heard in [[lock|LOCK]] until the sound ends?

- **Date:** December 24, 2026. **Status:** run once. No criterion was set beforehand.
- **Inputs:** the left channel of LOCK, in the player's MP4, whose sound this project converted from the held file, from 1,494 seconds on, and `DOOM3.exe`, version 1.3.1.
- **Method:** the bytes are laid out as a wave at the calculated time, 2.64 seconds and 32.697826 samples for each byte. In short windows the likeness at that place is compared with the likeness at wrong places. The last second is then compared with the whole program, forward and backward.
- **Run:** `python3 -B analysis/lock-page/doom_stop.py LOCK_VIDEO DOOM3.exe`, and `doom_end.py` in the same way
- **Result:** in windows of 0.3 seconds the likeness is 0.48 to 0.59 up to 1,642.4 seconds, 0.39 around 1,642.55, and at most 0.18 from 1,642.7 on. Wrong places reach 0.21 in most windows and 0.47 at most.
- **Another place of the program:** not found. The last second reaches 0.14 anywhere in the program; a second from 1,640 on reaches 0.52, at the calculated place.
- **Bytes played:** about 2,407,400 of 5,836,800, exact to about 200. The stop lies near byte 3,429,400, in the program's code, about 23,500 bytes before that section ends.
- **End of the sound:** 1,643.85 seconds, abruptly and at full loudness. The video lasts 1,644.74.
- **What goes on:** Hearthstone's program alone, backward, to the end of the sound (`hearthstone_stop.py`, added afterward). Its likeness rises from 0.54 at 1,641 seconds to 0.75 at 1,642.8, where nothing covers it anymore; wrong places reach 0.13. A first run with a margin of 0.02 seconds had not found it. The place moves by up to 0.054 seconds, probably because the build used, 9554, is not exactly the one heard.
- **Could not see:** why the program stops there, and whether another part of it goes on at a different speed.
- **Raw results:** `doom_end.txt` and `doom_stop.txt` in `analysis/lock-page/`

### Is the sound beneath the voice in LOCK another held sound at another speed?
No match was found in LOCK, in its two programs or in the searched part of the other held sounds, at any speed from one eighth to eight times. The right side is not a loop of 0.740 seconds, as first reported, but a steady row of waves that is switched on and off at an even beat.

**Question:** [[test-log-files#what-lies-beneath-the-voice-in-lock|another sound lies beneath the voice]] in [[lock-sound|LOCK]]. It had been searched for at normal speed only. Is it LOCK's own sound or another held sound, played faster, slower or backward?

- **Date:** December 24, 2026. **Status:** run once. The criteria were written first; 22 changes are listed with their reasons.
- **Inputs:** the held copy of LOCK; `Hearthstone.exe` build 9166 and `DOOM3.exe` 1.3.1 in whole; 261 of the 262 different soundtracks of the short first-channel clips; the first hour of 41 single videos; the first 15 minutes of 309 other files.
- **Method:** pieces of the pauses between the letters were laid on every place of each sound, at all speeds from 1/8 to 8, forward and backward. The best hits were measured again on all four pauses. A match needs 0.7 in two pauses at places that fit together. Control: the same pieces with their tones shifted at random.
- **Run:** the scripts in `analysis/lock-under-speed/`: round, lines, pulses, tone, snap, gate, blocks, gsm_repeat, describe, loss, planted, clips, search, summary, figure.

| Best likeness in two pauses | Right | Control | Left | Control |
| --- | --- | --- | --- | --- |
| LOCK, without the break | 0.63 | 0.63 | 0.49 | 0.47 |
| The two programs | 0.55 | 0.36 | 0.48 | 0.49 |
| Short first-channel clips | 0.56 | 0.61 | 0.45 | 0.44 |
| 41 single videos | 0.62 | 0.63 | 0.49 | 0.47 |
| 309 other files | 0.63 | not run | 0.51 | not run |

- **Result, the source:** no match. Of the hits kept, none had two pauses at places that fit together.
- **Known cases:** LOCK with the break left in finds itself at 0.97 and 0.99. LOCK's sound from 14 seconds earlier finds `Hearthstone.exe` at 0.95 to 0.97.
- **Result, the right side:** one and the same pulse returns after 11,563 or 12,389 samples, which is 14 or 15 waves of 825.9 samples (58.1 Hz). Taken from three pauses, it foretells the fourth at 0.96 to 0.97; the loop reached 0.83 to 0.90. Some pulses have one wave more at the start, others at the end, as expected if an even beat cuts them out of a row that runs on.
- **Result, the beat:** 11,811 to 11,821 samples, if the beat is exactly even. LOCK's own blocks on the right last 11,815.4. The agreement was noticed before it was tested; the chance is about 1 in 80.
- **Second check:** `coordinator_check.py`, separate code, fits one tone to all four pauses together. The best period is 825.95 samples, and the tone keeps its place from the first pause to the last within 0.03 of a wave. The best beat for the loudness is 11,817 samples, but all values from 11,803 to 11,831 fit nearly as well. The steady waves are therefore proven, and the even beat is very likely.
- **Not LOCK's blocks:** in 5,271 blocks of LOCK's own right side no pulse returns after either of the two gaps.
- **Result, the left side:** a rhythm of 385.7 Hz in all four pauses, where LOCK's own is 375.
- **Failed:** of 20 known pieces hidden on each side under the same voice, as a check of the search, 15 were found, 75% where 80% was asked. The search was mended with the help of these same pieces, before the real sounds were searched.
- **Could not see:** the later parts of the long files; one of the MOTH videos, which could not be read; sources on the right played more than about five times faster; sounds with long silences; the sound under the letters themselves.
- **Raw results:** `CHECKS.txt`, `summary.txt`, `planted_left.txt`, `planted_right.txt` and the other `.txt` files in the same folder

::image analysis/lock-under-speed/pulses.png | Above: beneath the voice the pulses are 0.2409 or 0.2581 seconds apart. Middle: LOCK's own right side repeats every 0.2462 seconds. Below: the 13 whole pulses laid on one another; they differ mainly by a wave at either end

### What lies beneath the voice in LOCK?
Another sound, on both sides, whose source is not known. It is neither silence nor the background of the voice clips. The clips are laid end to end and very likely replace an equal length of LOCK's own sound.

**Question:** in [[lock-sound|LOCK]] a voice spells L, O, C, K from 26.2 to 33.9 seconds. Are the pauses silent, do they hold the clips' own background, or something else?

- **Date:** December 24, 2026. **Status:** run once, step by step. The loop was measured again by the lead with separate code.
- **Inputs:** the held copy of LOCK (Opus); ♐100453, which reads the whole alphabet; the first clip of each of the 36 characters in the original series; `Hearthstone.exe` build 9166 and `DOOM3.exe` 1.3.1; 45 long videos.
- **Method:** the four clips were laid into LOCK's own sound at 30 other places, with their own pauses, with digital silence and with faint noise, and compressed again. The pauses were then compared.
- **Run:** the scripts in `analysis/lock-under-voice/`, in the order place, coding, levels, same, look, loop, held, held_control, rate, detail, lowered, edges, rest, figure.

| Loudness in the pauses, decibels | Left, 300 to 700 Hz | Right, 20 to 100 Hz |
| --- | --- | --- |
| LOCK, three pauses | −21 | −11 to −12 |
| The clips' own pauses, loudest of 30 | −75 | −84 |
| Digital silence, loudest of 30 | −145 | −139 |
| LOCK's own sound before the break | −13 | −13 |

- **Corrected since:** the right side is [[test-log-files#is-the-sound-beneath-the-voice-in-lock-another-held-sound-at-another-speed|not a loop but a switched tone]]; three of its switchings take about 0.740 seconds. The source was also searched for at other speeds, without a match.
- **Result, the pauses:** a further sound. On the right it is a loop of 35,516 samples, or 0.740 seconds, which runs through all four clips without a new start and explains 0.88 of the power there. On the left no loop was found.
- **Result, the letters:** they fit the known clips at 0.92 to 0.94, and the best other character at 0.62 to 0.71. Their speed agrees within 0.0004, and each clip begins within 3 milliseconds of the end of the one before.
- **Result, the length:** the break lasts 7.680 seconds, and the program on the left moves on by 0.149 seconds more, together 7.829. The four clips last 7.830.
- **Checked apart:** `lead_check.py` compared all pauses at every repeat length from 15,000 to 60,000 samples. On the right the best is 35,512 to 35,520, at 0.86. The best length unrelated to it was to stay under 0.6. The highest was 0.63, at 53,280, which is one and a half loops and had not been left out beforehand. On the left nothing exceeds 0.20.
- **Rivals:** a louder background in another copy of the clips would start afresh with each clip; on the right it does not. LOCK's own left sound, only made quieter, would have been found down to about 20 decibels under its usual level.
- **No match:** the sound was not found in LOCK, in the two programs or in the 45 videos at normal speed: 0.45 at best, 0.7 needed.
- **Failed checks:** the first mark for "the same recording", 0.80 between 700 and 1,600 Hz, was missed by LOCK and also by clips spliced in on purpose, because the loud voice is cut off at the top. It was replaced after the results had been seen. The last clip would end 0.156 seconds after the end of the break, where 0.06 was allowed.
- **Could not see:** the source at another speed; the sound under the letters themselves; LOCK's own right side, if more than about 10 decibels quieter; whether the right side jumps as the left does.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

::image analysis/lock-under-voice/beneath-the-letters.png | Orange: LOCK. Blue: the same clips alone. In the pauses LOCK is 20 to 40 decibels louder. Upright lines: the start of each clip and the end of the break

### Was the voice in LOCK cut into the finished sound?
This is very likely. Both sides stop together at 26.2 seconds and return at about 33.9, with another sound beneath the letters. How the two sides were cut is not known.

**Question:** [[test-log-files#what-happens-to-hearthstones-icon-in-lock-while-the-voice-speaks|the program on the left]] is not heard while the voice speaks. Does the right side of [[lock-sound|LOCK's sound]] break off too, and does it jump by the same 0.149 seconds?

- **Date:** December 24, 2026. **Status:** run once. The predictions about the jump were written first; the edges were measured after the break had been seen.
- **Inputs:** `viewer/mp4/one-offs/lock.mp4`, this project's conversion of the held copy.
- **Method:** the right side repeats itself every 0.246 seconds. The break is where it stops doing so. On the left it is where the loudness falls.
- **Run:** `right_jump.py`, `beats.py`, `pauses.py` and `edges.py` in `analysis/lock-voice-jump/`

| | Left | Right |
| --- | --- | --- |
| Break begins | 26.20 to 26.22 s | 26.215 s |
| Break ends | about 33.88 s | between 33.78 and 33.97 s |
| Loudness between the letters | 7 to 10 dB lower | unchanged |
| Likeness to one repeat later | not measured | falls from 1.00 to about 0.27 |

- **Result:** the sound of both sides is replaced for 7.7 seconds. After the break the program on the left has moved on by almost the same time, 0.149 seconds more. The voice's clip therefore covers a stretch of the program and does not push it apart.
- **Rival:** the voice could have been laid over a sound that continues. The repeats on the right would then return in the pauses between the letters. They do not.
- **Failed:** whether the right side jumps by 0.149 seconds. Only two changes of its pieces come before the voice, and the beat drifts too much: five control cuts without a voice missed by 7 to 79 milliseconds.
- **Could not see:** what the sound beneath the letters is ([[test-log-files#what-lies-beneath-the-voice-in-lock|examined later]]). On the right it lies below 300 Hz, on the left mostly from 300 to 700 Hz.
- **Raw results:** the `.txt` files in the same folder

### What happens to Hearthstone's icon in LOCK while the voice speaks?
It is not heard from about 0:26 to 0:34, and after this gap the program is 223 bytes, or 0.149 seconds, further on than before it.

**Question:** why are the top rows of the icon in [[lock-sound|LOCK's left channel]] shifted sideways?

- **Date:** December 24, 2026. **Status:** run once.
- **Inputs:** LOCK's left channel; the icon as the game's program stores it.
- **Method:** each row of 0.68 seconds was laid on the icon at every delay from −400 to +700 bytes.
- **Run:** `shift.py` in `analysis/lock-sound-page/walk/`
- **Result:** above the voice the rows fit at 223 bytes, below it at 0. An earlier figure was 224 bytes, exactly 56 pixels. Read 224 bytes late, the colors above the voice disagree with the icon (−0.53); 223 bytes late they agree (0.72).
- **During the voice:** no delay fits, not even in the pauses between the letters, where another, quieter sound remains.
- **Rival:** the program could be present but too quiet to be found under the voice.
- **Could not see:** what the quieter sound is, and whether the right channel jumps too.
- **Raw results:** `shift.txt` in the same folder

### How much of a file survives being played as sound and compressed?
Enough to recognize the file, too little to restore it. Slowing protects the bytes from strong compression, but at a high rate of data even a file at full speed remains recognizable.

**Question:** what do slowing and compression each do to the bytes of a file played as sound?

- **Date:** December 24, 2026. **Status:** run once, with one encoder (Opus). No criterion was set beforehand. It is not YouTube's own process.
- **Inputs:** bytes of a program, and random bytes, each opened as one-byte sound at 48,000 values a second.
- **Method:** the sound was slowed with the method of libsoxr, compressed at 189 kbit/s (the rate of [[lock|LOCK]]'s copy) and at 96, and read again at its clock.
- **Run:** `slow_or_fast.py` in `analysis/lock-sound-page/walk/`

| Program bytes a second | Not compressed: likeness, usual error of 255 | 189 kbit/s | 96 kbit/s |
| --- | --- | --- | --- |
| 48,000 (not slowed) | 1.000, 0 | 0.90, 21 | 0.67, 37 |
| 24,000 | 0.98, 8 | 0.97, 12 | 0.88, 22 |
| 6,000 | 0.98, 8 | 0.98, 10 | 0.97, 13 |
| 1,500 (LOCK's left side) | 0.98, 8 | 0.98, 12 | 0.98, 12 |

- **Result:** in a slowed sound most of the error comes from the slowing itself, which rounds off the sharpest steps between bytes. Only 7% of the bytes return exactly.
- **Control:** random bytes behave in the same way, with errors larger by up to 3.
- **Could not see:** the effect of YouTube's own encoder, and of other methods of slowing.
- **Raw results:** `slow_or_fast.txt` in the same folder

### Which file is the Hearthstone icon in LOCK's sound?

The icon is part of the game's own program, `Hearthstone.exe`, very likely in the version of May or June 2015. The program plays backward through the whole of LOCK, underneath Doom 3's.

**Question:** which published file holds the nine icons in [[lock|LOCK]]'s left channel?

- **Date:** December 23, 2026. **Status:** Found, and confirmed by a second program. Criteria were written first. Three additions are dated in `CHECKS.txt`.
- **Inputs:** LOCK's left channel, builds of `Hearthstone.exe` from 2013 to August 2015, three installers and a launcher. Addresses and hashes are in `sources.txt`. The files were never run and are not kept.
- **Method:** each program was laid along the sound, backward at 32 samples a byte, from the place of its own largest icon. Each slice of 4,096 bytes was then sought up to 400 bytes to either side.
- **Run:** the scripts in `analysis/lock-ico/`. The commands are at the top of each.
- **Result:** in builds 8834 and 9166, 586 of the 598 slices found are at the expected place (98%, mark 90%). In the builds before and after, 29% and 32% are.
- **Second check:** `lead_find.py` does not use the icon. It sought 20 pieces of LOCK's sound in the whole program, forward and backward. In build 9166 all 20 lie backward on one line, exact to the byte, with a likeness of 0.16 to 0.92. In builds 8416 and 9554 they stray by up to 512 and 1,024 bytes.
- **Worked example:** `analysis/lock-page/worked_example.py` calculates from the icon alone that the piece from 929 to 933 s should begin at byte 9,836,951. That is its best place in the whole program, with 0.88. The best elsewhere is 0.21.
- **The icon:** the program holds the same nine sizes, uncompressed and in the same order. They fit better than the iPhone picture at every size, with 0.66 of its error (mark 0.8). This needs Doom 3's program to be fitted too; without it the figure is 0.92.
- **Control:** with its bytes shuffled in pieces of 16, the program matches nowhere.
- **Failed:** the upside-down icon scored 0.61 at 256 pixels, where under a third of the real score was expected. The control with an unrelated picture was not run.
- **The right channel:** build 9166 opened as telephone sound scored 0.16 (mark 0.5), so it is not that file.
- **Could not see:** which of the two builds it is, since they differ only outside the part in LOCK. Another game made with the same engine version and the same icon was not tested.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Can LOCK's Hearthstone icon be read in color? <span id="can-locks-hearthstone-icon-be-read-in-colour"></span>

LOCK's sound holds the icon of the game Hearthstone, which had been drawn only in gray and seemed to be a negative. Reading all four bytes of each pixel gives the icon in its colors, at nine sizes, and shows that it is not a negative.

**Question:** are the colors of the icon in [[lock|LOCK]]'s sound, at how many sizes, and is it stored as a negative?

- **Date:** December 23, 2026. **Status:** Settled.
- **Inputs:** the copy of LOCK held; the genuine icon of April 2015, for comparison and for the starting place only.
- **Method:** average the left channel over every 32 samples, which is one byte. Four bytes make a pixel: see-through, red, green, blue, because the file runs backward. Each color is its height above the see-through byte. The places of the smaller sizes are calculated from the layout of an icon file.
- **Run:** `python3 analysis/family-pages/read_lock_icon.py LOCK_VIDEO` draws all nine pictures. The tests are `lock_colour_icon.py`, `lock_colour_sizes.py`, `lock_small_sizes.py` and `lock_negative.py`.
- **Result, color:** in rows 70 to 144, red, green and blue match those of the real icon at 0.87, 0.86 and 0.91.
- **Result, sizes:** 256, 192, 128, 96, 64, 48, 32, 24 and 16 pixels. Each has its best match at the calculated place, and the last ends at 370.78 s.
- **Result, negative:** bytes as they are match at 0.87, bytes turned over at 0.06.
- **Second check:** the lead read the program and confirmed that it uses nothing of the real icon except the start, 1.218 s.
- **Failed check:** the see-through byte should have been the highest of the four in 90% of pixels. It is in 66%.
- **Could not see:** why the top rows are shifted by [[test-log-files#what-happens-to-hearthstones-icon-in-lock-while-the-voice-speaks|just under 56 pixels]], or which file it was.
- **Raw results:** the `lock_*.txt` files in `analysis/family-pages/`

### Where do LOCK's cube, ball and star come from?

LOCK's sound contains small pictures of a cube, a ball and a star. This test looked for their source. All three belong to the game Doom 3, and the whole left channel is that game's program file played backward as sound.

**Question:** which files are the [[audio-composites#the-other-pictures-in-lock|cube, ball and star in LOCK]]?

- **Date:** December 23, 2026. **Status:** Criteria written first. The filter was changed once, and the whole-file test was repeated after a memory failure. The main result was checked by a second method.
- **Inputs:** this project's copy of LOCK, left channel; 70 files from id Software's public Doom 3 source; two programs from Doom 3's official 1.3.1 patch, never run; 478 unrelated pictures and shapes. Addresses and hashes are in `sources.txt`. The files are not kept in the project.
- **Method:** work out how bytes became sound, using the Hearthstone icon. Then search all of LOCK for each file's bytes, played backward. Shuffled bytes give the luck. Last, cut the whole program into slices and see whether they fall in order.
- **Run:** the scripts in `analysis/lock-icons/`. The commands are at the top of each.
- **Result, pictures:** the cube is `ccrgb.bmp` (0.668, shuffled 0.029) and the ball `cchsb.bmp` (0.686, shuffled 0.024), from Doom 3's color picker. The star is its icon, `doom.ico`. All three stars start when the program file says they should: 4:30.7, 5:17.7 and 9:03.0.
- **Result, program:** 52 of the 64 slices that should be in LOCK were found unaided on one line (81%, mark 80%). None of the 105 that should be outside fell on it. Doom 3's server program got 16 of 61. So the left channel is `DOOM3.exe` 1.3.1, played backward. It can be heard from between 1:00 and 1:36 on, and about 41% of the file is played. *Later result:* [[test-log-files#where-does-doom-3s-program-end-in-lock|it stops 1.3 seconds before the sound ends]].
- **Second check:** `lead_check.py` learns nothing from the sound. It only takes off slow changes. Of 40 stretches of 20,000 bytes, 33 have their best match in all of LOCK within a second of the predicted place, most at 0.3 to 0.8. Two of the seven others fall before the program can be heard. The server program: 0 of 8. A first run of this check was stopped because it assumed 44,100 samples a second, where LOCK has 48,000.
- **Since then, the beginning:** the last 138,322 bytes of `DOOM3.exe` are all zero, so the program is silent until 96.87 s, and not merely too faint to hear. Two of the seven stretches that were not found consist of these zeros. The left channel, examined without the program, changes at 96.83 s, in steps of 0.13 s. Script: `analysis/lock-page/worked_example.py`, results beside it.
- **Since then, the kind of stretch:** 26 of the 33 stretches found lie wholly outside the part of the program that stores its pictures. Almost all of them are tables and data; only the one at 27:01 is mainly code.
- **Failed:** the picture score used for the Hearthstone icon. Cube 0.156 (best unrelated 0.097), ball 0.037 (0.044), star 0.468 (0.373), all under the mark. It is poor on smooth pictures.
- **Also found:** playing backward explains why the pictures are mirrored. The gradient falls where the program holds mostly tables of numbers.
- **Could not see:** versions 1.1 and 1.3, which could not be opened. Why the Hearthstone icon seemed to be a negative: [[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|explained since]].
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Do pieces of LOCK's sound lie where they should in both programs?
Yes, in 38 of 40 pieces for `Hearthstone.exe` and 29 of 40 for `DOOM3.exe`, when the whole of each program is searched.

**Question:** [[lock-sound|LOCK's left channel]] was identified as two programs played backward. If so, any piece of it should fit best at one calculated byte of each program, among all bytes.

- **Date:** December 24, 2026. **Status:** run once. The times of the pieces were fixed beforehand.
- **Inputs:** the left channel of LOCK; `Hearthstone.exe` build 9166 and `DOOM3.exe` 1.3.1, read as data.
- **Method:** 40 pieces of 4 seconds, one every 40 seconds from 0:50, were compared with every place of each program, reversed and not reversed. A piece counts as found if its best place is within 3 bytes of the calculated one.
- **Run:** `python3 -B analysis/lock-page/places.py LOCK.f32 Hearthstone.exe DOOM3.exe`. The first lines of the script tell how to make the first file.
- **Result, Hearthstone:** 38 of 40, each within one byte. The two misses, at 2:10 and 2:50, lie inside the large icon, where neighboring rows are alike.
- **Result, Doom 3:** 29 of 40. Eight misses are pieces of the program that consist of zeros to 85% or more, two lie among its pictures, and one, at 2:10, [[test-log-files#is-doom-3s-program-under-hearthstones-icon-at-210-in-lock|was covered by Hearthstone's icon]].
- **Right channel:** the repeat was measured at ten places. Forty repeats on, eight of the ten still show the same pattern, which gives 11,815.4 samples to about 0.02.
- **Could not see:** which build of Hearthstone was used. The builds of May and June 2015 do not differ in the part heard.
- **Raw results:** `places.txt`, `places_zeros.txt` and `places.png` in `analysis/lock-page/`

### Is Unity's player in LOCK's left side?
The body of the program is in the sound, as mnat stated. The player of the game engine Unity, version 4.6.5f1, played backward at 1,500 bytes a second, predicts 457 of 465 blocks of LOCK's left side. Whether other versions would fit as well was not tested.

**Question:** mnat states that the left side of [[lock|LOCK]] plays the file `player_win.exe` of Unity 4.6.5f1 backward from 372 to 1,643 seconds ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `lock_left_is_doom3_unity_and_hearthstone`, published on December 25, 2026). This project had not held the file. Does it fit?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** LOCK; the player from the publisher's installer, with the checksum that mnat gives; the launcher of *Command & Conquer 3* as another program. The files were read as bytes and not run.
- **Method:** each byte is taken as a height, the row is reversed, and both sounds are cut to 200 to 740 Hz. One minute from the middle of the stretch was sought in the whole program. From the place found, all other blocks of 4,096 bytes were predicted. A block counts if its [[words#term-match-correlation-or-likeness|likeness]] exceeds that of 999 in 1,000 wrong places.
- **Run:** `lock20.py` in `analysis/mnat-round20/`

| Compared with LOCK | Blocks that fit |
| --- | --- |
| Unity's player, backward, left side | 457 of 465, middle likeness 0.66 |
| The same, right side | 1 of 465 |
| Played forward | 8 of 369 |
| 0.1% too fast | 14 of 465 |
| The launcher of *Command & Conquer 3* | 0 of 270 |

- **Result:** the minute has one place in the program (0.78, 47 times the usual value). It puts byte 11,236,452 at the start of the video; mnat calculated 11,236,451.
- **What follows for the game:** [[lock-sound|LOCK's sound]] also holds the icon of *Hearthstone*, whose program is this player under another name. The stretch tested here lies outside the icon. It names the engine and its version, and does not decide between games made with it.
- **Failed checks:** moved by one byte, under 5% of the blocks were to fit. One byte early gives 5.6%, and one byte late 52%, with the opposite sign. In this range of pitch neighboring bytes are alike. The place is therefore certain to about one byte.
- **Could not see:** other versions of the player, which are not held (mnat: at most 259 of 442 blocks for nine others); the second program, Doom 3, which is not held in the version mnat names.
- **Raw results:** `CHECKS.txt` and `lock20.txt` in the same folder

### Are both programs in LOCK's left side when they are tested together?
Both programs were found together, `DOOM3.exe` in 50 of 50 passages and `Hearthstone.exe` in 80 of 80. The test does not make either of them proven under this project's rule, because earlier tests had already used the whole sound for `Hearthstone.exe` and all but 1.9 seconds for `DOOM3.exe`.

**Question:** does [[lock-sound|LOCK's left side]] hold `Hearthstone.exe` and `DOOM3.exe` when both are tested jointly? An earlier test, which took each program alone, [[lock-sound#random-passages|missed its two criteria]].

- **Date:** December 26, 2026. **Status:** run once on LOCK. The criteria were set from made mixtures and written down before the passages were opened. Two changes made during the mixtures, a lower data rate and a repaired endless loop, are dated in `CHECKS.txt`.
- **Inputs:** LOCK's left side; `Hearthstone.exe` builds 9166, 8834, 8416, 9554 and 7234; `DOOM3.exe` 1.3.1; the plain player of Unity 4.6.5f1; for the controls `DOOM3Ded.exe`, two versions of Doom 3's `gamex86.dll`, `CNC3.exe`, `node.exe`, `jfxwebkit.dll`, `Qt5Core.dll` and `Qt5Gui.dll`. The files were read as bytes and not run.
- **Passages left by earlier tests:** none for `Hearthstone.exe`, whose 602 slices had been compared end to end. For `DOOM3.exe` 1.9 seconds had never been used. A further 104.4 seconds had only entered one average over the whole sound and had never been scored by themselves. From these 106.3 seconds, with a margin of 0.25 seconds around every earlier use, 80 passages of one second were taken, and used for both programs.
- **Method:** each passage, from 100 to 730 Hz, was modeled as the sum of both programs' bytes at the places and speeds fixed by earlier work, slowed as measured before. Only the two loudnesses and a shift of up to 0.6 byte were fitted. The gain is the share of the variation explained by both programs less the share explained by one alone. A passage counts as found if the gain at the calculated place exceeds that at 200 wrong places of the same file and at 40 places in each of six or seven other programs. A passage is eligible if the bytes alone predict at least 5% of the power for the program tested.
- **Run:** `coverage.py`, `levels.py`, `mix.py`, `controls.py` and `real.py` in `analysis/lock-joint/`
- **Made mixtures:** three pairs of other programs, mixed at the same loudness, slowed and coded in Opus at 179 to 184 kilobits a second (LOCK: 189). The right file was found in 224 of 224 eligible passages. Wrong places, files not reversed, other versions and other programs were found in 5 of 1,920. The criterion was then set at 90% of the eligible passages, and at most 5% or two passages for each control.

| Tested in LOCK | Doom 3, given Hearthstone | Hearthstone, given Doom 3 |
| --- | --- | --- |
| The program at its calculated place | 50 of 50 | 80 of 80 |
| Middle gain in explained variation | 0.37 | 0.75 |
| The program 150,000 bytes off | 0 of 49 | 0 of 79 |
| The program not reversed | 0 of 80 | 0 of 80 |
| Seven other programs together | 1 of 453 | 2 of 479 |
| Build 8834 (May 2015) | | 80 of 80 |
| Unity's plain player 4.6.5f1 | | 74 of 80 |
| Builds 8416, 9554 and 7234 | | 20, 25 and 10 of 80 |

- **Result:** all criteria were met. In the eligible passages the two programs together explain 77 to 98% of the variation, with a middle value of 95% in the 50 passages and 91% in the 80. The 30 passages not eligible for Doom 3 are those in which its bytes change little or not at all; 10 of them were found as well.
- **Which version:** builds 8834 and 9166 hold the same bytes in the whole part played. Unity's player also exceeds 90%, because after 371 seconds it differs from build 9166 in only 60 bytes. The two are separated by the icons alone: in the six passages before 371 seconds Hearthstone was found six times and the player never. In 28 passages between 101 and 371 seconds, all used by earlier tests, Hearthstone was found 28 times and the player twice, and Hearthstone's gain was the higher in 27, with a tie just after the last icon. Older and newer builds have the same icons and were found there 28 times as well.
- **Earlier misses:** the share of 12 to 31% that other builds had reached in the earlier test agrees with the 10 to 25 of 80 found here, and comes from parts that the builds share.
- **Could not see:** other versions of `DOOM3.exe`, which are not held; a weak third sound; whether the result holds on data never used, apart from one passage of Doom 3 at 96.87 seconds, which was found. The places and speeds came from the same sound, for Hearthstone's icon from a stretch that includes six of the passages. The mixtures were compressed once, whereas LOCK may have been compressed more often.
- **Raw results:** `CHECKS.txt`, `coverage.txt`, and `summary.txt` in `controls/` and `lock/`

::evidence analysis/lock-joint/CHECKS.txt | criteria, changes and results
::evidence analysis/lock-joint/lock/summary.txt | every candidate in LOCK

### Which file is LOCK's right channel?

LOCK's left channel is a program file, so the right one may be a file too. This test compared it with 2,748 files played as telephone sound (GSM), none of which matched. The method usually finds a file that is known to be there, so if the right channel is a file, it is probably not one of these.

**Question:** the left channel is `DOOM3.exe`. Which file is the [[audio-composites#the-right-channel|right channel]]?

- **Date:** December 23, 2026. **Status:** No file found. The criteria were written first. The list of changes was corrected once after a first look, and all files were compared again.
- **Inputs:** LOCK's right channel, and 2,748 files from Doom 3's official patches and demo and from other free programs. Addresses and hashes are in `sources.txt`. The files are not kept.
- **Method:** libsndfile repeats the last valid block when a 33-byte GSM frame does not start with 0xD. The blocks at which the sound changes are therefore a fingerprint of the file. They were compared with each file at every place, at all 33 offsets, in both directions.
- **Run:** the scripts in `analysis/lock-right/`. The commands are at the top of each.
- **Result:** the best file scores 0.27. The criterion was 0.5, and shuffled files give 0.11 to 0.14. `DOOM3.exe` scores 0.12.
- **Check of the method:** of five known stretches of `DOOM3.exe`, four were found in the right place at 0.73 to 0.98, and one was missed at 0.32.
- **Kind of file:** 1.9% of its frames are valid. The middle value is 2.2% for programs and 6.4% for zip files.
- **Correction:** there are 123 changes in the 6,541 blocks from 0:34 on. The earlier figure, 141 in about 5,300, was rougher.
- **Failed:** reading the file's bytes from the sound, and telling whether it runs forward or backward. The controls did as well as LOCK.
- **Could not see:** files under about 72 KB, very repetitive data, other formats with 160-sample blocks, and a Hearthstone program from 2015 ([[test-log-files#which-file-is-the-hearthstone-icon-in-locks-sound|tried since]]).
- **The Hearthstone icon:** it is present at 256, 192, 128, 96 and 64 pixels, with the gaps of a Windows icon. Four smaller sizes were [[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|found later]], which makes nine. A second program, `lead_check.py`, compared LOCK's own 256-pixel copy, reduced, with the sound at every byte within three seconds of the calculated places. The best matches were 0, 0, 4 and 0 bytes away, at 0.24 to 0.36. The next best places gave 0.21 to 0.34, so the exact places are the evidence, not the height of the scores.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Is LOCK's right channel another file of the Hearthstone folder?

LOCK's left channel holds the program of the game Hearthstone, so the right one might be another file from the same folder. The files of that folder large enough to test, and several of the publisher's other programs, were compared with it, and none matches.

**Question:** which file is [[lock|LOCK]]'s right channel, if it came from the same folder as `Hearthstone.exe`?

- **Date:** December 23, 2026. **Status:** No file found. The criteria were written first and not changed.
- **Inputs:** LOCK's right channel, and 146 files (2.05 GB): the programs, libraries, data files, tables and packages of builds 8834 and 9166, rebuilt from the publisher's update server; launchers, installers and Battle.net's update agent, 2013 to 2016; Doom 3's programs and libraries again. Addresses and hashes are in `sources.txt`. The files were never run and are not kept.
- **Method:** as in [[test-log-files#which-file-is-locks-right-channel|the first search]]. The blocks at which the sound changes are compared with the 33-byte frames of the file that start with 1101, at every place, all 33 offsets, in both directions. A second form also leaves out frames equal to the last valid one.
- **Run:** the scripts in `analysis/lock-right2/`. The commands are at the top of each.
- **Result:** the best file scores 0.190 (`Assembly-CSharp-firstpass.dll`, build 8834). The criterion was 0.5, and shuffled files give 0.10 to 0.17. `Hearthstone.exe` scores 0.161, `battle.net.dll` 0.130, `DOOM3.exe` 0.119.
- **Check of the method:** 30 stretches of six known files were made into a sound like LOCK's and compressed. 28 were found at the exact byte, at 0.72 to 1.00. The two missed have 2 and 3 changes in their whole length, where LOCK has 147.
- **The format:** GSM inside a WAV file does not hold blocks (2.3% repeat, against 93.9% in raw GSM), and libsndfile refuses raw GSM in stereo. Only raw, one-channel GSM explains the held patterns by this route.
- **Not reached:** the comparison of the wave itself, which was to confirm a match.
- **Could not see:** `Battle.net.exe` and the Hearthstone launcher of mid-2015, which were not obtained; files under 72,000 bytes, such as `mainData` and the level files; the archives of other languages; two files mixed together.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Are forty season 15 videos LOCK's right channel at full speed?

Forty videos of season 15 have sounds that repeat in blocks of 160 samples, as LOCK's right channel does. This test asked whether they hold the same content, and found that they share the method only.

**Question:** two season 15 sounds repeat in blocks of 160 samples, as [[audio-composites#the-right-channel|LOCK's right channel]] does. Do they hold the same blocks in the same order?

- **Date:** December 23, 2026. **Status:** Run once. Criteria were written first. One extra test, of single patterns, was added after the main result.
- **Inputs:** LOCK's right channel, 91 season 15 noises, and clip 318834. No list of the forty videos was found. They are taken to be the 26 with the sound of 621998 and the 14 with the sound of 781246, and every other noise was tested as well.
- **Method:** LOCK was brought to one value for each old sample, and its slow filter was undone. Each clip was cut into slices of 50 blocks. Each slice was sought anywhere in LOCK, forward and backward, and the slices that fall on one line were counted. For the forty, 1,099 speeds from 40 to 120 times were also tried.
- **Run:** the scripts in `analysis/wobble/`. The commands are at the top of each.
- **Result:** no match. At most 1 slice of 51 to 89 falls on the line, where the criterion was 80%. The median likeness is 0.26 to 0.31, where the criterion was 0.5. None of the other noises matches.
- **Control:** both sounds were slowed, filtered, laid in LOCK's right channel and compressed. All 70 and all 89 slices were found on the line, with a median likeness of 0.994.
- **Failed:** the test of single patterns. LOCK compared with itself backward passes it, so a match would have proved nothing.
- **Could not see:** the same file read from another starting byte, very short shared stretches, and four noises that are silent or hold one pattern throughout.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

## LOCUS and SLIM

### Do season 15's Unreal files come from the same Pong game as HULL's?
Very likely. The five files match five different files of one tutorial project, and one of them is the file played in HULL.

**Question:** do the other Unreal files played as sound come from the tutorial, or the project, behind [[hull|HULL]]?

- **Date:** December 25, 2026. **Status:** run once; the match of HULL and ♐150399 was checked with a second program. HULL and ♐150399 play one file: very likely, because the criterion that was passed was set after a first one had not been met. All five files from one project: very likely.
- **Inputs:** five noises of [[season-15-files|season 15]]; HULL's first piece; the tutorial's 25 files; 22 other projects of pong and breakout games; 5,336 different name tables of public Unreal files.
- **Method:** the lengths and heights of the names in each noise were laid on the name table of each file, in order. HULL's bytes were turned into the number format of each noise and laid on every place.
- **Run:** `nametable.py`, `ownnames.py`, `hull_in.py`, `hull_place.py`, `hull_more.py`, `index_in.py`, `bytes.py`, `others.py` and `second_check.py` in `analysis/pong-others/`

| Noise | Best of 5,336 name tables, all from the tutorial | Score | Best outside pong and breakout projects |
| --- | --- | --- | --- |
| ♐809259 | the ball, `BP_Ball` | 0.801 | 0.542 |
| ♐150399 | the left paddle, `BP_Paddle_L` | 0.803 | 0.661 |
| ♐176309 | the border, `BP_HorizontalBoundry` | 0.851 | 0.822 |
| ♐990284 | the screen display, `BP_PongHUD` | 0.774 | 0.631 |
| ♐719594 | the level for one player, `P1_Main` | 0.699 | 0.493 |

- **Result, own name:** ♐176309 holds the tutorial's misspelled `BP_HorizontalBoundry` in three places. No public name of the same length and none of 2,000 other orders of its letters fits better at any of them.
- **Result, HULL:** its boxes stand in ♐150399 at one distance over 20,700 bytes (middle likeness 0.879, next distance 0.051). Its search index of 615 letters stands before them, at the required place (0.950, next place 0.341).
- **Second check:** one correlation over all boxes gives 0.787 at the same place, next 0.106, backward 0.057, and at most 0.115 in the two other noises tried. The index alone reached no clear result in this check.
- **Controls:** the best of 60 other Blueprints of 4.7 has 7.3% of its rows at one distance in ♐150399, the tutorial's own left paddle 4.0%, HULL 37.4%. Where HULL and the tutorial differ, ♐150399 is nearer to HULL in 13 of 13 boxes.
- **Not from this project, or undecided:** HOLDOUT (0 to 0.9% on ♐150399 and ♐809259), LOCK's right side (0.209, 0.5 required), the second file of BRILL 49999 (4.26, 6.9 required; undecided). The files in ⊕BELT and ⊕RATE were saved by later versions.
- **Public copy:** none found. 44 more public repositories with 2,598 packages do not hold "LPaddle".
- **Rival:** several people's projects after one tutorial. Not excluded for the five as a group. It does not explain the equal bytes of HULL and ♐150399.
- **Failed:** the first mark for HULL (37.4% of rows, 60% required); own names in four of five noises; the second piece of HULL (0.41, 0.7 required; [[test-log-files#are-both-pieces-of-hulls-sound-from-the-file-of-150399|a later test]], made for cut-off bytes, finds it at the same place).
- **Changed after looking:** sizes and lengths of names had been seen before the criteria were set, and the marks passed for HULL were set after the first lead. A first conclusion, that HULL holds another saving of the file, was withdrawn: its index had been read wrongly.
- **Could not see:** small letters in ♐150399, whose number format hides them; Bitbucket and Software Heritage; the author.
- **Raw results:** `CHECKS.txt`, `sources.txt`, `repos.tsv` and the `.txt` files in the same folder

### What does HULL's second piece say?
Texts of the engine only, as far as it can be read.

**Question:** the second piece of [[hull|HULL's]] sound was read only in part. Does it hold words chosen by the author?

- **Date:** December 25, 2026. **Status:** run once, in three forms.
- **Inputs:** HULL's sound from the MP4 and the WebM copy; a public list of English words, and names from public packages of the engine.
- **Method:** the one-sided least squares of mnat, which treats a cut-off height only as a limit. It was set on the first copy of a known sentence and tested on the second.
- **Run:** `hull2.py`, `hull2cal.py`, `hull2w.py`, `hull2runs.py`, `hull2words.py` and `hull_index.py` in `analysis/mnat-round4/`
- **Result:** the engine's sentence on disabled nodes stands at 0:18.28 and 0:18.50, and the tooltip of the construction script at 0:19.4 and 0:19.8.
- **Controls:** 30 words forward and 6 backward; of six letters or more, 22 and 0.
- **Failed:** the mark for single letters, in all three forms; the word control, where 3 backward words were allowed.
- **Weak:** 615 characters of two bytes appear to be numbers, "true" and "false". They fit at 75.4%, where 95% was required.
- **Could not see:** 0:12.1 to 0:15.9, where two pieces are added together.
- **Raw results:** the `hull2*.txt` files and `hull_index.txt`

### Are both pieces of HULL's sound from the file of ♐150399?
Very likely. Each part of the second piece, sought by itself, lies at the same place in that file, and both pieces are present from 12.1 to 15.9 seconds.

**Question:** the first piece of [[hull|HULL]] is the file that is also played in [[season-15-files|♐150399]]. Is the second?

- **Date:** December 25, 2026. **Status:** run once, and the first test repeated with a second program.
- **Inputs:** HULL's WebM copy, left channel; the noises of season 15.
- **Method:** the pattern of high and low bytes was laid on every place of the noise. The criteria were written first. The place was known from an earlier test that had not met its criterion (0.41, where 0.7 was required).
- **Run:** `second_piece.py`, `overlap.py` and `second_check.py` in `analysis/hull-page/v2/`
- **Result:** likeness 0.597 at one place, 0.132 at the next. Each of four quarters gives the same place. In the overlap, read at the ticks of each piece, the best place is the expected one (0.336, next 0.227; and 0.417, next 0.154).
- **Second program:** it uses only the loudness in windows of six bytes and leaves the speed free. It gives 0.618 against 0.131, the known speed (1,829.4 bytes a second) and the same place for each of three thirds.
- **Control:** backward, and in the four other noises of season 15, the parts do not agree on a place. The first piece gives its known place.
- **Rival:** another saved version of the same Blueprint with the same end would give the same result.
- **Failed checks:** none.
- **Could not see:** single bytes of the second piece. The overlap was not repeated with a second program.
- **Raw results:** `CHECKS.txt`, `second_piece.txt`, `overlap.txt` and `second_check.txt` in `analysis/hull-page/v2/`

### Which project is HULL's Blueprint from?
Very likely a game of Pong built after a public video tutorial of March 2015. [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|A later test]] found the same file in ♐150399 of season 15. The tutorial's own project holds all the boxes read in HULL, but not the name "LPaddle Speed". The file itself was not found.

**Question:** which public project or tutorial is the Blueprint in [[hull|HULL]] from?

- **Date:** December 25, 2026. **Status:** run once; the numbers were checked with a second program.
- **Inputs:** HULL's first piece, 22,079 bytes; the project of ["How to Make Pong In UE4"](https://www.youtube.com/playlist?list=PLSfh6YsA0Lhu8r5xVSp5pnMziDkdt-vrW), 25 files of version 4.7; 22 other public projects; about 24,000 files held from earlier tests, most of them only their first 90 kB. The addresses are in `sources.txt`.
- **Method:** files were read as bytes and never run. HULL's bytes were laid on every place of each file. Its boxes were compared by the distances and lengths of their texts. The typed numbers were tested by one rule: a limit N and a position N − 1.
- **Run:** `score.py`, `boxes.py`, `typed_numbers.py`, `typed_control.py`, `names.py` and `coordinator_check.py` in `analysis/hull-source/`
- **Result, boxes:** all 13 whole boxes are in the tutorial's left paddle and in its right paddle, 12 in its enemy paddle. The best of 200 files outside the tutorial has 3, and 184 have none.
- **Result, numbers:** N = 1500 fits best of 8,999 (0.89, next 1.24). Of 3,836 Blueprints read, only the tutorial's three paddles and an exact copy of them hold −1499, 1499, −1500 and 1500.
- **Second check of the numbers:** by plain distance, without a model of the errors, 1400 (1.09), 2400 (1.10) and 1500 (1.13) fit about equally well. The numbers agree with the tutorial, but do not single it out. The boxes carry the result.
- **Result, same file:** no. The best score is 23.2%, where 60% was required. A known file with HULL's errors scores 100%, and the best of 535 other Blueprints of 4.7 has 5.2%.
- **Result, name:** no file read holds "LPaddle Speed". The tutorial has "AI Paddle Speed".
- **Result, HOLDOUT:** its noises agree with none of the 25 files (0 to 6%).
- **Rival:** an older project from which both descend. The project of a Pong game of September 2014 can no longer be fetched.
- **Changed after looking:** two limits for reading box names and lengths were widened; before that 11 of 12 boxes agreed. The tutorial's numbers had been seen before their test was set.
- **Could not see:** the second piece; the lines between the boxes; the later parts of large files held only in part. Only 3 of the 200 files outside the tutorial are of version 4.7.
- **Raw results:** `CHECKS.txt`, `boxes.tsv`, `boxes_left_paddle.txt`, `typed_numbers.txt`, `typed_control.txt`, `coordinator_check.txt` and the `scores_*.tsv` files

### How wide is the small picture in RAPID's bar?
Rows 0 to 22 of [[rapid|RAPID]]'s bar very likely are lines of a color picture 148 pixels wide, with three columns of equal width. 74 is not supported. The rows give 568 of its first 3,700 pixels (15.4%): a white ground with pale, flat or evenly shaded areas and a few lines of small colored marks. It is not a table of colors. What it shows is unknown.

**Question:** how wide is the small picture in the first rows of the bar, and is it a picture, a table of colors or something else?

- **Date:** December 25, 2026. **Status:** run once. The first criteria were written before measuring. The two tests that carry the answer were added after the numbers had been read, so they are not blind; `CHECKS.txt` names every addition.
- **Inputs:** the 250,000 shades of [[rapid|RAPID]] without the repeated first frame (`viewer/composites/one-offs/rapid.rgb`), rows 0 to 22, columns 0 to 75. The step of 55 numbers between rows is mnat's (December 25, 2026) and was confirmed here earlier.
- **Method:** the step of 55 was found from rows one apart, so the width was read only from rows two or more apart: at a line length L, rows d apart lie over each other at 55 × d modulo L. Every L from 77 to 1,600 numbers was scored. Then two other traces were used. In flat colored areas the numbers go high, low, low, which shows in which column a pixel begins. The places where white meets color show the columns of the picture.
- **Run:** `python -B analysis/small-picture-leads/rapid_width.py`, then `rapid_phase.py`, `rapid_borders.py`, `rapid_source.py`, `figures.py` in the same folder, each without arguments, from the project folder
- **Result, step:** with the mean of every row taken off, 55 gives a likeness of 0.53. 99% of random orders of the rows stay under 0.32 at their best move.
- **Result, pixels:** in 6 of 6 rows with a flat tint the pixels begin one column earlier than in the row before, as whole pixels of three numbers do (chance 1 in 243). The distance between rows is therefore a multiple of 3, plus 1. The 499 numbers assumed by mnat fit; 500 does not. A line filled up to a multiple of four numbers would shift the pixels and is not seen.
- **Result, columns:** left and right borders return every 148 or 149 numbers (12 pairs, 12.0 deviations above chance; 99% of random starts stay under 6.8). That is about 49.5 pixels.
- **Result, width:** with 499 numbers from row to row a line has 444 numbers or a whole part of them. The rows that lie over each other at 444 agree by 10.7 levels more than others (99% of random places 8.7). The additional rows that would lie over each other at 222 do not agree (-4.6). By the criterion written beforehand this decides for 148 pixels and against 74. Three columns of 49.33 pixels fill 148; 74 pixels hold one and a half.
- **Result, kind:** numbers three places apart in a row are the most alike (mean difference 9.2 levels; 12.3 at one place and 13.0 at two). Shaded areas change by 2 to 4 levels a pixel. Neighboring lines agree. A table of colors has none of these.
- **Result, source:** the 12 rows with 25 or more numbers that are not white were looked for in 798 files held here (911 million numbers), in both color orders. No row comes closer than 9.5 levels (root mean square), and reversed rows do as well (9.7). The picture was therefore not found, number for number, in another video or on the community wiki. All 10 planted rows were found, at 0.8 to 0.9.
- **Control:** 40 pictures reduced to 74 to 200 pixels were cut in the same way. The first method named the right width in 8. In 60 made pictures with columns, the borders named the line in 2 and a part or multiple of it in 24. The borders therefore show the columns, not the line.
- **Rival:** a line of 144 numbers (48 pixels) scored highest in the first method (1,289; 99% of luck 810; 444 was 67th). No two borders lie 144 apart, so it is refused. A line of 447 numbers (149 pixels) fits the columns as well, if the rows are 502 numbers apart. Only the 499 of the upright background decides for 148.
- **Failed checks:** the first method had to name 30 of 40 planted widths and named 8. A first test of where pixels begin had only 4 usable rows.
- **Could not see:** the order of red and blue, the left edge of the lines, and rows 23 to 419, in which no step stands out from random orders except weakly in three of 18 stretches. A source picture of another size.
- **Raw results:** `CHECKS.txt`, `rapid_*.txt`, `rapid-bar.png`, `rapid-bar-148-wide.png` and `rapid-bar-74-wide.png` in `analysis/small-picture-leads/`

### Do rows 46 to 91 of RAPID's bar continue the color picture?
Rows 46 to 91 of [[rapid|RAPID]]'s bar do not continue the color picture of rows 0 to 22 as numbers for red, green and blue. They show no pixels of three numbers. The sign that had suggested such pixels came from a white column at the end of the rows. No step from row to row was found, and no pixel could be put in place.

**Question:** what is the step from row to row in rows 46 to 91 of the bar, and do they continue the picture 148 pixels wide?

- **Date:** December 25, 2026. **Status:** run once. Criteria written before measuring, but after the numbers of these rows had been printed and drawn. The planted gray pictures were added after the second test, before the third.
- **Inputs:** the 250,000 shades of RAPID without the repeated first frame (`viewer/composites/one-offs/rapid.rgb`), rows 46 to 91, columns 0 to 76; rows 0 to 22 as the known case.
- **Method:** first, the earlier test for the column at which a pixel begins was repeated without the white column. Second, numbers one to nine apart in a row were compared: with three numbers a pixel, those three and six apart are more alike than their neighbors. Third, all pairs of rows up to 12 apart were laid over each other for every step, with 444 numbers to a line and then with every length from 77 to 600.
- **Run:** `python -B analysis/woven-and-bar/rapid_edge.py`, then `rapid_step.py` and `rapid_stretches.py`, each without arguments, from the project folder
- **Result, the shared column:** an earlier test had 13 rows in which the start of a pixel could be seen, 12 of them at the same column. The cut ended in column 75, which is white (250 or more) in 37 of the 46 rows. Without it 2 rows are left, and they disagree.
- **Result, color pixels:** numbers three apart are no more alike than expected from their neighbors (0.002; 99% point 0.023). In rows 0 to 22 the figure is 0.328. The mean difference grows evenly from 8.8 levels one place apart to 16.9 nine places apart, as in a list with one number for each pixel.
- **Result, step:** at 444 numbers to a line the best step is 294 (3.57), below 99% of random orders of the rows (3.99). Over all lengths the best is 4.50, against 4.77. Rows directly below each other are not alike either (-2.21; 99% of orders 2.16).
- **Control:** a white column set beside the same rows read backward gives the same false start in 8 of 9 rows, and beside rows in random order in 245 of 248. The test for color pixels recognized 55 of 60 planted color pictures 148 pixels wide and none of the same 60 in gray. In rows 0 to 22 the third test names the known step of 55 first (3.88; 99% of orders 3.77).
- **Failed checks:** the third test is weak. It named the step of 11 of 60 planted color pictures, 5 of them beyond luck, and of 34 of 60 gray ones. That no step was found therefore says little.
- **Seen by the way, no claim:** in stretches of 23 rows, a faint preference for three numbers returns in rows 276 to 344 (0.043 to 0.051, 1% points above 0). It is an eighth to a sixth of that in rows 0 to 22 and was not tested further.
- **Could not see:** the picture itself in another form, for example its brightness alone, or color stored in three separate parts. Rows 23 to 45 show no color pixels either, but only 13 of them change at all.
- **Raw results:** `CHECKS.txt`, `rapid_edge.txt`, `rapid_step.txt`, `rapid_stretches.txt` and `rapid-rows-46-91.png` in `analysis/woven-and-bar/`

### Were this project's tests against mnat's findings fair?
In five cases mnat was right, or right in the main point. In nine this project was right. Three are undecided, and in one neither figure holds.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s pattern in [[upright|UPRIGHT]] had been called wrong here because of an unsuitable test. Were the other tests by which this project contradicted mnat fair?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written before each run; later additions are named in `CHECKS.txt`.
- **Inputs:** mnat's repository, commit 61aed88, and the videos named below, in two copies where two are held.
- **Method:** a test counts as fair if it had enough data, a planted case was found, no winner stood at the limit of its range, and it measured what mnat measured. Where one of these failed, a new test was run.
- **Run:** the programs in `analysis/mnat-round13/`; `commands.txt` has the commands in order
- **mnat right, [[clean|CLEAN]]:** beside "hours" 20 to 22 of 40 neighboring digits differ by one, by this project's own reading. Random orders give 10, and as many in 22 of 100,000 at most. mnat counted 23. The excess was seen while the test was planned.
- **mnat right, seven characters:** [[test-log-files#do-seven-short-recordings-change-the-pause-before-nils-tweets|a test of its own]].
- **mnat right, [[point|POINT]]:** 5,819 is the number of places and 5,804 that of the known clips. The colors of 5,819 clips are exactly 506 × 506, the largest square within the calculated full list of 256,512.
- **mnat right, [[lock|LOCK]]:** its colors have a mirror line. Red with mirrored blue gives 0.344, green with blue 0.357, green with red 0.370. The highest of 1,000 controls is 0.347, 0.351 and 0.357. Each color mirrors itself as well, and most of the likeness lies in shapes over 12 pixels.
- **mnat partly right, [[rapid|RAPID]]:** the step of 55 between the lines goes on weakly in rows 22 to 45. Of 5,000 orders of the rows 0.1 to 0.2% do as well. It is the 11th to 13th best move there. The best, 64, stood at the limit of this project's range. A wider range names no single step.
- **This project right, [[neo|NEO]]:** no pulse of about 2 seconds stands in the difference of the channels (2.9 at most, limit 11.0). The older test could not have shown one. The new one finds a change of loudness of 10% in 40 of 40 cases, of 5% in none.
- **This project right, [[form|FORM]]:** a plain clock of 11,025 a second gives no mirror at 5,512.5 Hz (2.4 at most), FORM has one (12.9 to 108.6). FORM 0 and 1 are not one cycle: their colors agree at 0.40 and 0.10, no better than any two neighboring rows.
- **This project right, knocks of season 12:** they never passed the gap in the voice. Knocks put through it lie above every real one on both sides. mnat's 18.5 to 39.2 decibels are reproduced and are the plain fall from low to high pitch.
- **This project right, [[depth|DEPTH]]:** no sharp cut at 506 Hz. The level falls by 11 to 13 decibels there, in a voice cut at 506 Hz by 58 to 60.
- **This project right, season 15:** ♐150399, ♐719594 and ♐990284 have the rows of 68 bytes of Unreal files, in 22, 7 and 11 pieces in a row at a likeness of 0.80 to 0.96.
- **This project right, others:** no loop of 80 frames in [[lanyard|LANYARD]]; a loop that makes up 40% of the picture would be found. BRING and DIAGONAL have one channel and rest at full height. DIAGONAL's sound ends at 210.0 to 210.1 seconds. The held REVI has no note of its writing program.
- **Neither, [[zufcho|ZUFCHO]]:** 35 to 40% of the phrase was cut off, by planted voices. This project had said 25%, because compression rounds the flat tops; mnat says 75%.
- **Undecided, [[broad|BROAD]]:** mnat's tones are measured correctly. All of them suit both explanations, music and rows of bytes. The second needs no free number.
- **Undecided, speech in RAPID:** [[test-log-sound#would-speech-in-rapids-first-52-seconds-be-found|a test of its own]].
- **Undecided, seasons:** [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|the width of 100]]. It does not show in the videos as posted.
- **Not tested again:** [[breadth|BREADTH]]'s single enlargement (chosen on even rows and tested on odd ones, so fair) and [[cfo|CFO]]'s size (mnat's 438 counts repeated frames).
- **Failed checks:** LOCK's red with blue was beaten by one control of 1,000, none was allowed. Filtered knocks were recognized in 24 of 33 cases, 30 were asked. BROAD had none of the five deciding tones asked. In DEPTH overtones above 600 Hz could not be shown (0.07 and 0.04; 0.3 was asked, and a control voice reached only 0.21). ♐176309, accepted by both sides, has 3 pieces where 5 were asked, and two GSM noises have 12 and 6, at a likeness of only 0.25 and 0.31.
- **Seen by the way:** NEO's difference of the channels has a rhythm of 7.83 seconds in both halves (27.2 and 12.8, limits 10.5 and 11.0). The sum of the channels lacks it. It was not looked for.
- **Could not see:** a pulse in NEO's restored sound, for which no plant was made; a loop in LANYARD under 40%.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Does mnat's program undo GOLDEN's stretch better?
mnat's program for undoing a stretch is not better than this project's way on GOLDEN, where it fails. Its useful part is that it finds the length of the pieces by itself.

**Question:** does [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s program `src/verify/stretch.rs` undo a stretch made of short pieces, as in [[golden|GOLDEN]], better than this project's way?

- **Date:** December 25, 2026. **Status:** run twice. The first planted cases were unfair to mnat's program: their pieces were too long or their joins faded. Nine fair ones were added.
- **Inputs:** two parts of 60 seconds from the YouTube copy of GOLDEN that play one passage 6,361.361 seconds apart; planted cases from held steps, tones and the voice of ZUFCHO. mnat's repository, commit 61aed88, called unchanged through `stretch-main.rs`.
- **Method:** both programs restore the same sounds. The result is compared with the original in half seconds, where 1 is identical. mnat's program finds the length of the pieces by itself, among 20 to 100 milliseconds, and assumes one distance for all. This project's way must be told the length and searches the place of every piece.
- **Run:** `stretch_side.py` and `stretch_fair.py` in `analysis/mnat-round15/`
- **Result, abrupt joins at equal distances:** mnat's program finds the length within 0.3 samples in six of nine cases, all with tones or voice, and restores 0.34 to 0.98. This project's way, told the length, restores 1.0 in all nine.
- **Result, searched places:** mnat's program restores none (at most 0.20). This project's way reaches 0.11 to 1.0 in the nine planted cases of this kind.
- **Result, GOLDEN:** mnat's program finds no overlap in one part and gives a wrong length in the other (896.5 samples, near the limit of its range, against 1,615.8). This project's way gives two restored playings with a likeness of 0.997. The two are as alike before (0.999), so this shows only that nothing was damaged.
- **Failed checks:** the first planted cases (see Status). No measure shows whether GOLDEN's restored sound is right.
- **Could not see:** mnat's other programs were not compared in this round.
- **Raw results:** `CHECKS.txt`, `stretch_side.txt` and `stretch_fair.txt`

### Do the entries of mnat's list marked worth testing hold?
Of 38 entries 14 were settled or tested: seven hold, five were checked in part, one had been answered before and one states nothing about a video. The other 24 are left. They concern details or could not be tested fairly.

**Question:** which of the 38 entries of [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s list with the state "worth testing, not done" hold?

- **Date:** December 25, 2026. **Status:** run once; the test of sounds against pictures three times.
- **Inputs:** mnat's repository, commit 61aed88, by the list in `analysis/mnat-round11/inventory.tsv` as changed by round 14; the WebM and MP4 copies of CREM; the videos of the series ⊕BROTHER and ⊕BELT; the lists of points of MOTH and DIAGONAL; 121 different soundtracks and the frame colors of 318 videos.
- **Run:** `small_facts.py`, `sound_picture.py`, `solids2.py` and `inventory_changes.py` in `analysis/mnat-round15/`; the other tests have entries of their own
- **Result, [[crem|CREM]]:** no byte lies outside the container's elements in either copy, so nothing is attached to the file. 100 added bytes were found in a control. mnat reports the same for a third copy that is not held here. Confirmed.
- **Result, [[sn-brother|⊕BROTHER]] 55 and [[belt|⊕BELT]] 24:** their bars end at 99.97 and 81.63 seconds, but the sound runs on to 179.99 and 370.45 seconds. All sounds of these series are that long (180.0 and 370.45). The long end is sound of a fixed length. Confirmed.
- **Result, [[moth|MOTH]] and [[diagonal|DIAGONAL]]:** MOTH's sheet is one level thick, tilted by 42.55°, and fills a slanted square to 0.998. DIAGONAL, pressed flat in any of 2,000 directions, fills one to 0.915 at most. MOTH is not DIAGONAL pressed flat. Confirmed.
- **Result, [[fond|FOND]] in [[fend|FEND]]:** eight pieces of FOND's rebuilt surface agree with FEND by 0.007, unrelated shapes by up to 0.211. Nine of ten known cases (0.206 to 0.443) lie above every unrelated shape. No shared piece with a radius of 50 levels was found. mnat had called this inconclusive, leaning no.
- **Result, sounds that follow another video's picture:** undecided. mnat found none among 487 sounds. The test here found only 7 of 40 planted links and cannot confirm this.
- **Failed checks:** the first two runs of the test of sounds were void or unfair (1 and 0 of 40 planted links found). The first control for CREM's MP4 failed and was corrected.
- **Not tested:** the CT scan in SQEN, which needs human readers; the patch in HARVEST, which concerns only mnat's own mask; the ciphers, since no keys are searched for; and the remaining entries, listed by `inventory_changes.py`.
- **Raw results:** `CHECKS.txt`, `small_facts.txt`, `sound_picture.txt`, `solids2.txt` and `inventory-changes.tsv`

### Do the entries of mnat's list that nobody had looked at hold?
Two hold, one does not hold as stated, one is explained in part, one was not reproduced, and one had been answered here before. The entry also records how the rest of the list was judged.

**Question:** 117 of the 718 entries in the repository that mnat published on December 25, 2026, had not been looked at here. Which of them tell something new, and are they right?

- **Date:** December 25, 2026. **Status:** run once; the test of CRIMP was repeated after a wrong rule for "sound". The criteria were written before each run.
- **Inputs:** `inventory.tsv` of the eleventh round, the YouTube copies of the videos named below, and the lists and saved pages of this project
- **Run:** `hull_jump.py`, `crimp_lit.py`, `limit_pulses.py`, `limit_comb.py`, `brine_ends.py` and `titles.py` in `analysis/mnat-round14/`; the verdicts are in `inventory-changes.tsv` there
- **[[crimp|CRIMP]], confirmed:** pictures appear only while there is sound. In the WebM all 861 frames that are not black lie inside the six stretches of sound, in the MP4 843 of 857. The other 14 lie at most 0.27 seconds before one.
- **Titles, confirmed:** no list held here names a video STOVE, ROAR, REDUCE, SLIM 4 or SINK (1,573 files searched). RECAP was a viewer's video about the mystery, on a YouTube page saved on August 26, 2016.
- **[[hull|HULL]], not confirmed as stated:** picture and sound do not change together at 12.0 seconds. The picture changes at 11.90 seconds, the second piece of sound begins at 12.15. About a quarter of all moments lie as near to a change of this size.
- **[[brine|BRINE]], explained in part:** the 10 thousandths of a second that mnat misses at some ends are missing in YouTube's MP4 of all 16 videos, which play for 179.990 seconds. It is a property of all the copies and not of single videos.
- **[[limit|LIMIT]], not reproduced:** no regular row of 87 pulses at about 19 a second was found. The tone near 387 Hz wavers without a steady beat. The strongest place reaches 5.7 on a scale where 87 planted pulses, 50% deep, give 12.8, and 25% deep 7.5. The place that mnat measured is not stated.
- **STEREO, answered here before:** ♐480501 is a piece of [[delock|DELOCK]] at 10.88 seconds, stretched 40 to 50 times. ♐119659 has exactly the sound of ♐382728, from 10.78 seconds ([[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|the test]]).
- **The other entries:** 15 were known here under another name, 32 cannot be tested with the files held, 19 are programs or pictures without a statement, and 38 were left for later, most of them on technical detail.
- **Failed checks:** the marks for HULL, LIMIT and BRINE. For CRIMP the first rule counted the short gaps inside a stretch as silence.
- **Raw results:** `CHECKS.txt` and the `.txt` files of the same names

### Do seven statements of mnat on tiles, borders and tones hold?
One is confirmed, one was answered by an earlier page, four hold in part and one stays undecided. Three tests failed a control and one did not meet its criterion.

**Question:** do seven statements of [mnat](https://github.com/MaheshNat/unfavorable-semicircle) hold that this project had not tested? They were chosen because each says whether something carries a meaning: a picture made of tiles, a bent picture, or tones and borders used as signals.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. Three follow-ups were added after a mark or a control had failed.
- **Inputs:** mnat's records at commit 61aed88, and the videos and soundtracks named in the table.
- **Method:** own programs. mnat's were read and not run. Each statement has a rival explanation or a control with made cases.
- **Run:** `node18.py`, `gen18.py`, `gen_more.py`, `snb18.py`, `tones18.py`, `hull18.py` and `ring18.py` in `analysis/mnat-round18/`

| Statement | Result |
| --- | --- |
| [[node|NODE]]'s parts stand in no regular grid without gaps | Confirmed. NODE is under the 95% line in both directions, and 40 of 40 made grids are found |
| They stand in no regular grid with gaps | In part. NODE is under the line, but only 31 of 40 made grids are found (36 asked) |
| [[gen|GEN]]'s border is no signal | In part. The criterion was not met: up to 1.58 of 255 levels are not explained by the color of the frame (1 allowed). They follow the inside of the frame at 0.85 to 0.98, and five other videos of the channel have borders like it |
| [[sn-brother|⊕BROTHER]]'s tone of 2,430 Hz is ten times half its clock | In part. No steady tone from 2,350 to 2,500 Hz stands 10 dB above its surroundings in any of 11 sounds (8.8 dB at most), and no multiples of 243 Hz were found. There is nothing to explain |
| Odd tones in SLIM, DIAGONAL and HULL, and a tone of 1,066 Hz in LOYAL, carry no message | In part. LOYAL has no tone at 1,066 Hz (0.2 dB). For the other three the control failed: 12 of 40 made signals were found (36 asked) |
| [[golden|GOLDEN]]'s bottom left panel is not a picture bent into a ring | Undecided. GOLDEN is under the line, but the test finds 13 of 40 bent pictures and 11 of 40 that are not bent |
| [[moth|MOTH]]'s 54 bursts are not all different | Answered before: its 54 videos with sound hold one recording |

- **HULL:** its tones above 13,000 Hz give three pulses of about 80 milliseconds and a pause of about 240, twice from 6.25 seconds, and a third time less evenly up to 8 seconds. [[hull|HULL]]'s sound is a known computer file, so equal records in it are the likely cause.
- **mnat's programs:** `methods.tsv` in the same folder lists 30 of their methods and where this project used each. Three had not been used on other data; a fourth, the jump at the end of a row, was left aside as weaker than the likeness of rows. The three were run here: [[test-log-sound#do-other-soundtracks-spell-a-word-in-regular-pulses-as-crimp-does|two]] [[test-log-files#do-other-soundtracks-hold-the-rows-of-a-picture|searches]] of the sounds and [[test-log-pictures#do-pictures-appear-when-sliding-frames-are-lined-up|one]] of the videos.
- **What remains:** `partly.tsv` lists every entry still open, and why. The three of high value (line 13 of CREM, the words of ZUFCHO, distorted speech in RAPID) cannot be settled with the files held. Of middle value and still possible here are speech under the knocks of season 12, a measure for LIMIT, the jump of a high layer in [[belt|⊕BELT]] and, with the program Blender, the lower layer of FEND. (All four were tested later on the same day: [[test-log-sound#is-anything-voice-like-left-when-the-knocks-of-season-12-are-removed|the knocks]], [[test-log-soundtracks#does-a-passage-of-limits-sound-16-return-and-can-paulstretch-be-told-apart|LIMIT]], [[test-log-soundtracks#does-a-high-layer-jump-where-belts-soundtracks-meet|⊕BELT]] and [[test-log-colours#what-is-the-lower-layer-in-fends-second-list|FEND]].) The rest is of low value, on hold, or needs files or the network.
- **Raw results:** `CHECKS.txt` and the `.txt` files with the names of the programs in the same folder

### Do seven more of mnat's entries hold?
Two are confirmed, two in part, one adds nothing to a page of this wiki, and two stay undecided. No voice and no readable message was found.

**Question:** seven entries of [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s list had been checked only in part or were open, and bear on words, speech, pictures or how something was made. Do they hold?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** mnat's repository, commit 61aed88, and the entries named in `analysis/mnat-round16/partly.tsv`; [[brother|BROTHER]] in its exact layout; [[jalvinsach|JALVINSACH]]'s two sounds, separated anew with this project's programs; 12 pieces of music and 8 other sounds.
- **Run:** `brother17.py` and `jalv_music.py` in `analysis/mnat-round17/`; four tests have entries of their own

| Entry | Result |
| --- | --- |
| No second voice in [[max-tend|MAX TEND]] | Confirmed, [[test-log-sound#is-there-a-second-voice-in-max-tend|down to a hundredth of the quiet sound]] |
| BROTHER's outlines were not made after its square had been pasted | Confirmed for two filters |
| No speech under the knocks of June 12, 2015 | [[test-log-sound#is-speech-under-the-knocks-of-season-12|Confirmed for the usual voice]]; another voice undecided in three of 33 sounds, and [[test-log-sound#is-anything-voice-like-left-when-the-knocks-of-season-12-are-removed|not found in them]] by a later test |
| [[form|FORM]]'s dots are no complete DotCode | Holds, since the pattern is cut off. [[test-log-pictures#what-are-the-dots-at-forms-right-edge|It is two layers]], one with a slanting line |
| A view of [[fond|FOND]] without brightness | The FOND page shows this view already; no test was run |
| [[limit|LIMIT]]'s returns are two runs of Paulstretch | [[test-log-soundtracks#do-two-paulstretch-runs-on-limits-own-sounds-give-its-returns|Undecided]]: the step of 2,048 samples fits, two of five measures do not |
| Are JALVINSACH's two sounds music? | Undecided |

- **BROTHER:** an outline filter run over the finished picture would draw the border of the pasted square. BROTHER has more light than the parallel lines on one of the four sides. Filled areas made from BROTHER's own lines, pasted and then outlined, have it on three or four sides in 40 of 40 cases with Sobel and in 40 of 40 with Find Edges. Outlined before the pasting, none of 80 has it on more than two. An earlier control with other pictures had reached 34 of 40.
- **JALVINSACH:** a rule from the steps of the scale and the beat was to separate known music from other sounds, all made as harsh as JALVINSACH's. It was right in only 4 of 9 and 6 of 11 cases, where 90% was asked. Four of the six sources of music stand on one scale (0.68 to 0.92 of 1, with five or more steps in use). Sounds A and B do not (0.09 to 0.18), but two old recordings of songs do not either (0.12 to 0.29).
- **Failed checks:** the rule for music; 8 other sounds in place of 12, since the rest were too short.
- **Could not see:** other outline filters and faint outlines in BROTHER; music with sliding pitches in JALVINSACH.
- **Raw results:** `CHECKS.txt`, `brother17.txt` and `jalv_music.txt` in the same folder

### Do mnat's entries that had been checked only in part hold?
Of the 150 entries, 42 statements had been closed by later tests and 58 were program files without a statement of their own. Of eight entries tested now, six are closed and two stay undecided.

**Question:** [[test-log-files#do-the-entries-of-mnats-list-that-nobody-had-looked-at-hold|the list of mnat's 718 entries]] held 150 marked "checked in part". What is still open in each, and do the most valuable ones hold?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; corrections are marked in `CHECKS.txt`.
- **Inputs:** the inventory of `analysis/mnat-round11/`; the titles of 227,361 saved files and rows; [[brother|BROTHER]] in its exact layout; the long [[brill-49999|BRILL 49999]]; the first 300 frames of 119 video files.
- **Tested in entries of their own:** [[test-log-files#are-readable-texts-of-the-library-heard-in-brill-49999|the texts in BRILL 49999]], [[test-log-soundtracks#what-does-rate-play-after-the-sound-of-brother-16|the three parts of ⊕RATE]] and [[test-log-pictures#does-a-long-video-hold-a-piece-of-another-ones-colours|the colors of long videos]].
- **Run:** `titles.py`, `brother16.py`, `tail.py`, `corner16.py` and `partly.py` in `analysis/mnat-round16/`
- **Result, titles:** no invisible or combining character stands in any title. Besides letters, digits and spaces there are only the signs ♐ and ⊕, the hyphen, the underscore, brackets and one period. The first letters of 52 word titles, in order of time, hold no English word of four letters or more. All 10 planted sentences were found.
- **Result, BROTHER's drawing:** its lines are not a separate gray layer. At equal density of pixels, its share of colored pixels is at least 0.8 of that in the rest of the picture in 5 or 6 of 6 classes. All 20 copies with a grayed drawing were noticed. mnat is confirmed.
- **Result, end of BRILL 49999:** the tone of 625 Hz in the last 8.7 seconds is confirmed. An exact loop is excluded: the sound resembles itself at no distance by more than 0.38, whereas copies elsewhere in this video reach 0.89 to 0.99. mnat's period of 0.725 seconds is not among the strongest.
- **Undecided, BROTHER's copied square:** an outline filter used after the copying would have drawn the border of the square. One of four sides lies slightly above the limit (0.222 against 0.208), and the control was noticed in 34 of 40 cases, where 36 were asked.
- **Undecided, corner of 4 × 4 pixels:** on black pictures it is one level brighter in the MP4 of CRIMP and REDLOC and not in their WebM. This speaks for compression, but three videos in both formats were asked.
- **Failed checks:** the calculated bytes of the library do not explain the last 8.7 seconds (0 of 11 pieces, and 1 of 22 shorter ones), so [[test-log-soundtracks#can-the-sound-of-brill-49999-be-put-back-in-order|the place of this stretch]] stays likely at most. The mark for the corner, four levels, was too high to see an effect of one level.
- **Could not see:** what 11 open entries ask, for which no source or method is known, and 14 that need records or programs that are not held. In 19 a part remains.
- **Raw results:** `CHECKS.txt`, `partly.tsv` with one row for each entry, `titles.txt`, `brother16.txt`, `tail.txt` and `corner16.txt` in the same folder

### Do mnat's remaining findings on sounds and signs hold?
Eight of the claims tested hold, and seven do not or are less exact than this project's figures.

**Question:** which of the claims by [mnat](https://github.com/MaheshNat/unfavorable-semicircle) that had stayed unchecked here are right?

- **Date:** December 25, 2026. **Status:** run once. All 50 links, 93 records of series and 29 pictures were compared with this wiki; the claims below were computed again.
- **Inputs:** the held copies of the videos named below.
- **Run:** `aes.py`, `clip61460.py`, `heights.py`, `heights2.py`, `form_dots.py`, `writer.py`, `lock_mirror.py`, `small.py` and `record_numbers.py` in `analysis/mnat-round2/links/`
- **Holds, BROAD:** the tables of the encryption method AES, calculated from the published standard, stand at 9:17.6 to 9:19.8. The likeness is 0.54 to 0.64, elsewhere at most 0.36. Four of five miss the criterion of 0.6. The distances between them agree with mnat's.
- **Holds, ♐61460:** the noise repeats every 384 stereo samples, and within this a cycle of 32 samples recurs with 7.0% of the power. Lengths that are no multiple of 32 reach 1.16%, random controls 1.58%.
- **Holds, heights:** the wave of WINGSET, LANYARD and HARVEST rests at the same five heights as that of SQEN: 0, ±0.48 and ±0.96. In LANYARD they have [[lanyard#five-beats|three different causes]].
- **Holds, others:** FORM's dots are no complete DotCode (97% of the places in the last 50 columns are filled, against 56%; **corrected on December 25, 2026:** this counted two layers together, and [[test-log-pictures#what-are-the-dots-at-forms-right-edge|only the black one]] is an on-or-off pattern. It is cut off at two edges, so the statement holds for another reason). COEF's steps are not letters (34% return to the tone before last, against 5% in English). ZUFCHO's left side has 95.4% of its power below 200 Hz.
- **Does not hold:** LOCK's colors are not mirror images of one another beyond their broad shapes (0.35 to 0.39 with themselves as well, and 0.03 without the broad shapes). BRING and DIAGONAL rest at full height, not at 0.71. REVI does not share FMI's writing program. ZUFCHO's phrase is cut off in 25% of its samples, not 75%. The numbers for POINT (5,819), for the end of DIAGONAL's sound (211 s; it is 210.02 s) and for CFO's size, which counts repeated frames, are replaced by those on this wiki. **Corrected on December 25, 2026:** LOCK's mirror line and POINT's 5,819 are right, and of ZUFCHO's phrase 35 to 40% was cut off ([[test-log-files#were-this-projects-tests-against-mnats-findings-fair|new test]]).
- **Failed checks:** a first measure for ♐61460 did not meet its criterion, since weak cycles can resemble each other too. A test that DUAL does not turn failed on its control, BREADTH.
- **Could not see:** claims that rest on files not held, such as the length of LOYAL's album and RETIO's record.
- **Raw results:** `links.tsv` for every record, `CHECKS.txt` and the `.txt` files in the same folder

### Which texts and numbers stand in HULL's Blueprint?
"LPaddle Speed" very likely stands in it, the name of a value that the author of the file chose, and two pairs of typed numbers that differ only by a minus sign.

**Question:** HULL's bytes were known only where an expected text could be laid over them. Can they be read directly, and what do they say?

- **Date:** December 25, 2026. **Status:** run once; the name was checked with a second program.
- **Inputs:** HULL's MP4 from the collection of 2023, first piece, 0:00.12 to 0:12.1. The WebM copy misses by 2.58 bytes where the MP4 misses by 0.55, and was left out.
- **Method:** after mnat (`src/verify/hull_ue4.rs`), written again in Python. The bytes are found by least squares between 0 and 255. Where the wave is cut off, only a value on the wrong side of the limit counts as an error. Texts were then listed without a list of words, by their stored length and end mark.
- **Run:** `hull_read.py`, `hull_strings.py`, `hull_ml.py`, `hull_numbers.py` and `coordinator_check.py` in `analysis/mnat-round2/methods/`
- **Result, exactness:** of 1,612 bytes in known texts of the engine, 57% are exact and 90.5% are within 1. The reading by likeness had 20% within 1.
- **Result, texts:** 64 were found. Backward there are none, and in random order at most 4.
- **Result, "LPaddle Speed":** "Paddle" fits best of 4,738 words of six letters (0.58, next 2.01) and "Speed" best of 3,804 words of five letters (0.58, next 3.25). Known texts have 0.84 on average. The first letter is L, M or N by the sound alone (0.58, 0.50 and 0.78).
- **Second check:** by plain distance the whole text misses by 0.63 bytes at this place, and by at least 11.37 at every other place of the piece.
- **Result, numbers:** two boxes that build a position hold about −1498 and 1498, at 0:04.31 and 0:10.48; the last digit is uncertain. Two boxes that compare numbers, at 0:07.13 and 0:07.76, hold a second pair, whose value could not be read. [[test-log-files#which-project-is-hulls-blueprint-from|A later test]] finds that all four fit −1499, 1499, −1500 and 1500, the numbers of a public tutorial. The pairs fit one number with and without a minus sign better than 99.9% and 99.3% of pairs of different numbers. Crossed pairs do not fit.
- **Failed checks:** 90% of the bytes had to be exact. The plain rounded reading of the name is "MPaddle!Sqdec", with five signs off by one.
- **Changed after looking:** the pairs of numbers had been seen before their test was set, so it is a check and not a blind find.
- **Could not see:** the second piece, from 0:15.9. Its low bytes are cut off, and the program did not find the sentence that is known to stand there.
- **Raw results:** the `.txt` files and `CHECKS.txt` in `analysis/mnat-round2/methods/`

### Do mnat's findings on files as sound hold?
Mostly yes. Five were confirmed with separate code, one was improved on, and two were refuted.

**Question:** which of the 64 findings on computer files, LOCK, BRINE, BROAD, HULL, season 15 and DEPTH that mnat published on December 25, 2026, are new to this project, and are they right?

- **Date:** December 25, 2026. **Status:** run once; two scripts were changed after a first run, as stated below.
- **Inputs:** LOCK, HULL, BRINE, 574016 and JALVINSACH as held; `DOOM3.exe` 1.3.1, `libcef.dll` and `Qt5WebKit.dll`; the noises of season 15.
- **Method:** each script in `analysis/mnat-repo/files/` states its mark and the rival explanation at the top.
- **Run:** the scripts in `analysis/mnat-repo/files/`, and `coordinator_check.py` there for 574016
- **Result, letters in LOCK:** calculated 1519.88 seconds, found 1519.87. Likeness 0.59, elsewhere at most 0.22, with the signs in another order 0.18.
- **Result, LOCK's right side:** silent from 1590.69 seconds, which is byte 213,251 of the missing file. Thirteen earlier silences [[test-log-files#is-the-silence-at-the-end-of-locks-right-channel-the-end-of-the-file|were found since]], so the file need not end there.
- **Result, 574016:** 1.28 levels from the first 900 frames of JALVINSACH; the whole video moved by one frame, 29.8. A second program gives 0.96 there and at least 52.9 at 299 other places.
- **Result, BRINE:** cleaner than the earlier clips in 8 of 8 places at 200 to 1,700 Hz, by 3.4 decibels in the middle. The opposite had been expected.
- **Result, ♐809259:** the name `FindInBlueprintManager` differs from the averaged sound by 5.1 of 255 levels, the best of 5,000 other orders of its letters by 7.6.
- **Result, HULL:** "Paddle" is first or second of 2,084 words, "Speed" 56th and 101st. [[test-log-files#which-texts-and-numbers-stand-in-hulls-blueprint|A later test]] with a finer reading confirms both.
- **Refuted:** the musical layer in BROAD, whose main tone is the byte rate divided by 360 (4,419.19 ÷ 360 = 12.2755 Hz), and the cut-off of DEPTH's recording at 506 Hz, since overtones reach about 1,500 Hz. A later test confirms that DEPTH has no sharp cut at 506 Hz, but could not show overtones above 600 Hz there, and does not exclude music in BROAD.
- **Failed checks:** in ♐809259 the first mark, over 1,000 places at a likeness of 0.9, was missed with 46. The averaging was written afterward. In BRINE the comparison with the earlier clips was added after the first run.
- **Could not see:** the record of 1922, the Unity player and the package Qt64-NG are not held.
- **Raw results:** the `.txt` files in the same folder, and `analysis/mnat-repo/files.tsv` for all 64 findings

### Is the silence at the end of LOCK's right channel the end of the file?
This is not shown. The channel falls silent 13 times before, once for 85 seconds, so the last silence of 54 seconds may also be a part of the file.

- **Question:** the right channel of [[lock-sound|LOCK]] is silent from 26:30.7. Does the missing file end there, at about 213,250 bytes?
- **Date:** December 25, 2026. **Status:** run once. No criterion was set beforehand.
- **Inputs:** the right channel of the held copy of LOCK (Opus); `DOOM3.exe` 1.3.1.
- **Method:** the greatest height in every tenth of a second was taken. A silence is a second or more under 0.001. The blocks of `analysis/lock-right/screen.py` were used as a second way. The valid GSM pieces of `DOOM3.exe` from three starting bytes were decoded with ffmpeg.
- **Run:** `python -B analysis/fresh-reader/lock_right_quiet.py FOLDER DOOM3.exe`
- **Result:** there are 13 silences between 292.2 and 1,503.0 seconds, 274 seconds in all, the longest from 391.5 to 476.8. The last begins at 1,591.2 by this measure. The loudness in the middle is −83.6 decibels in the earlier silences and −84.4 in the last.
- **Possible cause:** 2.7 to 2.8% of the valid pieces of `DOOM3.exe` decode to one unchanging height, which would be inaudible after the loss of very low tones. None decodes to silence itself. This is not shown for LOCK.
- **Consequence:** the file has about 213,000 bytes if it ends there, and more otherwise. Searches should not be limited to 210,000 to 213,300 bytes.
- **Could not see:** whether the last silence differs in kind. Before it the wave returns to zero from below, before the other 13 from above.
- **Raw results:** `analysis/fresh-reader/lock_right_quiet.txt`

### Do the silences of LOCK's right channel identify the file?
No file was found among 4,274. The test explains the 13 silences: each is one valid piece of the file that gives the lowest height GSM can reach, held until the next valid piece. The first and the last silence stand at true zero instead, so the file likely begins and ends there. It would then have about 213,000 to 220,000 bytes.

**Question:** the right side of [[lock-sound|LOCK]] falls [[lock-sound#silent-stretches|silent 13 times]] before its end. What in a file causes this, and do the places of the silences identify the file?

- **Date:** December 25, 2026. **Status:** run once, step by step. Criteria written first; later changes are dated in `CHECKS.txt`.
- **Inputs:** the right channel of the held copy of LOCK (Opus); 4,274 different files of 150,000 bytes and more, 8.9 billion bytes: Doom 3's patches and demo, `Hearthstone.exe`, Shotcut, Chromium libraries, Microsoft packages, Java, Unreal files, saved pages. None was run.
- **Method, cause:** all 256 constant bytes and several valid pieces were played through libsndfile and ffmpeg. The two slow filters in LOCK's sound were undone to read the height at which each silence stands.
- **Method, search:** for every place, 33 first bytes and both directions, each block is held, changed or silent. The score is the mean of two likenesses, for changes and for silences; 1 is a complete match. LOCK's whole list, its halves and its quarters were compared.
- **Run:** `sh analysis/lock-silences/run.sh WORK PYTHON DOOM3.exe HEARTHSTONE.exe LIST`. Written afterward; not run from start to finish.

| Decoder | Blocks equal to the one before | A run of bytes 00 |
| --- | --- | --- |
| libsndfile, raw GSM | 94.8% | holds the block before it, silent or not |
| libsndfile, GSM in WAV | 6.9% | silent after 32 blocks |
| ffmpeg, own decoder | 0.8% | silent after 16 blocks |
| ffmpeg with libgsm | leaves out invalid pieces | no output |

- **Result, cause:** only the first decoder holds blocks as LOCK does. There, `DOOM3.exe` has 424 silences. All begin and end with a valid piece. Of 75 long runs of zeros in it, 38 are silent and 37 hold a pattern. The length of a silence is therefore the distance between two valid pieces, not the length of a run of zeros.
- **Result, heights:** on a scale from −1 to 1 LOCK's 13 silences stand at −0.84 to −1.00, by 25 of 26 readings. The first silence, to 1.9 seconds, stands at −0.08 and the last at 0.01. In the files compared, 88.7% of the unchanging blocks lie at the lowest height, 10.5% at the highest and 0.8% near zero.
- **Result, size:** played forward, the file ends at 26:30.7 and has about 213,250 bytes. Played backward, it has about 213,000 bytes and up to 7,227 more, or more still if the sound was cut at its end. The direction is open.

| List | Best file | Best of the shifted lists | Mark |
| --- | --- | --- | --- |
| whole | 0.487 | 0.541 | 0.541 |
| halves | 0.557 | 0.556 | 0.606 |
| quarters | 0.636 | 0.616 | 0.666 |

- **The known programs:** `DOOM3.exe` reaches 0.341, `Hearthstone.exe` builds 8834 and 9166 0.381. By the changes alone, as in the earlier searches, the best of all files reaches 0.304; 0.5 was required.
- **Known cases:** 35 stretches of seven files were made into a sound like LOCK's. 30 had enough changes, and all 30 were found at the right byte, mostly above 0.9. Parts of 26,000 bytes were found in 25 of 25 cases.
- **Kind of file:** 14.2% of the stretches of Windows and Linux programs have as many changes and silences as LOCK, against 1.3% or less for packages, pictures, video, sound, text and Unreal files, and 5.5% for a mixed rest. Three times the next kind was required and 2.6 was reached, so the kind is not named.
- **The return every 3.2 seconds** (found by a search for joins): it does not come from the file. It continues while one block is held 738 times without a change. Three of four signs move when the frames of that search are given another length. The fourth, the click, stays, and may come from Opus, whose frames meet the block in the same way every 13 blocks. This project's copy did not show it at LOCK's block length.
- **Failed checks:** the height was read wrongly by the first three methods. The fourth reads 107 of 119 known lowest heights, 17 of 22 zeros and 3 of 8 highest, where 90% was required. A silence at a limit can have sound on one side only; 3 of 57 known ones broke this rule, where 5% was allowed.
- **Changed on the way:** each file was compared with one shifted list, not 1,000. Of 377 very large files left at the end, 12 installers and 206 further versions of the same names were left out.
- **Could not see:** files under 150,000 bytes; the other files of the Hearthstone folder, which are no longer held; compressed packages; two files mixed. SoX and Audacity were not at hand; libsndfile stands in for Audacity.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/lock-silences/`

::evidence analysis/lock-silences/zero.txt | the height of every silence, with the known cases
::evidence analysis/lock-silences/search.txt | the best files for every list

### What are the values in the soundtracks of LOCUS and SLIM?
The soundtracks of LOCUS are computer files, mostly Windows programs, played as sound at 180 bytes a second. SLIM's right side has values in groups of four, which this test could not explain. [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|A later test]] showed that each group is one 16-bit number.

**Question:** Which values do the soundtracks of LOCUS, ROOT and SLIM 0/1 step through, and what do they stand for?

- **Date/Status:** December 23, 2026. LOCUS: found. SLIM: open.
- **Inputs:** the WebM and MP4 copies of the twelve different LOCUS soundtracks and of SLIM 0 and 1; ROOT's WebM copy.
- **Method:** The sound was read at 360 values a second (SLIM: 285). Every second value was turned over and compared with the 256 heights of A-law. The missing slow drift was restored from the low bytes.
- **Run:** `analysis/locus-values/`: `read.py`, `both.py`, `phrases.py`, `tofile.py`, `names.py`, `repeated.py`, `cookie_exact.py`, `slim4.py`.
- **Result:** LOCUS 2 holds three Windows programs; two carry the name Command & Conquer 3 Tiberium Wars. LOCUS 9 holds part of the Chromium Embedded Framework, recognized by a folder name of its source code. LOCUS 3, 1, 15, 12 and 8 are consecutive pieces of one 64-bit program, and 0, 13 and 4 pieces of one, with two pieces missing after 0. LOCUS 6 and 14 hold program code and dense data.
- **Controls:** Backward, with places swapped and with blocks shuffled, the sentences score 0.44 to 0.78, once 0.852; the finds score 0.88 to 0.99. CULLET and CLEAN 0 give at most 0.54.
- **Steps that fit:** the files were opened as 8-bit sound and saved as a 16-bit WAV. The bytes of that WAV were opened as A-law, a telephone format, and slowed to 360 values a second.
- **Correction, December 23, 2026:** the method speaks of every second value as turned over. No such step took place. Opening a file as 8-bit sound moves each byte by 128, and in A-law two bytes 128 apart have the same height with opposite signs. The header of the WAV file, which was never sound, confirms it: 28 of its 44 bytes match as they are at 0.907, and at −0.383 if every second value were turned (`analysis/files-as-sound/locus_steps.py`). The bytes read are the same either way.
- **Check by another program:** `lead_check.py` fixes the scale on the DOS sentence and looks for texts that were not used before. A line of 73 letters that opens the manifest of many Windows programs misses by 9.4 units at its best place in LOCUS 2. Eight mixtures of the same letters miss by 25.8 or more. The place is 290 bytes after the best place for "OriginalFilename", in the second program, where a version text and a manifest are expected together. Six of the seven shorter texts do not stand clearly apart from their mixtures and prove nothing. A first form of the check, scored by correlation, was discarded for the same reason.
- **Correction, December 24, 2026, SLIM:** a group of four values is not four bytes. [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|It is one 16-bit number in four half bytes]], opened as VOX.
- **Second check:** The second program starts exactly where the first one's own table says it ends. The step between pieces is the same to one byte.
- **Failed on the way:** Build dates were first given and then withdrawn, because their top byte cannot be read. The preset row test for SLIM did not decide.
- **Could not see:** Letters are read only to within a few codes, unless a text is repeated or can be compared with a candidate. No public copy of the files was compared.
- **Raw results:** `sentences.txt`, `names.txt`, `repeated.txt`, `order.txt`, `kinds.txt`, `stamps.txt`, `slim.txt`, `control.txt`, `CHECKS.txt`.

### Does LOCUS 2's sound hold the pictures and sounds of the game?
Yes. The sound of LOCUS 2 holds pictures and three short sounds of the game *Command & Conquer 3*. Its icons come out in color: a silver and blue emblem, a red one and a violet one, and two sets of arrow buttons.

**Question:** The soundtrack of [[locus|LOCUS 2]] plays two files of the game, a description for Windows' list of games and the launcher `CNC3.exe`. mnat, [[investigation#mnat|a member of the community who works independently of this project]], published on December 24, 2026, that three sounds of 48,000 samples a second can be taken out of it. Is this so, and can pictures be taken out as well?

- **Date:** December 25, 2026. **Status:** run once; proven for the pictures and for the places of the three sounds. No file of the game was used.
- **Inputs:** LOCUS 2 as WebM. Its 4,716,952 bytes were read with this project's own `analysis/locus-values/tofile.py`.
- **Method:** the criteria were written first. A Windows picture without compression and a WAV sound each begin with a head of fixed bytes. The heights that these bytes must have in the soundtrack were laid on every place. A head counts if every fixed byte lies within 3 units of the height heard. A picture counts as recovered if its rows agree best at the width that its own head states.
- **Run:** `locus2.py`, `games.py` and `take.py`, and for the other two soundtracks `locusx.py` and `locus6.py`, in `analysis/mnat-round11/`. Each explains itself in its first lines.
- **Result, pictures:** 29 pictures were taken out: three designs of icon, each in 16, 32 and 48 pixels and in three depths of color, and two strips of 140 × 35 pixels with an arrow in four states. The first design stands in the sound 17 times, 33,832 bytes apart: 16 times in the description, which has 16 languages, and once in the launcher. Averaged over these copies it is nearly free of errors. The other two stand once, in the launcher.
- **What they show:** a silver bird's wing in a blue ring, a red triangle with a black scorpion's tail, and violet arches. These are very likely the emblems of the three sides of the game, GDI, Nod and Scrin. They were recognized from knowledge of the game and not compared with a public picture.
- **Result, compressed pictures:** 16 heads of PNG pictures of 256 × 256 pixels stand in the description, mostly 118,824 bytes apart. Their contents cannot be read, because one wrong byte spoils a compressed picture.
- **Result, sounds:** exactly three heads were found, at bytes 3,212,972, 3,222,192 and 3,333,296. All three sounds have 48,000 samples a second of 16 bits. The first two are stereo and the third is mono. They last 0.05, 0.58 and 0.71 seconds.
- **The other two soundtracks of the game:** LOCUS 6 holds the same three designs in the same nine forms, once each, from byte 2,643,163 of its sound. The bytes of the 48-pixel icons agree with those of LOCUS 2 at 0.92 to 0.93, and at 0.29 to 0.40 when the designs are exchanged. LOCUS 14 holds no such head.
- **Control:** six invented pictures and three invented sounds were put through the same format and the same scatter. All nine were found and recovered. In LOCUS 2 the bytes played backward hold no head. In LOCUS 6 they hold six, all with one bit for a pixel, a kind that is therefore not counted there.
- **Failed checks:** the first rule for a head asked only for a small middle distance, which any run of zeros fulfils, and found nothing. It was replaced before a candidate was seen. Only the second sound reached the mark for a recovered sound (neighboring samples agree at 0.53, half was asked); the others have 0.21 and 0.25. In the first, left and right agree at 0.80. The rows were tested in 26 drawings of 32 pixels or more, 6 of them the first design in a single copy. In three of them, all of 48 pixels with 32 bits, a width one pixel off agreed equally well or slightly better.
- **Could not see:** pictures in other formats, and compressed contents.
- **Raw results:** `CHECKS.txt`, `locus2.txt`, `games.txt`, `take.txt`, `locusx.txt` and `locus6.txt` in `analysis/mnat-round11/`

::image analysis/mnat-round11/locus2-pictures.png | Taken out of the sound of LOCUS 2 and 6. Above: the three icons of 48 × 48 pixels, the first averaged over 18 copies, the others over two. Below: the two strips of arrow buttons. Colored specks are bytes that were read wrongly
::sound analysis/mnat-round11/locus2-three-sounds.mp3 | The three sounds of the launcher, one after the other, with half a second between them. They are noisy because loud and quiet values are easily confused in this format

### Which exact files are played in the soundtracks of LOCUS?
The soundtracks of LOCUS come from three files of the game Command & Conquer 3 Tiberium Wars and from one 64-bit copy of the browser engine `libcef.dll`. No public copy of these exact files was found, so the names rest on text and addresses inside the sound. [[test-log-files#which-published-program-contains-the-libcefdll-of-locus|A later search]] found the same `libcef.dll`, and mnat compared two of the game's files with public copies. [[test-log-files#does-the-publishers-own-update-hold-the-launcher-and-the-game-program-of-locus|The publisher's update]] later confirmed the launcher.

**Question:** Which files, in which version, are heard in the twelve different soundtracks, and at which place?

- **Date/Status:** December 23, 2026. Files and versions: very likely. Exact copies: open.
- **Inputs:** the bytes decoded in `analysis/locus-values/`; the official CEF builds 3.2623.1396 and 3.2623.1401 from nuget.org; CEF 3.2704 from OBS Studio 0.15.2 and GeForce Experience 3.1.0.52.
- **Method:** Blocks of 256 bytes were looked for in each public file at every place, as A-law heights; 0.95 likeness counts as shared. Pointers in the machine code were followed to the texts they name.
- **Run:** `analysis/locus-files/`: `share.c`, `one.py`, `expect.py`, `one32.py`, `link32.py`, `hash.py`, `where9.py`. Marks in `CHECKS.txt`.
- **Result:** LOCUS 2, 14 and 6 are consecutive cuts through a game description file, the launcher (version 1.9.0.0) and the game program (build 1.6.2717). LOCUS 3, 1, 15, 12, 8 and LOCUS 0, 13, 4, 9 are two runs of cuts through a `libcef.dll` with Chromium 49.0.2623.87. LOCUS 9 shares 56.1% of its blocks with the official build, the other eight 0.7% to 5.7%.
- **Controls:** Backward, the official file shares 4.3% with LOCUS 9 and nothing with the five other soundtracks checked. An unrelated program gives the same for LOCUS 9, 3 and 13. CEF 3.2704 shares 54.1% with LOCUS 9, so the share does not tell versions apart.
- **Second check:** The Chromium revision in LOCUS 9 fits version 49.0.2623.87 with an error of 0.22 units; 100 random revisions miss by 20.5 or more. Two soundtracks from different runs give the same distance of 12,216,554 bytes between the same two places.
- **Third check, read blind:** `lead_check.py` takes the nearest hexadecimal digit for each of the 40 characters of the revision, without any candidate. 35 of 40 agree with the code that Google publishes for 49.0.2623.87. Chance would give 2.5, and other places give 0 to 4.
- **Failed on the way:** The program that shipped this build was not found. The pointer test decides nothing for LOCUS 13, 4, 3, 1 and 15, which rest on the equal steps between cuts.

This corrects [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|the earlier entry]]: 0, 13 and 4 are not from another program than 3, 1, 15, 12 and 8, and LOCUS 6 and 14 are no longer unnamed.

### Which published program contains the libcef.dll of LOCUS?
The `libcef.dll` played in LOCUS is the one that Epic Games shipped with Unreal Tournament, a game built on Unreal Engine 4. All nine soundtracks taken from it match the public file at one place each.

**Question:** Which published program contains the 64-bit `libcef.dll` heard in LOCUS 3, 1, 15, 12, 8, 0, 13, 4 and 9?

- **Date/Status:** December 23, 2026. File: found. Release before November 16, 2016: open.
- **Inputs:** the bytes decoded in `analysis/locus-values/`; `libcef.dll` from three Unreal Tournament server packages on Epic's own server (builds 3361702, 3395761, 3525360); the official CEF 3.2623.1396; four Epic Games Launcher installers. Addresses and hashes are in `files.txt`.
- **Method:** Each block of 256 bytes was compared with the file at one fixed distance, as A-law heights. The mark, set before, was 0.95 likeness in 90% of a soundtrack's blocks.
- **Run:** `analysis/locus-cef/`: `zipdir.py`, `place.py`, `forward.py`, `phase.py`, `figure.py`; `share.c` from `analysis/locus-files/`. Marks in `CHECKS.txt`.
- **Result:** 98.2% to 99.3% of the blocks match in eight soundtracks and 94.6% in LOCUS 9. The places are those predicted in the earlier entry, to one byte. The file is version 3.2623.1395.g3034273, 73,048,064 bytes, SHA-256 `78ce7104…1593dfb`, identical in all three packages.
- **Controls:** Reversed soundtracks match in no block. The file backward gives 0%, and 4.3% for LOCUS 9. The official build shares 0.7% to 5.7%, and 56.1% with LOCUS 9.
- **Second check:** The library was turned into sound, and 27 excerpts of the videos were sought in all of it. Each was found at the expected place. The likeness is 0.83 to 0.94 once the delay of a fraction of a value is fitted.
- **Third check:** `lead_check.py` shares no code with the others. Three stretches of 40 seconds of LOCUS 12 were sought in all 73,048,064 places of the file. They fit at 0.940 to 0.948; the next place has 0.076 at most, and the stretches backward 0.071. The places are 1,440,000 and 1,980,000 bytes apart, exactly 180 bytes for each second of video.
- **Failed on the way:** Without that fit, which was added afterward, 14 of the 27 excerpts stay under the criterion of 0.8. In one excerpt of LOCUS 9 the next place scores more than half of the best.
- **Could not see:** The oldest package compared was put on Epic's server on April 18, 2017, after the videos. A build of fall 2016 is no longer served, and Unreal Engine itself needs an account.
- **Limit:** The file came with every copy of the programs that carry it. It does not show which of them was used, or by whom.

This closes the open point of [[test-log-files#which-exact-files-are-played-in-the-soundtracks-of-locus|the earlier entry]]: LOCUS 3, 1, 15, 13 and 4 are now matched directly.

### Which program saved the WAV file heard in LOCUS?
The WAV file was exported by the sound editor Audacity on Windows, with the noise that Audacity adds by default. The noise is a fixed sequence of computed random numbers, and all of it was predicted.

**Question:** Which audio program, with which kind of dither, turned the bytes of `libcef.dll` into the 16-bit WAV file heard in LOCUS?

- **Date/Status:** December 23, 2026. Program: found. Version: open.
- **Inputs:** the values in `analysis/locus-values/`; the public `libcef.dll`; the source code of Audacity 2.0.6 to 2.1.3, SoX, FFmpeg and libsndfile, read as text (`sources.txt`).
- **Method:** Dither is a small noise added when a sound is reduced to 16 bits. With the input known, the noise can be read from the low byte of each value. Every published kind was simulated and compared. The random generators were then searched through all their states.
- **Run:** `analysis/locus-dither/`: `align.py`, `candidates.py`, `filters.py`, `blocks.py`, `blockstate.py`, `follow_all.py`, `game.py`, `game_follow.py`, `check.py`, `slow.py`, `figure.py`. Marks in `CHECKS.txt`.
- **Result:** Only the Lipshitz filter with triangular noise fits (difference 0.002; next best 0.043). Its memory is emptied every 220,500 values, the block length in Audacity's export code. The random numbers are those of Microsoft's C library, two for each value. From one state, 42,448,938 low bytes in nine soundtracks are predicted; 83% to 94% are read as predicted, and 26% to 28% with the sequence one number late.
- **One file:** LOCUS 2, 14 and 6 continue the same sequence. All twelve soundtracks are cuts from one export. The library begins at value 18,296,400 of it.
- **Controls:** The block read backward is followed for 38 values, the level of luck; the right state for 120. A block of LOCUS 13, searched separately, gave exactly the expected place in the sequence.
- **Second check:** `check.py` shares no code with the others and starts from the public videos. The part of the sound made by the noise agrees at 0.993 to 0.998 in five excerpts, and at 0.22 or less one number late.
- **Third check:** `lead_check.py`, written apart from the others, rebuilds 8 seconds of LOCUS 3, 13, 4 and 9 from the same starting number and compares the whole sound. The likeness is 0.996 to 0.997. Without the noise it is 0.83 to 0.89. The best of 60 other starting numbers, 40 of them within 20 of the right one, reaches 0.75 in LOCUS 3 and 0.79 in LOCUS 13. The best of 8 reaches 0.79 in LOCUS 4 and 0.86 in LOCUS 9.
- **Slowing:** The sound falls by 3 dB at 171.07 Hz. The resampler libsoxr, which Audacity contains, predicts 171.0 Hz. Of SoX's settings only `-v` has [[test-log-files#do-brine-lock-and-the-fire-effect-end-where-audacitys-resampler-ends|the same curve]].
- **Failed on the way:** A first search began in the middle of a block and found nothing. LOCUS 1, 8, 0 and 4 stay under the criterion of 90%, because they are read less sharply.
- **Unexplained:** The generator's state before the first value is 1479098033. As a clock reading this is November 14, 2016, 04:33:53 UTC, two days before LOCUS 0 was posted. This was noticed afterward. The source code read sets the generator from the clock, but in ordinary use at least one number is used before an export. [[test-log-files#is-the-starting-number-of-locuss-wav-file-a-clock-reading|A later reading of eleven versions]] found one unusual exception.
- **Limit:** A program built from Audacity's code would leave the same trace. The result names a program, not a person.

This corrects the places of LOCUS 1, 15, 12 and 8 in [[test-log-files#which-published-program-contains-the-libcefdll-of-locus|the entry on `libcef.dll`]]: they are one byte higher.

### Does the dither in LOCUS 6 follow from Audacity's rule at the CRC-32 table?
Yes, when it is predicted 64 values at a time. The likeness is 0.930 over 896 values, against at most 0.115 for 20 other starting numbers. Two simpler attempts did not meet the criterion.

**Question:** the CRC-32 table in [[locus|LOCUS]] 6 can be calculated from its formula. Do both heights of each of its bytes follow from that formula, Audacity's rule and the starting number 1479098033? Do mnat's places in the game program agree with the places that the dither gives?

- **Date:** December 25, 2026. **Status:** mark met at the third attempt.
- **Inputs:** LOCUS 6 (WebM); the starting number and places in `analysis/locus-dither/`; mnat's published places and file length.
- **Method:** the bytes are calculated from the formula. The rule's memory of its last five rounding errors is followed with 20,000 parallel calculations. Each step of 64 values is predicted before it is compared, and the 200 best are kept.
- **Run:** `analysis/locus-page/v4/table.py`. The marks are in `CHECKS.txt` beside it.
- **Result:** the heights of the dither agree at 0.930 over the 896 values from value 128 on (mark 0.9). 73.4% are read as calculated, against 23.9% one draw late.
- **Controls (mark: under 0.4):** one draw late −0.002; one byte beside −0.40 and −0.44; 20 other starting numbers at most 0.115.
- **Failed on the way:** with the memory taken from bytes read before the table, 0.475. With the memory chosen once from the first 256 values, 0.538 on the other 768.
- **Second result:** LOCUS 14 begins at byte 1,120,332 of the game program (mnat: 1,120,332), LOCUS 6 at 5,837,229 (mnat: 5,837,228, which a later check confirmed). By mnat's length, 1,030,144 values lie between that program and `libcef.dll`. No video plays them. This is 2,012 × 512, as a program file could be; the multiple was noticed afterward.
- **Could not see:** the whole table at once. The test predicts only the next 64 values.
- **Raw results:** `table.txt` and `figure.txt` in the same folder

### Can the places of LOCUS's soundtracks be found from the noise alone?
Yes. All twelve soundtracks fall at the places found earlier from the files, exact to the value.

**Question:** the soundtracks of [[locus|LOCUS]] are cuts from one WAV file. Where does each begin, found without `libcef.dll` and without the bytes read from the sound?

- **Date:** December 25, 2026. **Status:** run twice; the criteria were set after LOCUS 3 had been seen, and before the other eleven were.
- **Inputs:** the WebM soundtracks of the twelve different videos, and the starting number of the noise, 1479098033, [[test-log-files#which-program-saved-the-wav-file-heard-in-locus|found earlier]].
- **Method:** Audacity empties the memory of its five rounding errors every 220,500 values, so the first noise of each block follows from the starting number alone. The first 150 values were calculated for 415 blocks, turned into the heights of A-law, and sought at every place of each soundtrack. Each block found gives a value of the WAV file at which the soundtrack would begin.
- **Run:** `python -B analysis/fresh-reader/locus_files_by_hand.py DIR cuts 3,1,2,14,6`, the same with `15,12,8,0,13,4,9`, then `analysis/locus-page/v5/join.py`
- **Criteria:** at least 15 blocks in order give one beginning; no two other blocks agree on another; the beginning is the one found from the files.
- **Result:** all twelve pass. Of 259 blocks 229 were found, 17 to 21 in each soundtrack.
- **Result, the cuts:** LOCUS 14 to 6 and LOCUS 3 to 1 are both 4,716,896 values apart. Each soundtrack is about 14 values (0.08 seconds) longer than its cut, so the joins are known only to that precision.
- **Failed check:** in the first run LOCUS 2 had only one block, because the moment of reading had been chosen badly. The choice was refined and all twelve were run again. The marks stayed.
- **Could not see:** a single block proves nothing, since blocks in the right place go down to a likeness of 0.59 and others reach 0.72. The proof is their agreement on one beginning. The starting number had been found with the help of `libcef.dll`, so the method is free of the files only once the number is known.
- **Raw results:** `CHECKS.txt`, `places.txt`, `places-first.txt` and `join.txt` in `analysis/locus-page/v5/`

### Is the starting number of LOCUS's WAV file a clock reading?
No ordinary use of Audacity sets the random numbers from the clock and then exports a WAV file without drawing a number in between. The agreement of the starting number with November 14, 2016, therefore stays unexplained.

**Question:** Can Audacity's own code start its random numbers from the clock and begin a WAV export with none used, so that 1479098033 is the time of an event?

- **Date/Status:** December 24, 2026. Undecided by the marks: no ordinary path, one unusual path.
- **Inputs:** the source code of Audacity 2.0.0 to 2.1.3 with its bundled libraries, and of wxWidgets 2.8.12 and 3.0.2, read as text; Microsoft's documentation of `srand` (`sources.txt`).
- **Method:** Every place that sets or uses the generator was listed. The draws between the last clock reading and the first dither value were counted along each path. The state was then stepped back 200,000 draws.
- **Run:** `analysis/audacity-clock/`: `scan.sh`, `back.py`, `check.py`. Marks in `CHECKS.txt`.
- **Result:** Opening a project window, exporting Ogg and, from 2.0.6 on, reading an XML file set the generator from the clock. Each draws one number at once. A raw import adds one draw for each block file, at least 175 for this WAV file.
- **One draw:** The state one draw earlier reads as October 18, 1975. A project opened and exported does not explain the number.
- **Exception:** Nyquist, the script language in Audacity, sets the generator from the clock when a clarinet, saxophone or flute sound is built, and draws only when it is played. A command that builds one and never plays it leaves no draw. No plug-in shipped with Audacity was found that does this.
- **Controls:** 69 of the 200,000 earlier states read as times from November 9 to 16, 2016; chance gives 64.4. Eight other windows of the same length give 50 to 76.
- **Second check:** `check.py` goes forward from each listed state by a formula and reaches 1479098033 every time. No clock value of the eight days gives it after one draw.
- **Could not see:** libraries of other makers loaded into the program, changed copies of Audacity, and development builds.
- **Limit:** The agreement was noticed after the number was known. A random state falls in these eight days with a chance of 0.00032.
- **Raw results:** the `.txt` files in `analysis/audacity-clock/`.

### Does the likeness of the noise in LOCUS 6 depend on the random starting memories?
Yes, but not the conclusion. With other random starting memories the likeness to Audacity's noise lies between 0.881 and 0.994.

- **Question:** the noise in the sound of [[locus|LOCUS 6]] agrees with Audacity's at 0.930. The calculation begins with random memories. How much does the figure depend on them?
- **Date:** December 25, 2026. **Status:** run once, without a criterion set beforehand.
- **Inputs:** the sound of LOCUS 6 at the CRC-32 table; the restored heights of the project's own program.
- **Method:** the calculation of `table.py` was repeated with ten sets of 20,000 random memories. A separate program, written from the page's words, used five sets.
- **Run:** `python -B analysis/fresh-reader/locus_dither_choices.py`
- **Result:** the ten sets give 0.881 to 0.994. The separate program gives 0.63 to 0.69 with its own heights, where other starting numbers reach at most 0.09, and 0.88 to 0.93 with the project's restored heights.
- **Control:** with the random numbers taken one place late the likeness is at most 0.078.
- **Failed checks:** one of the ten sets does not meet the criterion of 0.9 that the first test had used.
- **Could not see:** why the heights restored by the separate program are less exact.
- **Raw results:** `analysis/fresh-reader/locus_dither_choices.txt`, `analysis/fresh-reader/locus_sound_by_hand.txt`

### Do BRINE, LOCK and the fire effect end where Audacity's resampler ends?
LOCUS, BRINE 0, the fire effect of season 15 and the Hearthstone program in LOCK end at the same relative pitch, the one given by the resampler that Audacity contains. The Doom 3 program in LOCK ends lower, and no published resampler explains that by itself.

**Question:** Which published resampling method gives the upper edge of the files played slowly in LOCUS, BRINE 0, LOCK's left channel and the season 15 fire effect?

- **Date/Status:** December 24, 2026. LOCUS: settled. BRINE 0, fire effect, Hearthstone in LOCK: very likely. Doom 3 in LOCK: open.
- **Inputs:** the genuine `Blueprint_Effect_Fire.uasset`, `Hearthstone.exe` (build 9166) and `DOOM3.exe` (1.3.1); four public source files of QtWebKit 5.3.1 that lie in BRINE 0; the curve saved in `analysis/locus-dither/slow.txt`; the source code of libsoxr, SoX, libresample, libsamplerate, FFmpeg and Audacity 2.0.0 to 2.1.3, read as text (`sources.txt`).
- **Method:** The curve of thirteen methods was calculated from source code. The response of each video was measured as sound over known bytes. The two were compared from 0.3 to 1.3 of half the value rate (LOCUS: up to 1.0), with the loudness free.
- **Run:** `analysis/resampler/`: `rules.py`, `known_text.py`, `run.py`, `lock_line.py`, `lock_floor.py`, `doom_edge.py`, `locus.py`, `locus_control.py`, `figure.py`. Marks in `CHECKS.txt`.
- **Result:** The sound falls by 3 dB at 0.950 of half the value rate in LOCUS, 0.947 in BRINE 0, 0.942 in the fire effect and 0.950 for Hearthstone. libsoxr gives 0.950. For LOCUS its best quality differs by 0.05 dB and the next quality by 1.96 dB. In the other three, libsoxr's best and high qualities and SoX's medium quality cannot be told apart.
- **Doom 3:** 3 dB at 0.803. The nearest method differs by 3.6 dB or more in each half and in the whole.
- **Controls:** The same bytes were taken up by thirteen methods, mixed with the rest of the video's sound (LOCUS: random values, nothing mixed in) and coded in the video's format. The right method was named in 13 of 13 for LOCUS, the fire effect and Hearthstone, 10 of 13 for BRINE 0 and 11 of 13 for Doom 3. The misses are between neighboring methods.
- **Second check, other videos:** `lead_check.py` measures the edge of the hiss in BRINE 1, 2, 4 to 7, 10 to 13 and 15, in the WebM and MP4 copies, without known bytes. The sound is 3 dB down at 2,367 to 2,386 Hz and 20 dB down at 2,419 to 2,426 Hz. libsoxr's best quality gives 2,376 and 2,421. The next method, libsamplerate's best, gives 2,402 and 2,443, and FFmpeg 2,418 and 2,690.
- **Two halves:** The same group is best in each half of the material for all four sounds.
- **Failed:** The mark for a fit was missed for Hearthstone after 870 s and in the whole, because about -25 dB of sound remains beyond the edge. The fire effect's edge lies outside the criterion of 0.945 to 0.955; controls made with libsoxr give 0.944 and 0.945.
- **Changed after the start:** the length of a Doom 3 byte was refined to 32.697826 samples. The controls for LOCUS, the second floor and the fit with a squeezed curve were added after the first results.
- **Could not see:** `libcef.dll` and `Qt5WebKit.dll` are not held. LOCUS was not measured again, and BRINE 0 rests on 3 seconds of sound. Closed programs could not be calculated.
- **Limit:** SoX's highest quality has the same curve as Audacity's export. The edge names a method and not a program.
- **Raw results:** the `.txt` files in `analysis/resampler/`.

### What is the data in the right channel of SLIM 0 and 1?
The right channel of SLIM 0 and 1 is a file of 16-bit numbers, opened as VOX, a telephone sound code, and slowed to 285 half bytes a second. The numbers stand at the highest or lowest possible value for long stretches, as in an overloaded sound recording; which recording it is was not found.

**Question:** What do the values at 285 a second, in groups of four, stand for?

- **Date/Status:** December 23 and 24, 2026. Code and kind of number: found. Recording: open.
- **Inputs:** the WebM and MP4 copies of SLIM 0 and 1. SLIM 2 and 3 carry the same sound.
- **Method:** The steady tone and the rising stretches were compared with what VOX and the similar code IMA make of the highest and the lowest 16-bit number. The whole sound was then decoded.
- **Run:** `analysis/slim-right/`: `read.py`, `kind.py`, `width.py`, `place.py`, `edge.py`, `cycle.py`, `tone.py`, `tone2.py`, `words16.py`, `pairs.py`, `header.py`, `join.py`, `which.py`, `second.py`. Marks in `CHECKS.txt`.
- **Result:** The tone has a middle of −82.5 and a size of 90.9 units in both videos. VOX gives −82.5 and 90.9 for the bytes FF 7F, IMA −68 and 120. The rising stretches carry a ripple of 0.107 and 0.115 units at 263 and 262 degrees, between the values for −32,768 and −32,767. Silence would give no ripple.
- **Controls:** At 20 other pitches the ripple is at most 0.009. No IMA pattern gives the tone. Decoding misses by 1.76 and 2.15 units with VOX, and by 3.0 to 4.5 with IMA, a wrong step table, or backward.
- **Second check:** `second.py`, written apart from the others and without a decoder, finds −82.7 and 91.0 in SLIM 1 and −82.8 and 91.1 in SLIM 0.
- **Correction, December 24, 2026:** the MP4 files used here as a second copy had been made by this project from the WebM files. The third check was therefore repeated with YouTube's own MP4 files of SLIM 0 and 3 from the archive of 2023; SLIM 3 has the sound of SLIM 1 (`lead_check_mp4.txt`). It gives 0.97 and 0.93 units for VOX, and 24.5 for IMA. In SLIM 0 only 29 pieces were steady enough in this noisier copy, against 1,505 in SLIM 3.
- **Third check:** `lead_check.py` gives the bytes FF 7F to FFmpeg's own VOX decoder. The tone it makes has a middle of −82.53 and a size of 90.94. Cut off at the lowest possible height, it follows the sound of 1,547 steady pieces of SLIM 0 to 1.04 units and 2,069 of SLIM 1 to 0.56. IMA misses by 24.5, and a number half as high in VOX by 40.7.
- **Channels:** probably one. Stretches at the top start and end at even and odd places equally often.
- **Failed on the way:** Pictures with opacity, 32-bit numbers and a row length were tested first and did not fit. The decoding mark (half the miss of any rival) was narrowly missed, at 0.58 and 0.59.
- **Could not see:** single numbers between the extremes, of which under half come back in a test file made by this project. The first 200 s of 143 files gave no match (0.342, backward 0.337). No file header was found, and whether the two videos are consecutive is not decided.
- **Corrects:** [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|the earlier entry]]: the groups of four are single 16-bit numbers in four half bytes, not four bytes.
- **Correction, December 25, 2026:** the MP4 files used here were conversions of the WebM made by this project, not further copies.
- **Raw results:** the `.txt` files in `analysis/slim-right/`.

### Does the publisher's own update hold the launcher and the game program of LOCUS?
The launcher, yes: `CNC3.exe` from the publisher's update 1.09 is the file that LOCUS 2 plays from value 2,485,312. 270 of 271 blocks match, and no control matches. The game program was not compared: it is stored compressed in the update, and it could not be unpacked completely. Its stated size, 13,669,640 bytes, is the one mnat published.

**Question:** mnat published on December 24, 2026, that the launcher and the game program of *Command & Conquer 3* match LOCUS 2, 14 and 6. Does the publisher's own update confirm this?

- **Date/Status:** December 25, 2026. Launcher: proven. Game program: very likely, as before; not tested.
- **Inputs:** `CNC3_patch109_english.exe`, 276,520,960 bytes, from the Wayback Machine's copy of the publisher's FTP server, saved on December 1, 2015; SHA-256 `5f9bb95ec9382691471652eac6c754e8a6e8a7ad8b0dcfe03dad4f0f2a5878da`. In it, `CNC3.exe`, 1,111,304 bytes, SHA-256 `ea6c9209c1888dd69982ac1d7723ed24a8527b24f5c7ace2515cfd9b000dadcc`, the checksum mnat gives. The bytes of LOCUS 2 decoded in `analysis/locus-values/` without any candidate file. No program from the update was run.
- **Method:** Correlation of the A-law heights of file and sound, each block less its mean, on one line: value 2,485,312 of the sound against byte 0 of the file. Blocks of 4,096 and of 256 bytes; 0.95 counts as a match. Blocks of 256 bytes whose heights spread under 4 units are left out. Ten stretches of 4,096 values were also looked for at every place of the file.
- **Run:** `compare.py` in `analysis/locus-official/`. Marks in `CHECKS.txt`, written before the comparison.
- **Result, launcher:** 270 of 271 blocks of 4,096 bytes match (99.63%), middle likeness 0.989. The other reaches 0.939. Of 4,341 blocks of 256 bytes, 93 are nearly constant; 4,103 of the other 4,248 match (96.59%). The free search gives the same place for all ten stretches.
- **Result, game program:** The update holds `cnc3game.dat` in nine versions as compressed files of the patch program RTPatch. The header of version 1.6 states 13,669,640 bytes unpacked and 11,119,074 packed. The coding was worked out in part: the first 112 bytes, and in some other files of the update several hundred, were read. The rule for the code tables that follow was not settled. There is no unpacked file, no checksum and no comparison.
- **The figure 13,669,640:** It entered this project from mnat's publication. The sound alone had given only a blurred reading of about 14.06 million. The header is therefore a second witness to mnat's figure, not to a reading of this project. The launcher's length was read from the sound itself, and the publisher's file confirms it.
- **Control:** Share of blocks at 0.95, for 4,096 and 256 bytes: file backward 0% and 0%; 4,096 bytes beside 0% and 0%; 1 byte beside 0% and 0.09%; another program, Unity's `player_win.exe`, cut to the same length, 0% and 0%.
- **Failed checks:** One block of 4,096 bytes, at byte 638,976 of the file, stays under the mark. 145 blocks of 256 bytes stay under it, 122 of them between 0.90 and 0.95; the lowest is 0.700, at byte 726,528. They stand mostly between bytes 589,824 and 1,114,112. In the middle case six of their bytes are more than 20 units off, against two in other blocks. The commonest such error is 255 read as 0, 4,933 times. It fits a step of the decoding that adds one to a byte when the low byte before it is read as negative; the heights of 255 and 0 are 25 units apart. The unpacking of the game program failed.
- **Could not see:** Whether every single byte is equal: 51.8% of the decoded bytes are exactly those of the file, because neighboring heights are confused in the sound. Another build differing in a few bytes would pass. The game program and the description file.
- **Raw results:** `CHECKS.txt`, `launcher.txt` in `analysis/locus-official/`

The comparison of both files with public copies was published first by mnat, on December 24, 2026.

### Is ROOT LOCUS 12 with its colors changed? <span id="is-root-locus-12-with-its-colours-changed"></span>

ROOT, on the disputed third channel, looks like LOCUS 12 in other colors. The stored picture is the same, and only a label in the file, which tells the player how to turn the numbers into colors, is different.

**Question:** what differs between the pictures of [[root|ROOT]] and [[locus|LOCUS]] 12?

- **Date:** December 23, 2026. **Status:** Settled.
- **Inputs:** the saved copies of ROOT (VP9) and LOCUS 12 (VP8).
- **Method:** compare the stored brightness and color numbers directly, before any conversion to red, green and blue, in three stretches of 40,000 frames. Then convert the numbers of LOCUS 12 by both common rules.
- **Run:** `analysis/shapes-pages/root_label.py`, whose first lines give its command
- **Result:** the stored numbers differ by 0.16 to 0.27 levels, where LOCUS 12's own spread is 3 to 6.5. ROOT's file is labeled BT.709 and LOCUS 12's has no label, for which players use BT.601. LOCUS 12 converted by BT.709 agrees with ROOT to about 1.4 levels, and by BT.601 it misses by 9 to 16.
- **Second check:** the labels were read again with `ffprobe`.
- **Later result, December 25, 2026:** the colors of ROOT used here had been read by the label. They were made again by BT.601 on December 24. ROOT's own numbers read by BT.601 agree with LOCUS 12's saved colors to 1.4 levels, and by BT.709 they miss by 9.5 to 16.6. The conclusion is the same; the program now converts both files by both rules.
- **Could not see:** whether the label was added by the person who posted ROOT or by YouTube.
- **Raw results:** `root_label.txt` in the same folder

## BRINE and BRILL 49999

### Is JavaFX's web library played in BRILL 49999?
Yes. The file that plays beside the Unreal packages is `jfxwebkit.dll`, the web page engine of Oracle's JavaFX. The copy in Java 8 update 66 fits; its nearest neighbors could not be compared.

**Question:** mnat [[investigation#mnat|stated on December 24, 2026]], that the right channel of the long [[brill-49999|BRILL 49999]] matches this file. Does it, and in which build?

- **Date:** December 24, 2026. **Status:** run once and checked by a second program.
- **Inputs:** the saved video, and `jfxwebkit.dll` from five Java packages on archive.org (`files.txt`). None was run, and none is kept.
- **Method:** the criteria were written first. Pieces of 4 seconds, one every 20 seconds, were laid on every place of the file at 5,000 bytes a second. The lines they form give the byte for the pieces between them, which were not used in the search.
- **Run:** `analysis/mnat-files/`, in the order of its `README.txt`
- **Result:** 30 of 30 unused pieces fit better at the calculated byte than one byte to either side, and better than at 1,000 random places. The likeness is 0.03 to 0.47, because other files play at the same time.
- **Second check:** `coordinator_check.py`, separate code with other pieces and a filter. Of 32 pieces of 5 seconds, 28 have the best of 40,001 places within 3 bytes of the calculated one, at a likeness of up to 0.70.
- **Place:** forward from 0:00 to about 3:21 and from 4:40 to 9:08, then backward in stretches between 10:28 and 19:51. At least 2.5 million of its 39.3 million bytes are heard, from byte 16,361,515 on.
- **Controls:** with each block of 64 bytes turned around, none of the 30 fits. The libraries of 8u20 (early build 21), 8u51 and 8u212 in 64-bit and of 8u72 in 32-bit give no line.
- **Rival:** another library with similar tables. The tables hold 18,555 addresses in the file's own code; in true order they score 0.195, in shuffled order at most 0.010.
- **Failed:** the test meant to settle the build. The addresses stand 2.8 standard deviations above addresses moved by one amount, where 6 were asked. In the search, the turned blocks also gave one line of three pieces, so a line alone is no proof.
- **Could not see:** the 64-bit builds 8u60, 8u65, 8u71, 8u72, 8u73 and 8u77, of which no copy was obtained. Other speeds were not tried. Most of 3:21 to 4:40 and 9:08 to 10:28 was explained [[test-log-files#does-the-second-copy-of-brill-49999-settle-its-voice-its-bytes-and-its-pictures|in a later test]]; most of the time after 20:00 is not.
- **The copy used:** it states build 17 and carries Oracle's signature. The installer's checksum is not the one on Oracle's page as saved in December 2015, which may describe another build. This was not examined.
- **Also tried:** the same library in [[relock|RELOCK]], posted two hours earlier. It does not fit: other builds reach the same scores.
- **Raw results:** `lines.txt`, `decide-8u66.txt`, `addresses.txt`, `cover.txt` and `coordinator_check.txt` in the same folder

### Which copy of libcef.dll is played in BRINE?
The file is `libcef.dll` 3.2272.2029, 64-bit, built on February 12, 2015. Several programs carried this build, so the program it was taken from stays open.

**Question:** which public file holds the code that [[brine|BRINE]] plays beside [[test-log-files#which-file-holds-the-rows-of-brine-12|Shotcut's library]], and who published it?

- **Date:** December 24, 2026. **Status:** file proven, with a second program written apart; source open.
- **Inputs:** the bytes decoded in `analysis/brine-rows/`; the MP4 copies; `libcef.dll` from BLUI 2.0 (a free plug-in for the Unreal Engine 4), nuget.org, OBS Studio and Adobe; installers by Epic Games and Rockstar Games. Addresses and checksums are in `files.txt`. None was run.
- **Method:** the criteria were written first. Ten seconds of raw sound from BRINE 5, 6 and 8 were laid on every place of each candidate. The one that passed was compared with all 15 sounds, each stretch on one line.
- **Run:** `analysis/brine-cef/run.sh`. Written afterward; not run from start to finish.
- **Result:** BRINE 1, 2, 6, 7 and 8 lie whole on one line each: all 219 blocks of 4,096 bytes reach 0.9. The other stretches of code give 98.4% to 100%. The library is 75.3% of the 15 sounds, Shotcut's file 24.6%.
- **Controls:** the file reversed gives 0.09 at most. Three other builds of 3.2272 reach 7% to 24% on their best line.
- **Checked apart:** `lead_check.py` lays ten seconds of raw sound from BRINE 1, 2, 7, 9, 10, 11 and 13, which the first search did not use, on every place of the file. The best place is the predicted byte in all seven, at 0.89 to 0.93. The next best reaches 0.06 at most, except in BRINE 9 (0.25), whose stretch holds repetitive data. Backward the scores are 0.04 at most, and 0.28 in BRINE 9. The build from nuget.org shares pieces of code, so it reaches 0.27 to 0.88, always at another place.
- **Table:** all 129 pieces of the function table in BRINE 3 and 0 are found by the lengths of the functions, each video at one constant offset.
- **Order:** BRINE 5 runs on into 11, 12 into 3, and 3 into 0, without a byte lost or repeated.
- **Seen without a mark:** between the end of BRINE 11 and the start of BRINE 6 lie exactly 900,000 bytes, one video. BRINE 14, which repeats the sound of BRINE 8, may have been meant to play them.
- **Carriers:** forum posts say the build was offered to all developers. BLUI 2.0 to 2.4 (February to April 2015) hold a file of this size and checksum; only that of 2.0 was compared with the sound. Crash reports of 2015 name the same version and link time in Rockstar's Social Club, which is installed with the game GTA V. That file was not obtained.
- **Epic Games:** no file by Epic with this version was found. Its launcher installer of May 2015 holds 3.1750.
- **Failed:** the mark for the table in blocks of 4,096 (36.5% and 0% at 0.9), because slowly changing bytes are lost in the sound.
- **Could not see:** Unreal Tournament packages of mid 2015 to May 2016. Later ones are refused by the server.
- **Limit:** the sound cannot tell which carrier was used. The file is 15 months older than BRINE.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/brine-cef/`

### Which file holds the rows of BRINE 12?
The rows are program code of `Qt5WebKit.dll` 5.5.0 as shipped with Shotcut, a free video editor. BRINE plays pieces of this file and of a second library, `libcef.dll` 3.2272. **Added later:** [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|its exact build is found]].

**Question:** do the 78 rows of 432 bytes and 34 of 256 in [[brine|BRINE]] 12 occur in a public program file, and does that fix the version?

- **Date:** December 24, 2026. **Status:** Shotcut's file proven, with a second program written apart. `libcef.dll` 3.2272 very likely; its exact build was not found.
- **Inputs:** the MP4 copies of 15 BRINE sounds; 14 program files from Qt, PyQt, Shotcut, OBS Studio, nuget.org and Node.js (addresses, licenses and checksums in `files.txt`). None was run.
- **Method:** the criteria were written first. A filter learned on BRINE 0's known bytes turns the sound into bytes, with an error of about 12 of 255. Each file was searched for the two runs of rows by repeats alone, without the sound. Then the bytes were compared.
- **Run:** `sh analysis/brine-rows/run.sh WORK PYTHON TORCHPYTHON SHOTCUT_WEBKIT LIBCEF OFFICIAL_WEBKIT`. Written afterward; not run from start to finish.
- **Result, rows:** one of 14 files has the two runs, 79.5 and 35.4 rows long. The mean rows match at 0.977 and 0.993 (file reversed: 0.288 and 0.355). The bytes that change from row to row change alike (0.99 and 1.00; rows moved by seven: 0.01 and −0.04).
- **Result, file:** seven stretches in BRINE 0, 4, 9, 10, 12 and 15, 3,302,720 bytes, each lie on one line. 99.3% to 100% of their blocks of 4,096 bytes reach 0.9. This is 24.5% of the 15 sounds.
- **Checked apart:** `lead_check.py` lays ten seconds of raw sound from each stretch on every place of four whole files, without the filter and without the places found. In Shotcut's file the best place is the one found before, at 0.91 to 0.96. In the older Shotcut's file, Qt 5.5.1 and `libcef.dll`, and with the sound backward, five of the seven reach 0.04 at most. The other two are explained: the stretch of BRINE 0 is data that Qt 5.5.1 also has (0.916), and BRINE 4 at 1:40 is a regular table, where any table reaches 0.6. The places differ by a constant 192 bytes, the start of the sound, and by up to 808 where the table gives whole seconds; the mark had asked for 200.
- **Result, second library:** of 8,993 pieces of 256 bytes in the other code, 94.6% are in the public `libcef.dll` 3.2272.32 (reversed: at most 0.5%). Neighboring versions share about half as much. The function table of BRINE 3 and 0 is this library's.
- **Order:** the videos are cuts, not a whole file in order. BRINE 5 runs on into 11, and 12 into 3 and then 0. This was seen without a criterion set before.
- **Rival:** the same Qt file taken from another program. The sound cannot tell. Shotcut 15.09 and 16.05 hold it; 15.08 holds another. The official builds and PyQt's do not fit.
- **Failed:** the mark for naming the file is missed for `libcef.dll`, which fits on many short lines. OBS Studio 0.12.1 to 0.12.3 carry the same version in another build. `node.exe`, meant as a control, shares code with `libcef.dll`.
- **Fault, corrected:** the table of BRINE 3 was first read eight bytes off.
- **Could not see:** which program the `libcef.dll` came from. BRINE 9 after 113 seconds is only likely `libcef.dll`.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/brine-rows/`

### Which program is BRINE's 64-bit Windows program?

BRINE 0 holds data that is also in `Qt5WebKit.dll`, the web page engine of the Qt toolkit, in version 5.3.1 or later. A program with the engine built in would hold the same data. The table of functions heard in BRINE 3 and 0 fits none of the files tested. **Answered later:** the file is [[test-log-files#which-file-holds-the-rows-of-brine-12|the copy that comes with Shotcut]], and the table belongs to `libcef.dll`.

- **Question:** which file do the BRINE videos play at 5,000 bytes a second?
- **Inputs:** 15 BRINE sounds; `Qt5WebKit.dll` from Qt 5.0.2 to 5.6.0 by five compilers; other 64-bit programs. Hashes of the main files are in `libraries.txt`. No file was run, and none is kept.
- **Method:** the sound was turned back into bytes. A license text was read with letter statistics and sought in Chromium's source. The sound was then compared with whole libraries at every place, and the function table with each file's own. Control: the same library with its bytes backward.
- **Criteria, set before:** a video is named if 90% of its blocks lie on one line. A table matches at 0.5 or more, five times the next place.
- **Result, library:** bytes 355,638 to 758,560 of BRINE 0 match at 0.96, control 0.05 to 0.10. Of 150 blocks, 66 reach 0.9, all on one line. That is 44%, so the mark for the whole video was missed.
- **Result, table:** about 52,040 functions over 9.4 MB of code. No file met the criterion; the best scored 0.18.
- **Second check:** `lead_check.py`, written apart from the others. The first half of Google's published license text finds its place at byte 384,834 (0.89). The second half, not used for finding, then agrees at 0.87. With other line ends, backward, or with its lines in another order it is 0.06 or less.
- **Changed after the start:** a slow trend was taken off the table's columns after eight wrong programs scored up to 0.42. The search by source text and by function lengths was added on December 23, 2026.
- **Failed:** the order of the 15 sounds, apart from 3 before 0 and 2 before 7.
- **Could not see:** builds of the library by other compilers or with other settings. The table test misses even a neighboring version.
- **Scripts:** `analysis/brine-program/`.

### What is the noise in BRILL 49999?
The right channel of this video sounds like data being sent. It is computer files played as sound, and one of them is very likely a package of the Unreal Engine, a system for making games.

**Question:** what is the noise in the right channel of the long [[brill-49999|BRILL 49999]], and can it be read?

- **Date:** December 24, 2026. **Status:** a file at 2,400 bytes a second: proven. An Unreal package: very likely. A second file at the same time: very likely; [[test-log-files#is-javafxs-web-library-played-in-brill-49999|a later test]] identified it as a library of JavaFX. No name was read.
- **Inputs:** the WebM copy. YouTube's MP4 of the same video, in the 2023 archive, was not used; [[test-log-files#does-the-second-copy-of-brill-49999-settle-its-voice-its-bytes-and-its-pictures|a later test]] found that it gives the same noise.
- **Method:** the steady rates in the sound were listed and reduced to two families. The wave was read at 2,400 values a second and laid out in rows of 68. A forward and a backward copy of the same passage were joined. For every pair of places in the row it was tested whether one grows from row to row by the value of the other. Modem signals were sought with a demodulator written for this test.
- **Run:** `analysis/brill49999-signal/`, order in `README.txt`, marks in `CHECKS.txt`.
- **Result, rates:** 600, 1,200 and 2,400 a second belong to the first file. 312.5, 625 and 1,250 belong to the second, whose rows are fractions of 2,500 or 5,000 a second. The other five rates are sums and differences.
- **Result, table:** from 1:51.6 to 2:10.4 there are about 660 rows of 68 bytes (corrected to 622 [[test-log-files#which-unreal-files-are-played-in-brill-49999|in a later test]], which also found a second Unreal file before this one). In rows 200 to 400 byte 28 grows by byte 24, as an offset grows by a size. The pair is first of 462, at 11.0 standard deviations above shuffled rows; the next has 3.1. A table with rows of 28 bytes comes straight before it.
- **Result, order:** long parts of the channel return backward later: 0:07 to 2:30 at 17:20 to 19:44, for example.
- **Controls:** the forward and the backward copy alone give 10.1 and 9.3. Rows read upward give -1.0 to -0.1. Tables made by this project that obey the rule give 18 to 25, and with the rule broken -1.3 to 1.8.
- **Second check:** `lead_check.py`, written apart, uses the forward copy only. The mean row of 68 has a strength of 0.74; every other width from 62 to 74 has at most 0.08, and a clock 1% off gives 0.04. Among the places that vary widely, "offset grows by size" is first at all ten reading places tried, at up to 9.6 standard deviations, and not when the rows are read upward.
- **Comparison with genuine files:** `rows_of_genuine.py` calculates the row lengths of 13 Unreal packages used as controls for [[season-15-files|season 15]]. Imported objects take 28 bytes in all. Exported objects take 68 bytes in the 11 files of versions 397 to 482, 64 in one of version 342, and 72 in one of version 490.
- **Failed on the way:** the differences between offset and size should center on 0 and center on +27, where the made tables give -5 to +22. The first forms of the pair test and of the second check failed, because places that hardly vary agree with everything. Three attempts to read names failed: 38,361 public Unreal names fit no better than shuffled ones.
- **Rival:** a modem or radio signal. None of 23 settings and eight pairs of tones stands out. One 10 dB below the rest would be missed. Another kind of file with rows of 68 and the same rule is not excluded, but none is known here.
- **Could not see:** names, exact bytes (typical error 23 of 255), the program, the kind of the second file. The same table was sought in 25 other soundtracks, in up to 12 pieces of 10 seconds each, and not found.
- **Raw results:** `pairs.txt`, `made.txt`, `rule.txt`, `modem.txt`, `comb.txt`, `hold.txt`, `repeats.txt`, `others.txt` and `lead_check.txt` in `analysis/brill49999-signal/`

### Does the second copy of BRILL 49999 settle its voice, its bytes and its pictures?
Hardly. YouTube's MP4 repeats the noise of the WebM almost exactly, so averaging the two copies makes neither the voice nor the bytes clearer. The 0 and the 4 are now settled at all three places, and the 9s remain open by a strict mark. A closer search found that most of the unexplained noise is the JavaFX library already known.

**Question:** the long [[brill-49999|BRILL 49999]] is held as a WebM and, in the 2023 archive, as YouTube's own MP4. The two were compressed separately. Does the second copy, or the average of both, settle what the WebM left open?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. Tests added after a result was seen are named below.
- **Inputs:** the WebM (Vorbis, about 101 kbit/s) and the MP4 (AAC, 96 kbit/s); the known clips of [[unknown-voice|the usual voice]]; `jfxwebkit.dll` of Java 8 update 66 and four other builds; tables of 1,713 public Unreal packages; the noise of ♐150399.
- **Method:** the MP4 was moved by 1,600 samples (0.0363 seconds) onto the WebM. Each test was run on the WebM, the MP4 and their average.
- **Run:** in `analysis/brill49999-two/`, `align.py` first, then `voice.py`, `rivals.py`, `voice_clean.py`, `channel.py`, `bytes.py`, `second.py`, `first.py`, `names.py`, `unexplained.py`, `confirm.py`, `pictures.py` and `dots.py`. The first line of each gives its use.
- **Result, copies:** their likeness is 0.996 on the right side. The errors of compression lie 24 dB below the sound. What hides the voice and the bytes was therefore in the upload.
- **Result, voice:** a character counted as settled if both copies name it and its lead over the next exceeds what 95% of wrong runners-up reach in 360 control clips. The 0 (leads of 0.14 to 0.30) and the 4 (0.36 to 0.39) pass at all three places. The nine 9s are the best character in both copies, but their leads of 0.03 to 0.09 miss the criterion of 0.11 to 0.12.
- **Result, rivals of the 9:** at the loudness of the real 9s, 90 of 90 control clips of a 9 are named 9, and none of 3,150 clips of other characters is. The real 9s resemble the reading less (0.69 to 0.88) than the control clips do (0.85 to 0.99). Neither another speed nor a filter learned from the 4s explains this.
- **Result, bytes:** on known bytes of the library the error is 56.81 of 255 in the WebM, 56.81 in the MP4 and 56.79 in the average. On the constant places of the second file's table it is 26.8, 26.3 and 26.4.
- **Result, library taken off:** the library's own sound was calculated and subtracted. The first file then resembles the noise of ♐150399 more in 193 of 216 blocks (middle 0.130 before, 0.173 after). This works as well with the WebM alone. In the second file's table the error falls by 3.9% at most.
- **Result, unexplained noise:** the library was sought every 4 seconds instead of every 20. Seven further passages are confirmed: 3:21 to 3:30, 3:27 to 4:07, 4:05 to 4:38, 9:25 to 10:18, 13:51 to 14:04 and 19:51 to 19:59 backward, and 10:15 to 10:35 forward. They add 410,000 bytes of the file. The WebM alone gives the same passages.
- **Result, pictures:** both copies have 39,474 frames, and no frame shows another pixel in one copy than in the other. Of the dots over 40 levels the MP4 holds 99.1% of the WebM's, the WebM 80.4% of the MP4's. The dots seen only in the MP4 left no trace in the WebM, so they are not confirmed.
- **Result, trails:** a dot stays at its place into the next frame in 3.3% of cases in the WebM and 0.9% in the MP4 (luck 0.3%). Only 7% and 19% of these stay in the other copy too. The trails are therefore made by the compression.
- **Controls:** with each block of 64 bytes turned around, the library gives no line of three pieces and no second that fits. In the other 64-bit builds there is no line of three. The 32-bit build shares two of the passages.
- **Second file:** no match among 1,713 tables (best 4.28, the next file 4.26; 1.5 times was required). No size or offset can be read exactly.
- **Criteria not met:** lower error by averaging, by 25% on the library and by 10% on the second file; exact reading of the table; names (the control on the first file failed too); lost pixels; lost dots, in both directions. Three more passages, at 11:08, 14:04 and 20:35, fit in 65 to 75% of their seconds, where 80% was required. They are likely.
- **Changed on the way:** the first control clips had wrong labels and were replaced before any place was scored. The loudness of the library was fitted for every second after a fixed one had made the table worse. `rivals.py`, `voice_clean.py`, `channel.py` and `confirm.py` were added after earlier results.
- **Could not see:** why the 9s differ from the reading (overload was not modeled); the names of the second file; the noise from 9:08 to 9:25 and most of it after 20:00; the left side; speeds other than 5,000 bytes a second.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Do mnat's claims on text and mirrored passages in BRILL 49999 hold?
Five of the seven mirror points are confirmed. The two WebKit texts were neither confirmed nor refuted by this test. [[test-log-files#are-readable-texts-of-the-library-heard-in-brill-49999|A later test]] with the library itself confirms both.

**Question:** mnat reports two texts of the web library WebKit and seven points of reflection in the long [[brill-49999|BRILL 49999]]. Are they found again?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** the right channel of the long BRILL 49999 (WebM). The texts were written down from memory of WebKit's public source, because neither the source nor the library is held.
- **Method:** wordings of the style sheet and twelve names from the script were turned into sound at 5,000 characters a second and sought. Each was compared with 200 random orders of its letters. For the mirrors, a piece of two seconds was taken every five seconds, turned around and sought in the whole sound.
- **Run:** `brill8.py` in `analysis/mnat-round8/`
- **Result, mirrors:** 96 pieces return turned around, 88 of them about five points: 415.87, 556.48, 583.50, 595.64 and 641.47 seconds. Four of these agree with the places calculated from the library `jfxwebkit.dll`. The passage at 7:01 to 7:19 returns backward at 12:08 to 12:26.
- **Result, texts:** no wording of the style sheet beats its own letters in random order (0.32 to 0.45 against 0.44 to 0.52). Of twelve names none fits forward and one backward, where four were asked each way; one of 48 fits elsewhere.
- **Control:** pieces with random phases give no match.
- **Failed checks:** 31 pieces also return in the same direction. They were counted and not grouped, and the control had not foreseen them.
- **Could not see:** the texts, if their exact wording differs from the one remembered.
- **Raw results:** `CHECKS.txt`, `brill8.txt` and `leads8.txt` in the same folder

### Are readable texts of the library heard in BRILL 49999?
Yes, both are heard (proven). The style sheet of web pages and a script for developers, both stored in the library `jfxwebkit.dll`, are heard forward and later backward, where mnat had placed them. Shorter texts between them are very likely heard too.

**Question:** the long [[brill-49999|BRILL 49999]] plays `jfxwebkit.dll`. mnat reports two readable texts in it, which [[test-log-files#do-mnats-claims-on-text-and-mirrored-passages-in-brill-49999-hold|an earlier test]] could not decide, because it used wordings from memory. Are they heard?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** the right channel of the WebM copy; `jfxwebkit.dll` of Java 8 update 66 (64-bit); the order of the sound from `analysis/brill-blocks/placed.tsv`.
- **Method:** all 27 texts of 300 characters or more in the part of the library that is heard were listed without the sound. The map of the sound gives the byte for every moment. Pieces of 0.4 seconds were compared with the text at the calculated byte, with 3,000 places in other readable texts of the library, and with their own words in 200 random orders. A piece passes if the calculated byte, up to two to either side, beats them all. The fine adjustment was made on every second piece, and only the others were counted.
- **Run:** `texts.py WORK` in `analysis/mnat-round16/`

| Text | Characters | Time, forward | Time, backward | Pieces that pass |
| --- | --- | --- | --- | --- |
| Style sheet for web pages: the appearance of headings, lists, tables and forms | 18,959 | 5:17.7 to 5:21.4 | 16:01.5 to 16:05.3 | 5 of 5 and 5 of 5 |
| Script by which a developer tool follows the drawings on a web page | 97,884 | 7:01.0 to 7:20.5 | 12:06.5 to 12:26.0 | 24 of 24 and 24 of 24 |
| Style sheet for mathematical formulas | 5,964 | 5:21.5 to 5:22.7 | 16:00.2 to 16:01.4 | 1 of 1 and 1 of 1 |
| Style sheet for players of sound and film | 5,665 | 5:23.1 to 5:24.2 | 15:58.8 to 15:59.9 | 1 of 1 and 1 of 1 |
| Script loaded by the same developer tools | 5,889 | 6:59.1 to 7:00.3 | 12:26.7 to 12:27.9 | 1 of 1 and 1 of 1 |

- **Control:** the texts moved by 500 to 5,000 characters pass in 1 of 438 cases.
- **Strength:** the likeness is 0.11 to 0.16, against at most about 0.07 for other texts. It is low because an Unreal file and the voice's noise lie over the library. The letters can therefore be confirmed but not read from the sound alone.
- **Failed checks:** a third long text, a script of 13,040 characters, was expected at 9:08.6, 9:21.8 and 21:45.2 and is not shown (1 of 9 pieces).
- **Not independent:** the map was itself made by fitting the library to this sound. The control with other texts and moved places shows that the fit is one of content, to the character.
- **Rival:** another build with the same public texts would pass as well. The test shows the texts, not the build.
- **Could not see:** texts shorter than about one second, and mnat's dating of the style sheet to January or February 2014.
- **Raw results:** `CHECKS.txt` and `texts.txt` in the same folder

::image analysis/mnat-round16/texts.png | The script, laid on the sound at the calculated place (0) and up to 40 characters beside it. Only the calculated place and its neighbors fit, in both directions

### Which Unreal files are played in BRILL 49999?
The first is the file that [[season-15-files|season 15]] of the original series played in ♐150399. The second, with 622 objects, was not found among the public files examined.

**Question:** which Unreal Engine packages are played in the right channel of the long [[brill-49999|BRILL 49999]]?

- **Date:** December 24, 2026. **Status:** first file, the same as in ♐150399: proven, checked by a second program. Second file: not found; an Unreal package: very likely.
- **Inputs:** the WebM copy; the 18 other-than-fire noises of season 15; the beginnings of 11,061 public Unreal files already held; the first 1,024 bytes of 607 more; seven of these whole, from Software Heritage.
- **Method:** the noises were turned back into bytes, cut into blocks of 4,800, and laid on every place of the first 150 seconds, read at 2,400 bytes a second. The same file must put its blocks on one straight line. The second file's rows were compared with those of public packages at every shift.
- **Run:** `analysis/brill49999-package/`, order in `README.txt`, marks in `CHECKS.txt`.
- **Result, first file:** 34 of 54 blocks of ♐150399's noise lie on one line. No other noise has more than two, and the same noise backward has one. The file runs from 0:00.3 to about 1:48.9, about 260,500 bytes, with 52 imported objects.
- **Result, second file:** 90 imported objects from 1:51.0, 622 exported objects from 1:52.1 to 2:09.7, then whole four-byte numbers to about 2:12, as in the list of dependencies that Unreal writes there. The best score among 1,720 public tables is 4.18, the second 3.99. No file examined has those two numbers of objects.
- **Controls:** the rows of both tables of the first file fit better in their true order than in 1,000 shuffled orders (0.373 against 0.218, and 0.136 against 0.051). A public table with noise added by this project is found at 18.09, with the next file at 6.91.
- **Second check:** `lead_check.py`, written apart, cuts 53 pieces of two seconds from BRILL 49999 and seeks them in the clip. 22 lie on one line, against at most one for the file backward, at a speed 1% off, or in ♐809259. The mark had been 25, and the clip's own lead of 1,152 values had not been foreseen, so the constant was left free afterward, for the wrong cases too.
- **Failed:** single columns of the first file. The low bytes of size and offset agree, the class and the high bytes do not, because the clip's number format blurs them. The sizes of the second file could not be calculated exactly. In a search for further files the known one missed the preset mark, with 6 of 14 blocks. Requests to one public server were ended when it answered "too many requests".
- **Corrected:** the tables had been started some rows too early. The large table has 622 rows, not about 660, and ♐150399's file 52 imports, not 47.
- **Could not see:** the names, end and kind of the second file; public files outside the lists; 336 very small or very large maps; files that were never public.
- **Raw results:** `waves.txt`, `tables.txt`, `tables2.txt`, `compare.txt`, `whole.txt`, `others.txt`, `kind.txt` and `lead_check.txt` in `analysis/brill49999-package/`

### Was BRILL 49999 made from the file of season 15, or from the public clip?
Very likely from the file itself. The public clip of 2015 holds the file in a distorted form, and BRILL 49999 holds it without that distortion. Whoever made it therefore very likely had the file.

**Question:** the long [[brill-49999|BRILL 49999]] of the second channel plays the file heard in ♐150399 of the first. Could somebody have made it by slowing the public clip?

- **Date:** December 24, 2026. **Status:** Very likely the file. Three tests, the second and third written after the one before was seen.
- **Inputs:** the WebM of BRILL 49999, right channel, and the MP4 of ♐150399.
- **Reasoning:** the clip plays the file by the A-law rule, a telephone format, which reorders the bytes. Byte 0 becomes the height −0.168 and byte 255 becomes 0.026, both near the middle. Opened as plain 8-bit sound, 0 is the lowest height and 255 the highest. A slowed clip would keep the clip's heights.
- **Run:** `file_or_clip.py`, `zeros.py` and `blur.py` in `analysis/brill49999-package/`
- **Result, 1:** on the 22 pieces already placed, the clip's heights fit at 0.202 and the bytes calculated from them at 0.171, a ratio of 1.18. The mark, 1.5, was not reached: undecided.
- **Result, 2:** where the clip has a run of byte 255, BRILL 49999 stands 1.65 spreads above its average. A slowed clip made by this project gives 0.16, the file 1.01. Where the clip is lowest BRILL 49999 stands at −0.41; the slowed clip gives −1.27, the file −0.30. Only 15 values lie in runs of 255.
- **Failed prediction:** runs of byte 0 were to be the lowest of all, and are not (−0.25). They are not in this project's sound made from the file either (−0.12), so the prediction was badly framed.
- **Result, 3:** this project wrote the bytes as an A-law clip, compressed it at five strengths, and compared again. A sound made from the clip fits the heights 2.04 to 2.16 times as well as the bytes, at every strength. A sound made from the file gives 0.66 to 1.13, the highest at the strongest compression. The measured 1.18 is near the file and far from the clip.
- **Rival:** somebody turned the clip's sound back into bytes before slowing it. This needs the knowledge that the noise is a file in A-law form, which nobody is known to have had before this project. That the file was public and was chosen by two people independently is not excluded; it was not found among 11,668 public Unreal files.
- **Could not see:** the volume and any filter applied to BRILL 49999.
- **Raw results:** `file_or_clip.txt`, `zeros.txt` and `blur.txt` in `analysis/brill49999-package/`

## CLEAN, CRIMP, GOLDEN and HOLDOUT

### Are "generation" and "hours" in CLEAN's left channel?
"Generation" fits five times better than the next word. "Hours" fits best, but did not meet its criterion by a little.

**Question:** do the two short passages at 200 bytes a second hold these words, and which digits stand beside them?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** CLEAN 2 and CLEAN 0 (WebM).
- **Method:** as in [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|the entry above]]. 74 rounds of 59 bytes (CLEAN 2) and 4 of 143 bytes (CLEAN 0) were averaged and solved with the line ends given. The heights were compared with 9,119 words of ten letters and 5,373 of five.
- **Run:** `read7.py` and `word7.py` in `analysis/mnat-round7/`
- **Result, "generation":** mean miss 0.22; next "federation", 1.18; best backward 2.11. Then follow the lines 0 to 9, a colon and a semicolon.
- **Result, "hours":** mean of five places, miss 0.21; next real word "fours", 0.61; best backward 0.98.
- **Criteria not met:** the known list at this speed gave 69% of low bytes right, 95% asked. For "hours" the next string was to be three times worse and is 2.5 times.
- **Could not see:** the digits beside "hours", known to about half a step.
- **Later result, December 25, 2026:** in YouTube's MP4 "generation" misses by 0.12, the next word by 1.22; "hours" by 0.21, the next word by 0.61.
- **Raw results:** `read7.txt`, `word7.txt` and `bed7.txt` in the same folder

### What do the unclear lines of CLEAN's list say?
They are `!`, an opening curly double quote, `#`, `$`, an empty line, `x%x` and an opening curly single quote. The last three signs are ™, ® and ©.

**Question:** which bytes stand in the lines of [[clean|CLEAN]]'s left channel that do not follow Microsoft's table?

- **Date:** December 25, 2026. **Status:** read in four copies.
- **Inputs:** CLEAN 0, 1 and 2 (WebM) and CLEAN 0 (MP4).
- **Method:** the form of one byte in the sound was measured on the known lines, instead of assumed. All 767 bytes of a round were then solved together, with the cut at the lowest height included. The approach follows [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s program for the poem.
- **Run:** `odd7.py` in `analysis/mnat-round7/`; the order of all programs is in `CHECKS.txt`
- **Result:** 33, 147, 35, 36, 13, 10, 120, 37, 120, 145 and 153, 174, 169, the same in all four copies. Of 52 single values, 50 lie within 0.35 of these numbers; the others miss by 0.37 and 0.44.
- **Control:** 416 other bytes, started wrong by 1 to 3 steps: 99.0% rounded right, mean error 0.18.
- **Correction:** [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|the earlier reading]] "w&w" was one step off in each character.
- **Rival:** a word processor with automatic quotes and any other program that writes typographic quotes predict the same bytes.
- **Could not see:** the program that wrote the list.
- **Correction, December 25, 2026:** the MP4 had been made by this project from the WebM. YouTube's own MP4 files of CLEAN 0 and 1 [[test-log-files#were-the-mp4-files-counted-as-second-copies-really-copies|give the same 13 numbers]], all within 0.27.
- **Raw results:** `odd7.txt` and `clean-odd-lines.png` in the same folder

### Why do HOLDOUT's 23 blocks differ in length?
They were very likely cut from a stored text every 250 characters. Line ends, commas and periods were counted but give no noise, and the last noise of each file is missing.

**Question:** does a fixed number of stored characters explain where the blocks of [[holdout|HOLDOUT]] end?

- **Date:** December 25, 2026. **Status:** run once, then confirmed by a second program that works in the other direction.
- **Inputs:** `analysis/holdout-page/join_order.txt`, `analysis/poem/poem.txt`, and the two passages found only in HOLDOUT.
- **Method:** files of 236 to 275 characters; a line end counted 0, 1 or 2; the 11 marks counted or not; 0 to 4 characters between turns of the poem; the lost noise last or first. This makes 2,400 settings, compared at 23 borders.
- **Run:** `blocks_rule.py`, `blocks_rule2.py`, `blocks_rule3.py` and `rebuild_holdout.py` in `analysis/holdout-page/`, from the project folder.
- **Result:** 250 characters, line end 1, marks counted, nothing between turns, last noise lost: 23 of 23. The next best setting gives 13, and heard characters alone give 8.
- **Controls:** with the setting fixed, 100,000 texts with 30 silent characters at random places give 19 at most (limit 20). With the line ends kept and the 11 marks moved at random, 100,000 texts give 22 at most.
- **Second program:** `rebuild_holdout.py` writes the text from the poem and the rule alone. All 5,495 characters agree with those read from the sound.
- **Failed checks:** with all settings open, the best of 1,000 random texts gives 18, where 15 was the limit. For this reason the result is called very likely and not proven.
- **Could not see:** the place of a single mark; why the last noise is lost; whether the text went on after 5,750 characters.
- **Raw results:** `CHECKS-blocks.txt`, `blocks_rule.txt`, `blocks_rule2.txt`, `blocks_rule3.txt` and `rebuild_holdout.txt` in the same folder

### Does the order of the template explain the list in HOLDOUT?
No. One box can be heard, and its place in the list agrees with no public file.

**Question:** do the boxes in [[holdout|HOLDOUT]]'s list follow the First Person template, and which were added?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the 10,836 bytes read from HOLDOUT; 20 public places of `AddMovementInput`, two of them in the template family.
- **Run:** `holdout_order.py` and `holdout_box.py` in `analysis/mnat-round5/`
- **Result:** no public place has the three following keys at the distance heard. The number of the entry is 127 modulo 256, with an error of 2. The template's best fitting box has 194 in the public list and would have 82 in the list of [[belt|⊕BELT]].
- **Seen after the test:** the second legible stretch is very likely the input "Scale Value" of the same box. It begins 1,876 bytes on; in a public list that is written out in full, 1,902 and 1,923.
- **Rejected as luck:** a second box of the template would have the number 126 in ⊕BELT's list, but its 32 signs come 19,884th of 60,037.
- **Could not see:** other boxes, and so any addition.
- **Raw results:** `holdout_order.txt`, `holdout_box.txt`

### Does a second copy settle the date of GOLDEN's event log?
No. April 2016 and June 2015 still fit about equally well.

**Question:** the MP4 copy of [[golden|GOLDEN]] was compressed in another way. Does it give one date?

- **Date:** December 25, 2026. **Status:** run once, stopped before one of the two methods and before the average of both copies.
- **Inputs:** GOLDEN's sound from the MP4 copy of the 2023 archive, and the places of its pieces as found earlier in the WebM copy. The version was sought in the readings of both copies.
- **Run:** `golden_mp4.py` and `golden_version.py` in `analysis/mnat-round4/`
- **Result:** the copy is read better: 77% of the bytes of a known name are within one unit, against 61%. The estimate moves by 0.03 to 0.31 units and stays between April 2016 and June 2015. March 2017 lies 2.5 to 5.5 errors away; 3 was required in every variant.
- **A limit from the version:** mnat read "10.0.10586" in the sound. This version of Windows 10, called 1511, was published on November 12, 2015. June 2015 is excluded if the same computer wrote this text and its clock was right. That the text stands inside records of the log could not be shown.
- **Raw results:** the `golden_*.txt` files

### Does HOLDOUT's Blueprint descend from the First Person template?
Undecided. One box number fits the template best, by a small margin.

**Question:** [[belt|⊕BELT]] plays the index of a Blueprint that [[test-log-files#from-which-blueprint-does-the-index-in-belt-descend|descends from the First Person template]]. Does the Blueprint of [[holdout|HOLDOUT]] descend from it too?

- **Date:** December 25, 2026. **Status:** run once, in two forms.
- **Inputs:** the 10,836 bytes read from HOLDOUT, `analysis/holdout-source/points.tsv`, and the 60,037 box numbers in 1,387 indexes of public Blueprints.
- **Method:** the 32 signs before `AddMovementInput` were compared with 60,037 public box numbers. The second form uses the measured likeness of neighboring errors.
- **Run:** `holdout_guid.py` and `holdout_guid2.py` in `analysis/mnat-round4/`
- **Result:** a box of the template that calls `AddMovementInput` comes first. The margin to the next is 1.1, where 3 was required. Only 29 public numbers stand before `AddMovementInput`.
- **Controls:** the best of 60,000 invented numbers comes within 0.6. A known name is first among 20,000 orders in 7 of 10 places, but 624th and 13,803rd in two.
- **Raw results:** `holdout_guid.txt`, `holdout_guid2.txt`

### Is the Blueprint in HOLDOUT the one whose index is played in ⊕BELT and ⊕RATE?
Undecided. The three videos play the same kind of list, and everything that agrees between them agrees with unrelated Blueprints as well.

**Question:** the noises of [[holdout|HOLDOUT]] and 187 sounds of [[belt|⊕BELT]] and [[rate|⊕RATE]] hold the search index of an Unreal Engine Blueprint, a program drawn as boxes and lines. Is it one file?

- **Date:** December 24, 2026. **Status:** run step by step, not repeated by a second program. Same kind of data: confirmed. Same file: undecided.
- **Inputs:** 10,836 bytes read from HOLDOUT, wrong by about 10 of 256 units and with gaps; 187 sounds and 71 averaged strands of ⊕BELT and ⊕RATE; 1,387 different indexes from public packages.
- **Method:** HOLDOUT's bytes were laid on every place of every sound. All Blueprints share the frame of the index, so the same stretches were also laid on the public indexes. Each entry of an index carries a number. These numbers were read and compared, since they must be equal in one file.
- **Run:** `sh analysis/holdout-belt/run.sh WORK BELTWORK SCRATCH PYTHON`. Run from start to finish once.

| Test | HOLDOUT on ⊕BELT and ⊕RATE | Control |
| --- | --- | --- |
| Longest common stretch, 760 bytes | Likeness 0.92 | At least ten public indexes: 0.96. Read backward: at most 0.49 |
| Longest clean piece of HOLDOUT, 943 bytes | No place at 0.85 | 15 public indexes fit |
| Entry numbers less than 8 apart | 60 of 1,170 overlays | By chance 73 |
| Best place with agreeing numbers, 92 bytes not used before | 0.78 | All 58 public indexes that fit are better, middle 0.89 |

- **Why a likeness of 0.92 proves nothing:** the record of one box is several hundred bytes long and nearly the same in every Blueprint. Of 29,959 pairs of different public packages, 5.3% reach 0.85 over 760 bytes.
- **Why the absence proves nothing:** the sounds hold at most about 115,000 different bytes of the index. If they come from one file, its index has at least about 175,000. At most two thirds are therefore covered, and perhaps less than half. This estimate rests on few sounds.
- **Planted cases:** pieces of a public index were recognized in the same index, with agreeing numbers, in 81 to 90% of 300 cases, and in another index in 1 to 3%.
- **Also found:** at the start of HOLDOUT two pieces of index are mixed. In nearly all strands of ⊕BELT and ⊕RATE a flag of each entry reads about 8, as in public packages from version 4.8 on; in 4.7 it is 0. In HOLDOUT the flag is not certain.
- **Changed on the way:** the first mark, 600 bytes at 0.85, was too low, as the public packages showed. The last test was chosen after the list of places had been seen.
- **Failed:** the mark for "same file" and the mark for "same kind only" were both missed. A separate comparison of node numbers was planned and not run.
- **Could not see:** the higher byte of HOLDOUT's entry numbers; whether ⊕BELT and ⊕RATE play one file or several; a later version of the same Blueprint; overlaps shorter than 150 bytes.
- **Not read:** strings that match no public name, since they could name a person or a project.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/holdout-belt/`

### Which file was HOLDOUT cut from?
The long sound behind [[holdout|HOLDOUT]]'s noises is very likely a computer file opened as sound: the search index of an Unreal Engine 4 Blueprint, a program drawn as boxes and lines. Which Blueprint it is has not been found.

**Question:** which sound or file was cut into the 34 noises of HOLDOUT?

- **Date:** December 24, 2026. **Status:** run step by step, with criteria written before each step, then checked by the lead with separate code. The kind of data: very likely; it was graded proven until December 26, 2026, although the second check below narrowly missed its criterion. The two channels and the noise of Audacity: very likely.
- **Inputs:** the averaged noises and their bytes from `analysis/holdout-file/`, and the Unreal Engine packages held by the project.
- **Method:** the change between bytes and video was measured on four silent noises (an equalizer, then a flat cut). The other noises were solved with it as 16-bit numbers in two channels. A steady tone in the numbers gave the clock of a second, inner layer of bytes, which was compared with files.
- **Run:** `dither.py`, `calibrate.py`, `decode_all.py`, `points.py`, `entries.py` and `match_candidate.py` in `analysis/holdout-source/`; `CHECKS.txt` there gives the order. They need the output of `analysis/holdout-file/run.sh`.
- **Result, format:** 16-bit numbers in two channels. The silent channel follows the noise that Audacity adds when it saves such a sound, within 0.010 at nine distances. Seven other kinds of noise miss by 0.093 or more. Files of 24 and 32 bits, imitated by this project, were refused.
- **Result, content:** the noises l and n match a public Blueprint package at a likeness of 0.971 each, 677 bytes apart, as the alphabet requires. Backward the best is 0.76. The lead's `coordinator_check2.py` tried all distances up to 3,000 bytes: at 677 both noises reach 0.95 in 40 places of the package, and at any other distance in 2 at most.
- **Result, text:** three entries could be read: `EdGraphSchema_K2`, `Kismet.AllClasses.FunctionIcon` and `AddMovementInput`.
- **Second check:** the curve that turns numbers into bytes had been measured with the public package itself. `coordinator_check.py` therefore uses only the 46 rows of 120 bytes outside that stretch. In six Blueprints 26 to 33% of them reach a likeness of 0.90, and 0 to 2% do so backward (the output has seven lines, because one Blueprint was given twice). In a texture of the same engine and in four program libraries none does. The mark had asked for a third in every Blueprint; the best, with 15 of 46, fall just short.
- **Result, which file:** none. The 16 held packages that contain `AddMovementInput` match in 4 to 23% of the rows. A planted file matches in 100%, and 60% was required.
- **Failed checks:** planted speech came back at 0.57 and a tone at 0.83, below the required 0.90. The number of one node could not be told from chance. The gain of the list reading over its reversed control was too small. One silent noise (z) was first decoded as loud, and the results were computed again.
- **Rival:** another file that holds the same index, such as the engine's own store of all Blueprints. Not excluded.
- **Could not see:** single bytes, which are wrong by about 10 of 256 units; the 19 missing seconds; the original rates. Soundtracks were compared only in part and at one speed.
- **Not read:** strings that match no public name, since they could name a person or a project.
- **Raw results:** `CHECKS.txt`, `points.tsv` and the `.txt` files in `analysis/holdout-source/`

::image analysis/holdout-source/points-and-package.png | Above: the long sound as read back, with the missing seconds in gray. Below: 270 bytes read from HOLDOUT (dots) on the bytes of a public Blueprint package (line)

### In what order were HOLDOUT's noises cut, and from what?
The 34 noises of [[holdout|HOLDOUT]] are slices of one long sound, one second each, in the order a to z, then A to Z, then very likely the space. The sound is very likely [[test-log-files#which-file-was-holdout-cut-from|a computer file, the search index of an Unreal Engine Blueprint]].

**Question:** does the end of one noise run on into the beginning of another, and is the source the known reading of the alphabet?

- **Date:** December 24, 2026. **Status:** the order of the letters: proven, and checked by a second program. The place of the space: very likely. The source: unknown.
- **Inputs:** the averages of all copies of each noise and the places of their 5,000 values a second, from `analysis/holdout-file/run.sh`; the full reading of the alphabet.
- **Method:** the first value of each noise was compared with its place in one unbroken cut. The end of each noise and the start of the next were fitted by one curve, and the miss was compared with 400 starts inside other noises at the same place in the group of four values.
- **Run:** `one_cut.py`, `edge_check.py`, `join_wave.py`, `join_group.py`, `sorts.py`, `overlap.py` and `reading.py` in `analysis/holdout-page/`; the first lines of each name its inputs.
- **Result, clock:** all 34 noises lie within 0.26 sample of one cut, on a circle of 17.64 samples. In 10,000 random orders at most 8 do.
- **Result, wave:** over the 26 pairs of neighbors that are both heard, 11.9% of the rival starts fit as well as the true neighbor. By chance it would be 50%, and the criterion set beforehand was 32.6%. Begun one group of values too late, the true neighbor gives 60.5%.
- **Second check, wave:** `coordinator_check.py`, written apart, foretells the start of the next noise from the end of the last by linear prediction. Its rivals are later starts inside the same second noise, 100 values apart, so that clock, kind and loudness are equal. For the next letter 23.6% of the rivals fit as well (mark 35%). For the previous letter it is 51.8%, and for letters two and three places away 40.1 to 51.5%.
- **Result, kinds:** the noises are of three kinds by their quiet values, which form five stretches in this order. 100,000 random orders give nine at least. The order was known when this was counted.
- **Result, four capitals:** B, S, H and F had been named only from the known poem. `four_capitals.py` fits the cut without them. By its place alone, and leaving out letters that have another noise, B can be B or Y, S only S, H can be H or K, and F only F. The place of S and F fits in 76 and 45% of the 29 equally good cuts, the others in all. No criterion was set.
- **Correction:** `order.py` and `order4.py` had a sign error. The nine letters "displaced by 2 to 8 samples" are not displaced, and the capitals follow the order as well. In the sound itself the start of a noise moves as the corrected sign requires for 6 of the 7 noises that decide, and for none with the old sign.
- **Controls:** a long sound made by this project, cut and compressed in the same way, gives 28 of 28 slices with the corrected sign and 8 with the old one. At its joins 22.5% of the rivals fit as well, with a limit of 28.2%.
- **Rival:** separate sounds for each character, which would not run on. One long noise made by a program is not excluded.
- **Failed checks:** the first wave test reached 5 of 10 pairs where 7 were required, and failed on the planted sound. The second gave an advantage to the clock. The search for the reading of the alphabet, at 1,244 speeds, found nothing but also missed all planted stretches, so it decides nothing. The mark of the search for shared stretches could not be met by any copy.
- **Could not see:** the slices of the 19 characters that do not occur; other soundtracks at other speeds. The space would also fit the numbers −11, 55, 95, 115 and 118, where a is 0 and Z is 51.
- **Raw results:** `CHECKS-source.txt` and the `.txt` files of the programs named above, in `analysis/holdout-page/`

### Does a search with short pieces name the file behind another sound?
The search names the file for one sound. ⊕BELT 6 and 18 play a stretch of a map that comes with the Unreal Engine 4. In other sounds of [[belt|⊕BELT]] and in [[rate|⊕RATE]] the search shows the kind of file, contents of Unreal packages, but not which file.

**Question:** [[broad|BROAD]] was recognized by laying short pieces of sound on every byte of many files. Does this name the file behind any other unidentified sound?

- **Date:** December 24, 2026. **Status:** run once, step by step. The stretch in ⊕BELT 18 is proven and was checked by two further programs; that it comes from a Starter Content map is very likely.
- **Inputs:** 25,928 different files already held, 15.2 billion bytes, of which 5.9 billion were searched: Shotcut, Chromium libraries, Silverlight, Microsoft packages, Hearthstone, Doom 3, and 10,521 public Unreal packages, about 1,150 of them whole. None was run.
- **Method:** the criteria were written first. From each sound 20 pieces of 512 values were taken where it is least like itself, and laid on every byte in the sound's own number format. Each hit was then followed along the whole sound.
- **Run:** `sh analysis/files-on-sounds/run.sh WORK SCRATCH PYTHON TORCHPYTHON`. Written afterward; not run from start to finish.
- **Known cases:** BRINE 0 20 of 20 pieces over 0.8, the fire effect 18 of 18, BROAD 2 of 20, LOCUS 9 none (best 0.79). At 0.5, 20 pieces of LOCUS 9 and 6 of BROAD lie on one line in the right file.
- **Result, ⊕BELT 18:** at 1:32.75 and 1:46.02 about 860 values agree at 0.93 to 0.97 with bytes 986,874 to 987,740 of `Minimal_Default.umap`, from end to end. The next place reaches 0.58, the sound reversed 0.35.
- **Which file:** seven of the files hold this stretch, all maps of Epic's Starter Content, `Minimal_Default.umap` or `Advanced_Lighting.umap`. They are equal for over 130,000 bytes on either side, so map and version stay open.
- **Checked apart:** `check18.py` lays the 860 bytes on the whole left channel. ⊕BELT 6 and 18 give 0.933 to 0.937 at both times and at most 0.191 elsewhere; the bytes reversed give 0.194. `lead_check.py`, written separately, seeks each quarter of the bytes by itself: all four lie in order, 0.0232 seconds apart as expected, at both times (0.92 to 0.95). Of 40 other stretches of the map, drawn by lot, none has two quarters in order, and the best single quarter reaches 0.54.
- **Result, kind:** 54 of 217 sounds of ⊕BELT and 29 of 179 windows of ⊕RATE have half or more of their pieces over 0.8 on Unreal packages. Of 3,086 pieces 313 reach 0.9; of 772 laid backward none does, where the same pieces forward give 81. Every one of the 313 also fits packages of other names, so no file is named.
- **Result, version:** packages of 4.8 to 4.10 fit better than all up to 4.7 by 0.05 or more in 67 of 70 sounds. The two groups 4.8 and 4.9/4.10 were joined after they proved inseparable, so the mark as written was missed.
- **Not found:** HULL, BRILL 49999, season 15's noises, SLIM, HARVEST, DUAL, PER, and in the phone format LOCK's right channel, ♐621998 and ♐781246. Pieces of HULL and of season 15's Unreal noises reach 0.85 to 0.99, each in another package; the best single file explains 2 to 20% of a sound.
- **Rival:** a package not held that contains the same map data.
- **Changed on the way:** the first mark, one piece and the next, is also passed by contents that all Blueprints share, and by smooth sounds. The rule that one file must explain the whole sound was added before the next step was run.
- **Failed:** half of the 16-bit test sounds were looked for in the wrong byte order.
- **Could not see:** packages beyond their first 90,000 bytes, except for about 1,150; the insides of large archives; smooth sounds.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/files-on-sounds/`

### Which of three dates does GOLDEN's event log carry?
The question remains open. April 2016 fits best in most calculations, June 2015 almost as well. March 17, 2017, the day before the video was posted, fits worst but is not excluded.

**Question:** is the time in the records of [[golden#the-sound|GOLDEN's sound]] from June 2015, April 2016 or March 2017, if the answer may not rest on one fitted filter?

- **Date:** December 24, 2026. **Status:** run once, step by step. The date: open.
- **Inputs:** the decoded waves of [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|the earlier test]]: 552 records of AppReadiness and 119 of SettingSync; the public names and 16-byte numbers of both.
- **Why it is hard:** the two deciding bytes are 160 and 209 for April, 161 and 208 for June, 159 and 210 for March. From one date to the next, one byte rises by a step and its neighbor falls by one. The filter that joined the values removed exactly this fastest alternation.
- **Method:** criteria were written first. The wave was described in two ways: by free weights without any filter, and by 19 variants of the filter. Each was fitted on known bytes only. The error was taken from 11 known pairs whose second byte is 152 to 248, each read with a fit that did not use the wave beside it. A date was to be named only if it led by 3 errors in every calculation that counts.
- **Run:** `sh analysis/golden-date/run.sh PYTHON OLDWORK EMPTYFOLDER`. The list of steps was put together afterward and has not been run as a whole.
- **Result:** on a scale where March is -1, April 0 and June +1:

| Calculation | Reading | Distance in errors: April, June, March |
| --- | --- | --- |
| No filter, fitted on list and name | +0.60 ± 1.91 | 0.6, 1.1, 1.5 |
| No filter, fitted on number and channel | +0.46 ± 0.90 | 0.5, 0.9, 1.6 |
| The earlier filter | +0.52 ± 0.69 | 0.4, 1.2, 2.2 |
| The better half of the records | +0.65 ± 0.41 | 0.8, 1.4, 4.1 |

- **Result, all variants:** each calculation that counts was judged in four ways, 64 in all. April is first in 46, June in 17, March in one. No date is named and none is excluded.
- **Corrected:** the earlier test put March 2017 behind by 6.5 errors. That error held only the scatter between records. Known bytes of similar height are misread by more. The date for 159 and 210 is March 17, about 18:30 UTC, not "17 or March 18".
- **Order of the records:** the byte below the two rises by 0.22 ± 0.08 per 100 records and stays between 77 and 79. The byte above it is therefore the same in the whole log, and the order cannot fix it. It is still read as 161.2 ± 0.4 in early records and 159.5 ± 0.35 in late ones, which shows an error beyond chance.
- **Controls:** records made with each of the three dates came back at -0.93, +0.06 and +1.06 with their own filter, and up to 0.3 off with another. SettingSync's 16-byte number is read with an error of 0.68; the best of 2,000 shuffled orders has 37.9.
- **For the dates not preferred:** the reading lies between April and June. One variant, which leaves out all wave near cut-off places, has March first. SettingSync's list alone lies as near to March as to April.
- **Rivals:** an error of the filter shifts the reading along the same line as another date would. A computer with a wrong clock would give a wrong date that cannot be seen.
- **Changed on the way:** more free weights were allowed, and the rule for which variants count was mended, both before any time was read. By the first form of the rule nothing is named either.
- **Seen afterward:** most of the error comes from two known bytes, 190 and 240, where the wave is cut off. Without these and a third such place the error is about 0.2, but the reading then fits neither April nor June. That smaller error was not used.
- **Could not see:** any event number or version that belongs to one build of Windows.
- **What would settle it:** a log of known date sent through the same steps, or GOLDEN's sound in a second format.
- **Raw results:** `CHECKS.txt`, `table.txt`, `methodA.txt`, `methodB.txt`, `sim.txt`, `order.txt` and `diag.txt` in `analysis/golden-date/`

### Can GOLDEN's event log be read better, and from which year is it?
GOLDEN can be read better, but not because of the corrected rate. The sound holds records of two logs of Windows, likely Windows 10. Their date is not settled, though April 2016 fits best. A [[test-log-files#which-of-three-dates-does-goldens-event-log-carry|later test]] found the errors given here for the dates too small.

**Question:** does the corrected rate of the joins make [[golden#the-sound|GOLDEN's sound]] more readable, and does that give the year and the Windows version of its event log?

- **Date:** December 24, 2026. **Status:** run once, step by step. Two logs: very likely. Windows 10: likely. The date: open.
- **Inputs:** the decoded sound of [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|the earlier test]]; the public layout of event log records; 44 public names written down beforehand.
- **Method:** the pieces were laid back with 27.292253 joins a second. The joining filter and the volume were then measured on 160 known bytes in a row, which stand in most records, and all values were calculated again. The time of each record stands in it twice and was read at both places.
- **Run:** `sh analysis/golden-again/run.sh PYTHON OLDWORK EMPTYFOLDER`. The list of steps has not been run once from an empty folder.
- **Result, rate:** no gain. The overlapping pieces differ by 0.0002 ± 0.0002 byte.
- **Result, filter:** the earlier volume of 0.966 was wrong for large values; it is 1.00. The misfit falls from 0.61 to 0.46 byte, and "ElfChnk" is read with an error of 0.62 instead of 3.68. The same program finds 832 records instead of 682. The values come at 171.474 a second, where 171.485 was given before.
- **Result, two logs:** AppReadiness/Operational and SettingSync/Debug, each numbered from 1. The first is played from its beginning to about record 300.
- **Result, version:** "Cortana", the name of a part introduced with Windows 10, stands directly after the prefix of Windows' names at 23 places. No other order of its letters far from it comes near.
- **Result, date:** the records lie within about an hour of each other. The time is a number of eight bytes. The highest is 1. The next changes every 326 days and is read as 208.0 to 208.9 in 286 different records. The one below changes every 1.27 days and is read as 160.9 ± 0.3:

| Highest bytes | Date | Misfit above the best |
| --- | --- | --- |
| 209, 160 | April 2016 | 0 |
| 208, 161 | June 2015 | 338 ± 297 |
| 210, 159 | March 17, 2017, the day before the video was posted | 1,933 ± 296 |

- **Why the date is open.** By the final calculation the month of the video is excluded, by 6.5 times the error. Two facts speak against so firm a statement. An earlier form of the calculation, with a coarser filter, had 210 in second place, at 247 ± 163, and 208 last. And a wrong date would fall within three days of the video's own date only about once in 50 cases, as this one does. On the other side, both bytes would have to be misread, by about 1.4 and 2 in opposite directions, where known bytes above 150 are misread by 0.5 on average.
- **Controls:** the two upper time bytes stand at 38.5% of the record heads, at none moved by 1 to 7 places, and at 0.2% of 2,032 random places. Of 1,000 made-up words none passes the test that "Cortana" passes.
- **Checked apart:** `lead_check.py` counted "Cortana" everywhere in the sound, without the prefix, against all 359 other orders with the same capital. **Criterion not met:** 44 places, and the best other order has 114. The test asks less than the first, because it includes places in other text. Counted afterward at a stricter limit of 1.2 a letter, "Cortana" leads with 3 places against 1.
- **Rivals:** a computer with a wrong clock would give a wrong date, which cannot be seen. For June 2015 a preview version of Windows 10 would be needed, since the finished one appeared on July 29, 2015.
- **Failed on the way:** the mark for the rate; three marks for the date, so a single record gives no date; the first two controls for "Cortana". One rule came out for June 2015 and was set aside, because it ignored that large bytes are read too low.
- **Could not see:** exact bytes, the build of Windows, the length of the file, and whether the two logs were joined by hand or stood in one larger file. Names of a computer or a user were not looked for, and the values read are not kept here.
- **Raw results:** the `.txt` files in `analysis/golden-again/`

### What is the short pattern in CLEAN's left channel?
The left channel of CLEAN plays one short pattern at lower and lower speeds. It is a text file opened as sound: a list of the characters of the old MS-DOS set, one to a line.

**Question:** is the pattern in [[clean|CLEAN]]'s left channel a computer file or a table read byte by byte, and which?

- **Date:** December 24, 2026. **Status:** Proven for the list. Run once, and checked by a second program.
- **Inputs:** CLEAN 0, 1 and 2 (WebM), conversions of CLEAN 0 and 1 made by this project, which are no further copies, and Microsoft's conversion table `bestfit1252.txt` from unicode.org.
- **Method:** criteria were written before each step and changed several times, each change dated. The full rounds of a stretch were averaged and solved as a closed loop of 767 values. The line ends were then held at 13 and 10, and the characters compared with code page 437, the character set of MS-DOS in the USA, converted to Windows-1252.
- **Run:** `sh analysis/clean-left/run.sh OUTDIR bestfit1252.txt WORDLIST`. This script was written afterward; its steps were run singly.
- **Result, list:** 246 lines follow the table, all within 1.5 steps of 256, and 228 within 1. The wave made from the 767 bytes has a likeness of 0.99991. With code page 850 it has 0.903, with 852 0.854, with the list one line later 0.928, and backward 0.786.
- **Result, speeds:** 50,000, 12,500, 3,125, 781, 195 and 100 bytes a second. Each of the first five is a quarter of the one before, rounded down.
- **Result, order:** the first round stops after 701 bytes, behind the character of line 235 and before its line end. 42 whole copies follow, then the 66 bytes that the first lacked.
- **Result, short sounds:** those at 4:45 in CLEAN 2 and 5:58 in CLEAN 0 are text at 200 bytes a second. The first is a block of 59 bytes about 26 times, then the same list, the whole three times. The block has a word of ten letters, very likely "generation" (it misses by 0.53 on average; the next of 9,645 words, "admiration", by 1.27), and lines that count from 0 to 9. The second has lines of one to six digits and a word of five letters, likely "hours".
- **Controls:** the same list made into sound by this project was read within 2 steps in 98.8% of its characters. A shuffled list matched the table in 5%, a pulse train in 0%.
- **Second check:** `lead_check.py`, written apart, uses Python's own tables and only the 54 signs over 127 that both sets have, and tries every place in the round, both directions and 23 character sets. In both stretches tried code page 437 is first (0.992 and 0.994). At any other place it reaches 0.64, and the sets 850, 852 and 857 at most 0.62. The lines not used, read from the place so found at 100 bytes a second, give the marks, digits and letters of the keyboard in their order.
- **Criterion not met by the second check:** no other set was to exceed 0.9, and Latin-1 reached 0.993. It lies backward on the floor between the characters, where the heights differ by a few steps only, and would need a volume that no 8-bit sound has. Its first form also had an error: it assumed that 767 is a multiple of three.
- **Rival:** a synthetic sound, a picture or a table of numbers. A rising tone would explain the letters, but not the accented letters and signs after line 127, which jump up and down.
- **Changed after looking:** the turn of three values came after a failure with four. The first numbering of the lines was off by one, and only 37 of 95 lines fitted; after the correction 94 did, and 95 with the volume adjusted.
- **Could not see:** lines 32 to 39 and those after 254 do not follow the table. They are read to about one step (33 or 34, 146 or 147, 35, 36, then an empty line, "w&w", 146; and 152 or 153, 174, 169 or 170). Later result: [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|they are read]], and "w&w" is `x%x`. The program that wrote the list is unknown. The list was sought in the other soundtracks and not found, but 404 of the 581 are too short for that search, and speeds under about 195 a second are missed.
- **Raw results:** `CHECKS.txt`, `bytes.txt`, `table.txt`, `odd.txt`, `choose.txt`, `ends.txt`, `controls.txt`, `held.txt`, `held0.txt`, `words.txt`, `search.tsv` and `lead_check.txt` in `analysis/clean-left/`

### Does CRIMP's word go on after a pause, and is its flicker in RECOVER?
At all five of CRIMP's pauses the word LIST and the picture go on where they stopped. The first 19 frames of CRIMP return in RECOVER at 4.00 seconds.

**Question:** [[crimp|CRIMP]] falls silent and black five times. Does its sound run on unheard, or stop and go on? And is the flicker that N25_CT13 saw in CRIMP and [[recover|RECOVER]] the same footage?

- **Date:** December 24, 2026. **Status:** proven that the sound and the picture continue after the pauses. One shared source of the flicker: very likely. No criteria were written before the first round; those of the second program were.
- **Inputs:** the WebM copies of CRIMP and RECOVER; HULL, UPRIGHT, WINGSET, LIMIT and DIAGONAL as controls.
- **Method:** the place in the cycle of 200 pulses (50 each for L, I, S and T) was measured at each stop and at each restart. The picture was compared with itself across the pauses, since it repeats every 42 frames. The changes of CRIMP's first 20 frames were compared with every start in RECOVER.
- **Run:** the programs in `analysis/crimp-page/`; the second check with `python lead_check.py CRIMP RECOVER OTHERS`
- **Result, sound:** without the pauses there are 823 pulses, 60 milliseconds apart, which read LIST four times and then L. The silences last whole frames (271, 271, 114, 107 and 263).
- **Result, picture:** once the pauses are taken out, a delay of zero fits best at 5 of 5 pauses. A later comparison by pixels (`walk/check2.txt`) gives the same. Its fourth pause is nearly a tie, 0.069 against 0.067, because the stretch before it is almost black.
- **Result, flicker:** likeness 0.905 at 4.00 seconds of RECOVER, elsewhere 0.314 at most.
- **Second check:** `lead_check.py` fits every stretch of sound by itself. The five restarts are at places 25.18, 191.80, 57.35, 154.06 and 76.81 of 200, and the stops before them at 25.18, 191.88, 57.41, 154.07 and 76.88. Had the sound run on unheard, the places would be 175.7, 142.4, 120.7, 13.5 and 22.9. The flicker is found at frame 120 of RECOVER with 0.867, elsewhere there and in five other videos at 0.06 at most.
- **Rival:** pauses put into a finished film and a source that was halted while the film was made predict the same. Switched off while running on is excluded.
- **Failed on the way:** the first two forms of the second check cut the silences out and counted pulses through. The first took the opening silence for a pulse. The second lost step after the third pause.
- **Could not see:** whether the left channel goes on in the same way.
- **Raw results:** `pauses.txt`, `picture_pauses.txt`, `spot.txt` and `lead_check.txt` in `analysis/crimp-page/`

### What is under the repeated pieces of GOLDEN's sound?
A Windows event log, the file in which Windows notes what its parts do. It was opened as sound, its pitch was raised, and the result was cut and pasted.

**Question:** which program made the repeats in [[golden#the-sound|GOLDEN's sound]], and what does the sound hold without them?

- **Date:** December 24, 2026. **Status:** run once, step by step. The kind of file: proven. The program: very likely SoundTouch, the method in Audacity.
- **Inputs:** GOLDEN's WebM copy; the source code of Audacity 2.1.2, read as text; public names of Windows event sources and 41 Windows error texts.
- **Method:** the pieces were followed one by one and laid back over each other. The rate of values was found from narrow dips and peaks. The values from 0 to 255 that give this wave were then calculated. Of all lists that fit, the one with most zeros was taken. Criteria were written before each step, and changes are dated.
- **Run:** `sh analysis/golden-source/run.sh PYTHON EMPTYFOLDER`. The list of steps has been run once from an empty folder: the same decoded values and matches, and differences of 0.01 or so in most fitted figures. The first list of names came out with 1,016 places, not 395; no result rests on it.
- **Result, repeats:** pieces of 1,615.85 samples, each moving on by 506. The first squared and divided by the second is 5,156 to 5,161. SoundTouch with Audacity's settings gives 5,160 if the pitch was raised 3.193 times. The length of the sound is then unchanged.
- **Result, rate:** 171.485 values a second without the repeats, 53.700 before the pitch was raised. [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|Later measured]] as 171.474.
- **Result, content:** 682 beginnings of event log records. Of 578 distances between them, 575 are multiples of 8, as the format requires, and in 405 of 486 neighbors the record number rises by one.
- **Second check:** `lead_check.py` looks in the finished list of values for words the first programs did not contain. Every event log stores them in its records:

| Words | Misfit in byte values | Best of 300 shuffled orders of the letters | Places |
| --- | --- | --- | --- |
| "Microsoft-Windows-AppReadiness/Operational" | 0.7 | 10.5 | 565 |
| "Microsoft-Windows-SettingSync/Debug" | 1.0 | 9.6 | 103 |
| "http://schemas.microsoft.com/win/2004/08/events/event" | 1.8 | 16.9 | 7 |
| "EventRecordID" | 1.0 | 5.7 | 21 |
| Seven shorter names of fields, such as "TimeCreated". For the shortest the shuffled letters fit almost as well | 1.0 to 1.8 | 1.8 to 3.7 | 15 to 23 each |
| The 16-byte identifier of AppReadiness, which is not text | 4.6 | 34.6 (of 2,000) | – |
| Eight words of similar length from other kinds of file | 4.4 to 19.6 | 2.4 to 17.1 | none |

::image analysis/golden-source/golden-event-log.png | Above: part of a Windows error text in the sound. The gray wave does not pass through the letters, because the fastest alternation was filtered out of it; the calculation restores it. Below: the beginnings of 18 records in a row, with rising numbers, as read, with errors of one or two

- **Controls:** at rates 0.5 to 2% off, no record is found. "This network connection does not exist." is read at 85 places with an error under 2 bytes; its shuffled letters never come under 18.6.
- **Blocks:** an event log is divided into blocks that begin with "ElfChnk", and the first record follows 512 bytes later. Something close to these letters stands at 17 places. At 13 of them a record begins exactly 512 values on, and at no other distance from 40 to 3,000 (`analysis/golden-page/chunk.py`). The letters alone prove little: they are read with an error of 3.68, and the best of 300 other orders with 3.98.
- **Read again from the video:** `analysis/golden-page/example.py` cuts out one place of the sentence and lays the pieces back itself. The error is 4.3 bytes, and 16.4 for the best of 10,000 shuffled orders. It uses the known rate, the known place and the first program's calculation.
- **Errors of reading:** most letters are one to three too high or too low. They are the same at most places, so averaging the 85 readings of the sentence does not improve it.
- **Rivals:** another file that contains the same names would not have numbered records at distances that divide by 8. A larger file with a whole log inside it, such as a copy of a disk, would look the same and is not excluded.
- **Failed on the way:** the prediction that the sound lists the colors of the picture; the first test of the rate; the first marks for names and record lengths; an attempt to read the date, which is withdrawn. The first run of `lead_check.py` printed no misfits because of missing values.
- **Later result:** [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|a better filter]] gives 832 records and shows two logs.
- **Could not see:** exact bytes, the date of the log, and the order of the cuts. An event log can hold the name of a computer or a user. None was looked for, and the values read are not kept here.
- **Raw results:** the `.txt` files in `analysis/golden-source/`

### Can HOLDOUT be read without the poem?
Yes. A solver that is given no word of the poem agrees with the published reading at 97.5% of 1,560 characters. Eight capitals, q and z come out wrong. This was the third solver, and the first of the three failed its criterion.

**Question:** does the sound of [[holdout|HOLDOUT]] give the same text to a program that does not know the poem?

- **Date:** December 26, 2026. **Status:** criterion set beforehand; run once on pieces that the solver had not been given.
- **Not blind:** three attempts were made. The first, on December 24, put 53% of the letters into listed words, where 80% was required. The second, a cruder solver with groups of three characters, agreed with the published reading at 73.4% (December 26). The third is the one used here. It was tried on pieces 901 to 2,460, without a criterion, and reached 97.8%. Only the run on other pieces is graded.
- **Inputs:** HOLDOUT's sound; the texts of [[azo|AZO 1 and 4]] and [[neo|NEO]] as read from the videos, for the statistics; AZO 0, 2 and 3 for the control.
- **Method:** the pieces are grouped by likeness and numbered in the order in which they appear. A search assigns a letter or the space to each number, and keeps the assignment whose groups of four characters are most frequent in the three books. 12 starts of 60,000 steps.
- **Run:** `python3 solve_holdout.py HOLDOUT.webm text.txt` in `checks/holdout/`, with the six books in the folder.
- **Result:** pieces 3,001 to 4,560: 97.5% agree, upper and lower case counted as one (criterion 95%). 24 of the 34 noises are read as published. The other ten, B, I, V, A, T, W, S, H, q and z, fill 39 places. "bureaucracy belated" and "at a cost and" are read without an error.
- **Controls:** the same pieces in random order agree at 2.1% (30% allowed). Ten passages of the three other books, disguised in the same way: 9 reach 95% (7 required), and one fails entirely, at 23.3%.
- **Failed checks:** none in this run. The criterion of the first attempt could not have been met: the published reading itself has 56.6% of its letters in words of that list, because the noises mark no line ends and words run together there.
- **Could not see:** another text. HOLDOUT repeats one text, so the graded pieces are other sound with other breaks, but the same words. The ten noises above still need the context or the known poem.
- **Raw results:** `CHECKS-no-poem.txt` and `solve_holdout.txt` in `analysis/holdout-page/`

### What are HOLDOUT's one-second pieces, and do they hold anything?
HOLDOUT's noise is a text. Each second stands for one character, and together they spell [[poem|the poem]] of FEND, FOND and MAX TEND, about eight times over, with two passages that those three do not have. The sound was joined from 23 numbered files in the order of their names, so file 10 comes before file 2. The noises were very likely cut from [[test-log-files#which-file-was-holdout-cut-from|an Unreal Engine file]].

**Question:** are the pieces of [[holdout|HOLDOUT]] a computer or sound file replayed at 5,000 values a second, and what do they hold?

- **Date:** December 24, 2026. **Status:** the text: proven, and checked by a second program. The order of the blocks: proven. The source of the noises: not identified. The steps were run singly.
- **Inputs:** `HOLDOUT.webm`, the copy of [[reset-strange-yd|RESET STRANGE YD]] from Vimeo, 581 soundtracks for the searches, and `analysis/poem/poem.txt` for the comparison.
- **Method:** criteria were written before each step, and several were changed on the way. The edges of the pieces were found from jumps in the wave. Every piece was compared with every other, and equal ones were grouped and averaged. The row of groups was tested as a text. The averages were read at 5,000 values a second and compared with sounds stored in several number formats.
- **Run:** `bash analysis/holdout-file/run.sh WORK PYTHON TORCHPYTHON`
- **Result, pieces:** a piece lasts 44,106.129 samples, or 1.000139 seconds. The first 5,495 pieces are copies of only 34 different ones: 24 small letters, 9 capitals and the space.
- **Result, text:** all 5,495 follow one text of 708 characters. It is the poem without punctuation and line ends, with "the bureaucracy belated" and "at a cost and" added. 18 single characters are missing and the text jumps four times. These 22 breaks stand 237 to 241 pieces apart, so the sound consists of 23 blocks of about 239 seconds.
- **Result, order of the blocks:** along one unbroken text the blocks have the numbers 0 to 22, and block k begins at character 240 × k, within 2. They are played in the order 0, 1, 10 to 19, 2, 20, 21, 22, 3 to 9, which is the order of the numbers sorted as text. All four jumps follow from this, and at every one of the 22 joins exactly one character is missing. Very likely 23 numbered files were joined by name. This was seen while the breaks were listed and not predicted. A second program then tested it with its rule fixed beforehand: all 23 blocks fit; of 100,000 random orders the best fits 8, the order as played 2, and numbers from 1 to 23 fit 13.
- **Result, format:** likely 16-bit numbers opened as single bytes, one byte at a time. [[test-log-files#which-file-was-holdout-cut-from|A later test]] showed two channels and, very likely, an Unreal Engine file inside. All noises were cut one after another from one long sound, in the order a to z, then A to Z ([[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|later test]]). The noise of a letter then has nothing to do with the letter.
- **Controls:** a key fitted on half of a turn holds in the other half in 99.4 and 100% of places. With the words of the poem shuffled 36 to 41% is reached. RESET STRANGE YD, read by itself, gives the same character in 5,495 of 5,495 seconds.
- **Second check:** `lead_check.py`, written apart, groups the seconds in its own way and finds 34 kinds. A piece agrees with its own kind at 0.978 or more and with the next kind at 0.203 at most. The key was taken from seconds 1 to 100 only. It fits the poem at 1.00, and 200 poems with shuffled words at 0.37 at most. Used unchanged on all other seconds it gives readable English, with both added passages, and 65 of the poem's 67 longer words; spelled backward none. In the first run the poem had been prepared with spaces at the line ends and in place of brackets, and did not fit.
- **Rival:** a chance pattern in noise, which would not repeat 34 pieces and would not read as a text that was already known from three other videos.
- **Failed checks:** a solver that was not given the poem also read it, but put 53% of the letters into known words where 80% had been asked. A decoder test for two telephone formats failed on this project's own sounds and was withdrawn. Single bytes of the noises could not be read.
- **Could not see:** the sound from which the letters were cut, why each join lacks one character, and a sound for commas, periods or line ends, if there was one. The averages were found in no soundtrack at ordinary speed except these two.
- **Check of every letter, December 24, 2026:** the longer text has 587 letters. Each was looked up in the sound with the ten letters on either side. Every such stretch of 21 occurs without an error at least five times, and at most eight (`analysis/poem-page/holdout_letters.txt`).
- **Raw results:** `CHECKS.txt`, `text.txt`, `letters.txt`, `key.txt`, `formats2.py` and `lead_check.txt` in `analysis/holdout-file/`; `join_order.txt`, `lead_check.txt` and `order4.txt` (superseded) in `analysis/holdout-page/`

## Dates, accounts and video files

### Which played files hold uncompressed pictures: HULL, BROAD, BRILL 49999, BRINE or ⊕BELT?
BROAD does: two uncompressed icons of Microsoft Silverlight, 48 × 48 and 16 × 16 pixels, are played at 29:29. None was found in HULL, BRINE and the readable sounds of ⊕BELT. For BRILL 49999 and the unidentified third of BROAD the question stays open.

**Question:** do the files played in [[hull|HULL]], [[broad|BROAD]], the long [[brill-49999|BRILL 49999]], [[brine|BRINE]] and [[belt|⊕BELT]] contain pictures stored without compression, as [[lock-sound|LOCK's]] do? [[test-log-files#are-there-uncompressed-pictures-in-the-files-played-in-hull-broad-brill-49999-brine-and-belt|An earlier test]] had recognized none and left undrawn places undecided.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; the rule was changed twice on training and control material, before any place in the five videos was judged. The icons in BROAD: proven.
- **Inputs:** the soundtracks; the genuine files already identified in BROAD, BRINE and BRILL 49999; LOCK; programs, icons and photographs for training and controls (`sources.txt`). No program was run.
- **Method, files:** the bytes that are played were compared with the places at which the genuine files store pictures.
- **Method, sound:** in windows of 1,024 to 262,144 values, for 1 to 4 values a pixel, the row lengths at which neighboring rows are most alike were sought, up to 8,192 values. A rule learned from genuine programs and pictures then separated pictures from tables. Its limit lets one place in 2 million values of code and tables pass.
- **Run:** `run.sh` in `analysis/file-pictures/` lists the commands. Written afterward; not run from start to finish.
- **Result, BROAD:** `Silverlight.ConfigurationUI.dll` stores two icons of 32 bits. The larger is heard from 29:29.1 to 29:31.2, the smaller from 29:31.3 to 29:31.5. Their place was calculated from the bytes before and after them.

| Compared with the sound at the calculated place | 48 × 48 | 16 × 16 |
| --- | --- | --- |
| The genuine icon | 0.696 | 0.710 |
| The same in the MP4 of BROAD 5, compressed separately | 0.695 | 0.712 |
| Upside down; mirrored | 0.431; 0.451 | 0.449; 0.504 |
| Rows in 1,000 other orders, best | 0.386 | 0.493 |
| The icon at 2,000 other places of the sound, best | 0.162 | 0.348 |

- **The picture:** the drawing from the sound alone shows the blue Silverlight emblem with its opening and its light ribbons. At 16 pixels only the outline is clear.
- **Result, genuine bytes:** 25.3 million different bytes of eight files are played. Apart from the two icons and one bitmap of a single pixel, none belongs to an uncompressed picture that the files list. The rule, which does not know the lists, passes two places in them: the 48-pixel icon and a table of addresses in `agcore.dll`.
- **Result, sound:**

| Sound | Values read | Smallest picture that would be found, at 4, 3, 2 and 1 values a pixel | Places over the limit |
| --- | --- | --- | --- |
| BRINE, 16 videos | 14.5 million | 24, 32, 64, none | 0 |
| HULL, both sides | 74,430 | 24, 32, 64, 64 (loud end: 24, 64, 64, 64) | 0 |
| ⊕BELT, 313 sounds with a steady rate | 1.56 million | 24, 32, 64, 64 | 0 |
| BROAD | 14.7 million | none at its usual quality | 46 |
| BROAD above 520 Hz | the same | none at its usual quality | 4 |
| BRILL 49999, two sides, two rates | 19.6 million | none at its usual quality | 93 |

- **The 143 places** were all drawn. They are steady tones, slanted lines and tables. None shows a form.
- **Usual quality:** the values heard resemble the known bytes at 0.99 in BRINE, 0.51 in BROAD, and 0.47 and 0.05 on the two sides of BRILL 49999 (middle values).
- **Control, code and tables:** 1 place in 26.3 million clean values of nine other programs, a table; none in 12.2 million played and compressed as in BRINE.
- **Failed checks:** five criteria were not met. In BRILL 49999, 93 places passed where at most 60 were allowed. In LOCK 4 of 9 icons were named (256, 96, 32 and 24 pixels), where five and the one of 192 were asked. In `DOOM3.exe` all 6 icons of 32 bits from 32 pixels on were named, but none of 30 pictures with 1, 4, 8 or 24 bits. BROAD's 48-pixel icon was missed in the sound, and again above 520 Hz. The rule found it only in the genuine bytes.
- **Changed on the way:** the first rule could not separate icons from tables. The second used two numbers that mean nothing in sound. The reading above 520 Hz was added after the icon had been missed. LOCK and `DOOM3.exe` served to find these faults and are not fully independent.
- **Could not see:** compressed pictures, of which Qt5WebKit.dll in BRINE holds many (133 headers of PNG files are played); pictures with numbered colors or under 8 bits; pictures under the sizes stated; the ⊕BELT sounds without a steady rate, and 26 shorter than 1,100 values. Only 39 of the 313 are long enough for a whole picture of 48 × 48 at 4 values.
- **Raw results:** `CHECKS.txt`, `played.txt`, `broad_icon.txt`, `broad_icon_mp4.txt`, `k1.txt` to `k4.txt`, `quality.txt`, `training.txt` and the `pass-` files in the same folder

::image analysis/file-pictures/broad-icons.png | The two icons in BROAD's sound, each above the same icon in the genuine file. The first four columns are the four values of a pixel

### Are there uncompressed pictures in the files played in HULL, BROAD, BRILL 49999, BRINE and ⊕BELT?
None was recognized. [[test-log-files#which-played-files-hold-uncompressed-pictures-hull-broad-brill-49999-brine-or-belt|A later test]] found two icons in BROAD that this one had missed. The regular places drawn here are tables, tones and noise.

**Question:** do rows of 16 to 2,048 pixels, of 1, 3 or 4 bytes each, lie in the restored values?

- **Date:** December 25, 2026. **Status:** run once; undecided for places that were not drawn.
- **Inputs:** both sides of [[hull|HULL]]; the left side of [[broad|BROAD]]; both sides of [[brill-49999|BRILL 49999]] at 2,400 and 5,000 values a second; 16 sounds of [[brine|BRINE]]; 308 sounds of [[belt|⊕BELT]].
- **Method:** the likeness of each row with the next, on differences between neighboring pixels, against the same values in shuffled pieces of 64. Listed places were drawn beside a second width.
- **Run:** `icons.py` with `planted`, `hull`, `broad`, `brill`, `brine` or `belt`, and `seam.py`, in `analysis/second-sound/`
- **Result:** no icon or texture. BRILL 49999 shows rows of 476 values, seven times the 68 bytes of its known table.
- **Controls:** 6 of 8 planted public icons were found, 6 asked. One of the six was counted after the size of the icon had been corrected.
- **Rival:** a gliding tone looks like a curved picture (⊕BELT 22 at 30.18 seconds). `seam.py`, written after this had been seen, compares the step between rows with that inside them: 1.16 there, 1.76 or more in pictures.
- **Changed on the way:** the first version found 3 of 8 and was replaced before any real sound was read.
- **Could not see:** compressed pictures. At most 48 places of each sound were drawn, of up to 277 listed.
- **Raw results:** `icons_*.txt` and `seam.txt` in the same folder

### Who changed the speed of the videos, the creator or YouTube?
Very likely the creator's side for BROTHER, HARVEST, DUAL, ⊕BELT and the disputed YouTube works made at 25 frames a second, and likely for BRINE and FOND. Likely YouTube for LOCK, RELOCK and BRILL 49999.

**Question:** many pictures were [[true-sizes|made at one speed and saved at another]]. Was that done before the upload, or by YouTube when it made its copies?

- **Date:** December 24, 2026. **Status:** run once; not checked by a second program. [[fond|FOND]]: likely the creator's side.
- **Inputs:** `probe.tsv` in `analysis/file-habits/`; BRINE 0 to 15 and DUAL 5 and 9 as WebM and MP4; the LOCK and BRILL pictures of 2022; the format lists of about 45 public YouTube videos, most by others.
- **Method:** the criteria were written first. The rates YouTube offers were compared with the rates uploaded. Four rules for leaving out frames, and a fifth added later, were laid on the videos. Two videos that show their picture number were read by eye.
- **Run:** `two_formats.py`, `dual_gaps.py`, `list_formats.py`, `heads.py` and `rules.py` in `analysis/speed-origin/`, in this order. Each gives its command in its first lines.

| Works | Change | Who | Certainty |
| --- | --- | --- | --- |
| LOCK, RELOCK, BRILL 49999 | 38 to 30 | YouTube | Likely |
| BRINE | 55.5 to 30 | Before the upload | Likely, after a later test |
| BROTHER | 23 to 30 | Before the upload | Very likely |
| DUAL, ⊕BELT | 15 to 30 | Before the upload | Very likely |
| HARVEST | 14 to 15 | Before the upload | Very likely |
| FOND | 4 to 30 | Before the upload | Likely |

- **Below 30:** YouTube kept every rate that could be measured: 10, 12, 15 and 25 in videos of these channels, and 6, 14.29, 14.985, 18, 21, 23 and 24 in others.
- **Above 30:** an upload at 40 is offered at 30. Uploads at 41 to 59 are offered at half their rate in small formats. One such copy was made on February 14, 2017. By this rule 38 becomes 30, and 55.5 becomes 27.75, not 30.
- **Frames kept:** LOCK keeps the first picture that falls on each place (likeness 0.99997; with the nearest picture 0.968). YouTube's copies of two counted videos agree with that rule. BRINE follows the rule of the program ffmpeg 2.8 (0.982 to 0.996; other rules at most 0.89).
- **Controls:** in [[bring|BRING]], sent at 30, WebM and MP4 agree in 97.4% of the frames that can be told apart; in BRINE, in 99.95%.
- **Failed checks:** three uploads between 31 and 40 were wanted and one was measured. The counted video at 1,000 a second fits only by way of 60 a second. Two videos titled 50 and 48 are offered at 30.
- **Changed after looking:** the rule "first picture kept" was added after the video at 40 was seen. A description of ffmpeg's `fps` filter was corrected from its source.
- **Later result, December 25, 2026:** for BRINE [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|a later test]] could not exclude an old ffmpeg used by YouTube. "Before the upload" is therefore only likely for BRINE.
- **Rivals:** for LOCK, a program of the creator that keeps the first picture. For BRINE, a different treatment of tiny videos by YouTube in May 2016.
- **Could not see:** YouTube's copies of uploads between 31 and 40 made in 2015 or 2016; uploads under 6 a second; tiny uploads above 30; Twitter's rule. YouTube refused one request; three more were made before this was noticed, and then none.
- **Raw results:** `CHECKS.txt`, `outside.tsv`, `heads.tsv`, `outside-pictures.txt`, `two_formats.txt`, `dual_gaps.txt` and `rules.txt` in the same folder

### Were any of the videos made with Shotcut?
[[brine|BRINE]] plays a file that comes with the video editor Shotcut. No trace of the program was found in the videos. In eight works whose speed was changed, Shotcut did not make the change. For most other videos the copies held cannot answer the question.

**Question:** does any video show what Shotcut 15.09 to 16.05 does to picture or sound, and other programs do not?

- **Date:** December 24, 2026. **Status:** run once, the main script twice with the same output; not checked by a second program. No change of speed by Shotcut in LOCK, RELOCK, BRILL 49999, BRINE, BROTHER, FOND, DUAL and ⊕BELT: very likely. Other videos: open.
- **Inputs:** one mean color for each frame of the videos whose speed was changed; the LOCK and BRILL pictures of 2022; `measures.tsv` and `probe.tsv` in `analysis/file-habits/`; source code of Shotcut, MLT (the library inside it) and FFmpeg, read as text (`sources.txt`). Neither Shotcut nor an old ffmpeg was run.
- **Method:** the criteria were written first. When a video of F pictures a second is saved at f, Shotcut shows picture i × F/f + 0.5, rounded down. Its arithmetic also misplaces some repeats by one frame. Both were compared with the videos. One sound channel, or sound and picture of different length, excludes a plain export.
- **Run:** `speed_rule.py`, `one_way.py`, `old_ffmpeg.py` and `by_product.py` in `analysis/shotcut/`, in this order. Each gives its command in its first lines.

| Videos | What was compared | Shotcut's rule | Best other start |
| --- | --- | --- | --- |
| LOCK | Likeness to the 2022 picture | 0.968 | 0.99997 |
| BRILL 49999 | The same | 0.973 | 0.987 |
| BRINE, 16 videos | The same | 0.70 to 0.89 | 0.98 to 0.996 |
| BROTHER | Color changes on a frame that should be a repeat | 12 to 31% | under 1% |
| FOND | The same | 100% | under 0.1% |
| DUAL, ⊕BELT | The same | 98 to 99% | under 0.1% |

- **Disputed works made at 25 pictures a second:** they follow the rule without the misplaced repeats. RUN has none of the 2,293 due. GEN is too noisy, and one clip of SECOND has too few changes. DIFF fits only if moved by one frame.
- **HARVEST:** fits Shotcut's rule, and that of ffmpeg 2.8 and 3.4 equally. Its sound has one channel, which a plain Shotcut export does not write.
- **Controls:** 24 videos made by this project were each fitted without error by their own rule. Seven of eight community videos pass the marks of the sound, so passing is no sign of Shotcut.
- **Changed after looking:** a limit of 0.1% was replaced by a comparison with the best start. The rule of older ffmpeg versions was added.
- **Found on the way, not planned:** the rule of ffmpeg 2.8 and 3.4, calculated from its source, fits every file tried whose speed was changed, except LOCK, RELOCK and BRILL 49999. BROTHER 16 to 31, DIFF and GEN fit when moved by one frame. **Added later:** YouTube [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|very likely did not]].
- **Could not see:** videos without a change of speed; a speed changed by another program after Shotcut; closed video editors.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/shotcut/`

### Posting times inside tweet numbers

The long number of a tweet contains the time when it was sent. This test used those numbers to see how two series were posted. One program sent the clips one after another and never tried a failed one again, which explains the missing numbers.

**Question:** how were the tweets posted, and what happened at the missing numbers?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** list `tweets`: 13,805 DEPTH tweets in `analysis/tweets/depth.json`, and the first NIL tweets in `analysis/tweets/nil.html`.
- **Method:** read the millisecond in each number, for the tweet and its video. Compare the pause at each skipped number with the usual pause nearby.
- **Run:** `python3 -I analysis/tweets/timing.py analysis/tweets/depth.json analysis/tweets/nil.html` and `python3 -I analysis/tweets/gaps.py analysis/tweets/depth.json analysis/tweets/nil.html transcripts/nil.txt`
- **Result:** no upload began before the last post had finished. The pause is double at all 117 single gaps in DEPTH and at 93 of 95 in NIL. The other two are longer: 2.29 times the usual at 4833, and 1,214 seconds at 3033. That one falls where the script itself stopped. The next pause is 4 hours 24 minutes, and the usual pause drops from 62 seconds to 43. (This first said all 95. A second count, `analysis/diagrams-words/lead_check.py`, agrees with 93.) No double pause falls anywhere else. 171 DEPTH and 102 NIL numbers are missing. 124 DEPTH clips last 2,000 ms and 13,681 last 2,301.
- **Could not see:** why a post failed.
- **Raw results:** `timing.txt` and `gaps.txt` in `analysis/tweets/`

::evidence analysis/tweets/gaps.py | the pauses
::evidence analysis/tweets/timing.py | the times

### Were the missing tweets ever online?

This test compared the account's own count of its tweets with the clips that are known. At least 97%, 90% and 81% of the missing clips in three periods, of MUL, NIL and DEPTH, were not online when the count was saved, so they had failed or been deleted by then.

**Question:** at a missing number, was a clip online that nobody saved?

- **Date:** December 23, 2026. **Status:** Repeated. The sums were checked by a second reader.
- **Inputs:** five saved profile pages and 48 saved tweets in `sources/web-finds/twitter-wayback/`, the clip lists, `transcripts/nil.txt` and tomasfra's composite of DEPTH.
- **Method:** the rise of the count between two pages, less the clips known from that time.
- **Run:** `python3 -B analysis/twitter-pages/counter.py` and `python3 -I analysis/twitter-pages/deletion_window.py`
- **Result:** at most 3 of 107 missing clips of MUL and NIL were online on April 11, 2016, 62 of 637 of NIL on June 6, and 47 of 251 of DEPTH on July 27. SECOND has 5,812 clips and 15 skipped numbers, one of them new. STRAND has 198 clips. LEE has about a thousand more tweets than numbers; these include the unnamed clips of March 13, 2016.
- **Could not see:** a clip posted and deleted before the count was saved. For SECOND 981 and 1191 that leaves under three minutes, for the other skips up to five and a half hours.
- **Raw results:** `counter.txt` and `deletion_window.txt` in `analysis/twitter-pages/`

::evidence analysis/twitter-pages/counter.py | the count

### Were NIL's gaps already there in June 2016?

A transcript of NIL by tomasfra was saved by the Wayback Machine on June 26, 2016, less than two weeks after the series ended. It is identical to the transcript used by this project, and has blanks at the same missing numbers.

**Question:** could NIL's missing clips have been deleted long after they were posted?

- **Date:** December 23, 2026. **Status:** Run once.
- **Inputs:** `sources/web-finds/tomasf.se/20160626220952_nil_.html` and `transcripts/nil.txt`
- **Method:** compare the two character by character, and the blanks with the numbers missing from the saved tweets.
- **Run:** `python3 -B analysis/history-pages/nil_2016.py`
- **Result:** all 30,663 characters agree. In numbers 0 to 6423, where tweet times are held, both have 102 blanks, at exactly the 102 missing numbers.
- **Could not see:** a clip deleted before tomasfra read the series.
- **Raw results:** `analysis/history-pages/nil_2016.txt`

### Did DEPTH go straight on in November 2016?

DEPTH stopped in July 2016 and resumed in November. The account's count shows that it first repeated numbers 28154 to 28512.

**Question:** at which number did the November run of [[depth|DEPTH]] begin?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** the profile pages of July 27 and December 8, 2016, and the composite of DEPTH.
- **Method:** compare the rise of the count with the clips from each possible start.
- **Run:** `python3 -B analysis/twitter-pages/counter.py`
- **Result:** the count rose by 1,845. From 28154 there are 1,844 clips, and from 28513 only 1,485. A tweet and a Reddit post of November 14 agree with the lower start.
- **Could not see:** why the numbers were repeated, or whether the repeated clips were the same.
- **Raw results:** `analysis/twitter-pages/counter.txt`

### Do seven short recordings change the pause before NIL's tweets?
Yes. Before the seven characters with the shortest recordings the pause was longer by about a tenth of a second, as mnat published. On YouTube the pause follows the length smoothly.

**Question:** mnat published that 1, 4, 8, 9, F, V and X form a group of their own in the times of [[brill|BRILL]], [[season-17|season 17]] and [[nil|NIL]]. This project had found no such group. Which is right?

- **Date:** December 25, 2026. **Status:** run once. The marks for each part were written before it, those for the later parts after the first results.
- **Inputs:** the times of the uploads and tweets of 6,322 NIL clips, in thousandths of a second; the upload times of BRILL and season 17; three clips of each character.
- **Run:** `seven.py`, `seven_twitter.py`, `seven_group.py` and `seven_youtube.py` in `analysis/mnat-round13/`
- **Result, the set:** the seven are exactly the seven shortest recordings, 1.48 to 1.67 seconds against 1.71 and more. This project had taken the end of the sound at 0.002 of full height, which cuts off the quiet end of the A and counts it among the short ones. At 0.001 and 0.0005 the seven stand apart without error.
- **Result, NIL:** from the last tweet to the next upload all seven have 49 to 105 thousandths of a second more than usual, and the other 29 at most 5 more. None of 20,000 random sets of seven lies as far off.
- **Result, found without the list:** in each half of NIL the seven characters with the longest pause are these seven.
- **Result, step:** a step between the seven and the others lowers the error for left-out characters by 86% against a straight line. With pauses within one second of the usual the step is 0.153 seconds; mnat has 0.145.
- **Result, BRILL:** the length explains 84 to 87% of the differences between the characters (mnat: 84.2%). A step makes the prediction worse, by 4 to 6%. In season 17 it is worse by 3 to 9%.
- **Failed checks:** with the old limit of 0.002 no measure separated the seven. mnat's likeness of 0.9928 for BRILL was not reached (0.97 at most, for groups of equal length).
- **Could not see:** why the program waited longer before short recordings on Twitter.
- **Raw results:** `CHECKS.txt` and the `.txt` files of the same names

::image analysis/mnat-round13/seven.png | Each point is one character of NIL: the length of its recording, and the pause before its upload against the usual pause. The seven stand apart

### Pauses at BRILL's missing numbers

On Twitter a skipped number leaves a double pause. This test looked for the same on YouTube, in BRILL. Pauses are usually longer at missing numbers, but long pauses occur in many other places too, so one alone proves little.

**Question:** did YouTube uploads also pause at the missing numbers?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** the BRILL rows of `analysis/videos.csv`.
- **Method:** compare the time between uploads with the usual time nearby.
- **Run:** `python3 -I analysis/tweets/youtube_gaps.py analysis/videos.csv`
- **Result:** the usual pause is 21 seconds. At 108 single gaps the pause is 1.48 times the usual one, and its middle value is 33 seconds. But 1,413 pauses are over 2.2 times the usual, and only 19 are at a missing number, so a pause alone proves little.
- **Could not see:** exact times. YouTube's are to the second, and 1,118 videos are out of order.
- **Raw results:** `analysis/tweets/youtube_gaps.txt`. The 33 seconds is not in it. It was worked out from the same table.

::evidence analysis/tweets/youtube_gaps.py | the test

### Why do the BRILL files change at 21002?

The saved BRILL videos are coded differently from number 21002 on. This test asked whether the creator changed something. The difference is only which of YouTube's copies was downloaded; the videos themselves did not change.

**Question:** the saved [[brill|BRILL]] files are coded differently from 21002 on. Did YouTube change something, or did the creator?

- **Date:** December 23, 2026. **Status:** Run once. Criteria were written first. One control was added before decoding, and one measurement after looking.
- **Inputs:** all 29,158 BRILL files up to 29273, the other 48,259 numbered files of the first channel, 440 other saved videos, and two copies of the last hundred BRILL videos.
- **Method:** read every file's headers. Compare dots, background, sound length, loudness, noise and clip start in 1,000 videos on each side of the step and of five other places. Compare with later uploads saved in the earlier format.
- **Run:** `run.sh` in `analysis/brill-coding/` lists every command. The steps were run one at a time, not through the script.
- **Comparisons:** 9. A change over 3 times the largest at the other five places counts.
- **Result:** neither changed the videos, as far as can be measured. Up to 21001 the files are YouTube's format 18, one file with picture and sound. From 21002 they are separate picture and sound copies, joined by the download program. The step is clean, with no pause in posting.
- **Second check:** 100 BRILL videos posted on March 9, 2016, survive in format 18. All 100 have the same headers as the files up to 21001. Their dots (7.58 found, 7.58 expected) and sound (no difference) match too.
- **Passed the limit:** 5 comparisons: dots found, sound length, loudness (by 0.002 dB), noise and clip start (by 0.5 ms). The format explains them.
- **Also found:** the format goes by date in every series. All saved first-channel videos from December 25, 2015, to February 20, 2016, 10:46 UTC, are format 18. Backgrounds are practically exact in both formats. Strong dots keep about 11% of their color before 21002 and 66% after.
- **Picture:** rows 22 to 30 show nothing that is not in the 2022 picture (`picture.png`).
- **Changed after looking:** made-up control dots did not lose color as real ones do, so dot color was measured on real files instead.
- **Could not see:** why the format changed. YouTube may not have offered separate copies for videos of those dates, or the downloader's setup changed between runs.
- **Raw results:** the `.txt` files, `brill-fields.tsv.gz` and `last-hundred-fields.tsv` in the same folder

### The second channel's dates, and its link to the first

This test checked how the second channel is tied to the first, and when its videos were posted. The first channel's own page linked to the Google+ page that led to the second channel, so the link does not depend on anybody's word. Two of the community's dates were corrected.

**Question:** does the Google+ page that pointed to the [[second-channel|second channel]] belong to the first, are the community's dates right, and does a single video usually come before a series?

- **Date:** December 23, 2026. **Status:** Run once. The community had noticed the single videos first, so that count tests an idea that came from the same data.
- **Inputs:** saved pages of the first channel and of Google+ (`sources/web-finds/youtube-wayback/`, `google-plus-wayback/`), the saved Reddit threads, and the dates on the wiki's pages.
- **Run:** `analysis/second-channel-page/measure.py`, parts 5 to 7
- **The link:** the first channel's page, saved on February 19, 2016, links to Google+ account 100522957117354193465, and YouTube's own code on it names that account as an author of the channel. The second channel's saved pages name a different Google+ account.
- **Dates:** Reddit threads show that UPRIGHT was up on January 6, 2017, and MOTH 0 on January 28, each a day earlier than the community has it.
- **Single videos before series:** 11 of the 13 series began within two days after a single video. With the names dealt out at random over the same dates, the middle value is 6, and 11 or more came up in 0.18% of 20,000 tries. The first run gave 5 and 0.09%, before five dates on the wiki were moved to UTC; the numbers are those of the run of December 25, 2026.
- **Could not see:** FOLD, BREADTH, STEM, BROAD, BRING and the numbered videos have no Reddit thread from their first day.
- **Raw results:** `measure.txt` in the same folder

### Who ran the second Twitter account?

This test established when each Twitter account was made, and looked for anything that ties the second to the first. The dates are known to the second. No link between the two was found.

**Question:** when was each account made, and does anything tie the second one to the first?

- **Date:** December 23, 2026. **Status:** Repeated for the dates. **Incomplete** for pace, settings and sound: they were compared by reading, and no script or output was saved.
- **Inputs:** list `tweets`, the pages in `sources/web-finds/twitter-wayback/`.
- **Method:** an account's number holds the moment it was made.
- **Run:** `python3 -I analysis/tweets/accounts.py sources/web-finds/twitter-wayback`
- **Result:** made March 8, 2016, November 25, 2017, and March 27, 2019. A fourth, @unfavorablesem2, was made on March 7, 2022. Nothing ties the second to the first.
- **Could not see:** who made them.
- **Raw results:** `analysis/tweets/accounts.txt`

::evidence analysis/tweets/accounts.py | the dates

### Do the disputed accounts share the accepted ones' file habits?

Programs leave small marks in the files that they make. This test compared the marks of the disputed and accepted accounts. No steady difference or likeness separates them, so the files alone do not say who made the disputed videos.

- **Date:** December 23, 2026. **Status:** Repeatable. The ROOT color test was repeated.
- **Inputs:** list `file-habits`, 719 files, up to 12 videos for each series.
- **Method:** the habits and scoring were written first, in `habits.txt`. The frame jump, exact repeat place, large offsets and ROOT comparison were added after seeing disputed videos.
- **Run:** with `python3 -I`, from `analysis/file-habits/`: `make_list.py`, `probe.py`, `measure.py newing first second twitter1`, `measure.py others OT third twitter2 copy`, `beat.py`, `frame_rule.py`, `score.py`, `step_size.py`, `skips.py`, `root_locus.py`, `root_sound.py`, `extras.py`
- **Result:** 49 planned comparisons, none past p = 0.001. No steady habit separates the accounts. Later checks: the third channel and second Twitter account share a frame-timing mark, and CULLET shares a different one with STEM and MOTH. In CULLET, STEM and MOTH that second mark comes from the shape and not from a change of speed, so it is [[third-channel#speed|no evidence about the maker]]. ROOT holds the same stored picture as LOCUS 12, and [[test-log-files#is-root-locus-12-with-its-colours-changed|only the file's color label differs]].
- **Could not see:** SERN, ZORO, the biomass videos, speeds above 30, and accepted videos from the same years.
- **Raw results:** `measures.tsv`, `scores.txt`, `frame_rule.tsv`, `skips.txt`, `root_locus.txt` and `extras.txt` in `analysis/file-habits/`

### Which repeats are a change of speed?
Many long videos repeat one frame in six. In the works on the disputed accounts that have clear dots the whole frame is repeated, dots included, so they were made at 25 frames a second. In all 12 disputed works with this rhythm that is at least very likely. In LOCUS, STEM, MOTH and CULLET only the color is repeated, so they were not.

**Question:** in which videos is the repeat of one frame in six a change from 25 to 30 frames a second, and in which is it a corner sent twice?

- **Date:** December 24, 2026. **Status:** run once. No change of speed in the four finished videos, and a change in the disputed works with clear dots: proven. In NODE and GEN, which have no clear dots, very likely. AZO and DIFF rest on their text. A corner sent twice: very likely.
- **Inputs:** 340 video files, 45.8 million frames, among them 17 of MOTH's 54 videos. For the other 37, one mean color for each frame.
- **Method:** most videos show a few stray dots on each frame. A change of speed made after the dots were drawn shows the same finished frame twice, with the same dots. A corner sent twice is a new frame with new dots. Overlap = dots in both frames, divided by dots in either. Also measured: the place of the repeat in the six frames, and the size of the picture with and without the repeats.
- **Run:** the commands in `analysis/frame-rate/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, dots:** the median overlap at the repeat is 1.00 in PORT, RUN, CFO, COEF, NODE, GEN, FMI, REVI, SECOND and STRAND, and 0.00 in CULLET, STEM, LOCUS and MOTH. AZO has no dots and DIFF too few. Their text is right only without the repeats. The marks counted in NODE and GEN are smudges left by the compression and not dots (`analysis/dots-survey/CHECKS.txt`), so their overlap adds little.
- **Result, size:** PORT, RUN, NODE, CFO, FMI and REVI fill whole rows without the repeats. GEN has one pixel over.
- **Result, MOTH:** the place of the repeat moves by two from file to file. One list cut into files of a million frames predicts this, because a million divided by 6 leaves 4.
- **Also found:** BROTHER, HARVEST, FOND and DUAL, made at other speeds, repeat whole frames with their dots. No video made at 24 or 23.976 was found.
- **Controls:** videos made by this project give 1.00 when converted after the dots, 0.00 when converted before them, and 0.00 for triangles.
- **Second check:** `second_check.py` counts changed pixels without a rule for dots. PORT: 0.04 at the repeat, 6.5 to 7.2 elsewhere. CULLET: 17.4 at the repeat, 17.4 to 17.5 elsewhere.
- **Third check:** `lead_check.py`, written apart, reads 6,000 frames of each of seven videos. Mean overlap at the repeat: PORT and RUN 0.99, NODE 0.72; CULLET, STEM, LOCUS 3 and MOTH 1 0.00 at every place, although their color stands still most often at one of the six.
- **Corrected:** earlier entries argued that a change of speed would hit corner 3 in one case of five. That is wrong. When 25 frames a second become 30, the program ffmpeg shows the third of six frames again as the fourth, which is corner 3 of an outline 1, 2, 3, 4, 1. (This holds for ffmpeg 9.1, the version that was run. Versions 2.8 and 3.4 [[test-log-files#were-any-of-the-videos-made-with-shotcut|use another rule by their source]].) The dots replace this argument.
- **Changed after looking:** the rule for choosing a speed, twice. A test for MOTH's square was added; it passed reading forward and missed one of two marks backward.
- **Failed checks:** identical frames as a sign of a conversion (3 to 84% in this project's own videos). A test of whether frame 6 returns to frame 1 could not decide LOCUS, most of MOTH and five of the disputed files.
- **Could not see:** a change of speed made before the dots were drawn. None of the 16 works with this repeat is held in both YouTube formats.
- **Raw results:** `CHECKS.txt`, `lead_check.txt` and `results/` in `analysis/frame-rate/`

### Do the videos state two different picture sizes?

One theory says that some videos attack Android phones by giving their picture size twice, with a second value of 0. This test read every size stated in the saved files. Each file states one size throughout.

**Question:** does any saved file have the [[exploits#attacking-phones-stagefright-and-rowhammer|fault that FesterCluck described]]?

- **Date:** December 23, 2026. **Status:** Run once. The WebM reader was tested with sizes changed by hand.
- **Inputs:** 100,184 MP4 files: 77,409 clips of the first channel, 15 other YouTube files, 25 of ⊕BELT and 22,735 from Twitter. Also all 381 WebM files held.
- **Method, MP4:** compare the size in the header of the track with the one in the description of the picture data, and count the descriptions.
- **Method, WebM:** compare the size in the header with every size stated in the picture data, frame by frame.
- **Run:** `python3 -B analysis/history-pages/sizes.py` and `python3 -B analysis/history-pages/sizes_webm.py`
- **Result, MP4:** the two agree in every file, and none has a second description. All are 50 × 50 but one, of 1,280 × 720.
- **Result, WebM:** in 380 files, 795,328 of 80,587,246 frames state a size, and all agree with the header. [[retio|RETIO]] (16 × 16), [[crimp|CRIMP]] and the eight videos of [[clean|CLEAN]] (50 × 50), which were said to have the strongest effect, are among them.
- **Control:** a width changed to 200 in the last key frame was found, in a VP8 and in a VP9 file (`sizes_webm.py --test`).
- **Could not see:** the uploaded files, which YouTube and Twitter converted; the 3GP format; one WebM file by another person, in the AV1 format. In MP4 files a size can also change partway through the picture data. [[test-log-files#is-there-data-in-the-videos-that-players-skip|The unit count]] found no sign of this in the creator's YouTube files.
- **Raw results:** `sizes.txt`, `sizes_webm.txt` and `sizes_webm_test.txt` in `analysis/history-pages/`

::evidence analysis/history-pages/sizes_webm.txt | the WebM files

### Is there data in the videos that players skip?

A video file can hold data that players ignore. This test searched the saved files for such data and found none, apart from notes such as the name of the encoder.

- **Date:** December 23, 2026. **Status:** Repeatable. Run once, with a second reader on 8 files.
- **Inputs:** 98,745 different H.264 files: YouTube and Twitter MP4s and MKV downloads, including those still packed in the RAR.
- **Method:** list every unit of the H.264 stream by type and size, and say where every byte of each MP4 lies. The categories were written first, in `PLAN.txt`.
- **Run:** see the top of `nal.py` and `report.py` in `analysis/video-structure/`
- **Result:** no. No type 14, 20 or 12 units. In the YouTube MP4s, 95% of the video track is picture, 5% length numbers and 0.02% notes, mostly an encoder's name.
- **Check:** ffmpeg gave the same counts on 8 files, and planted units were found.
- **Control:** only 2 unrelated videos. They had none either.
- **Could not see:** FesterCluck's own files, WebM and other formats, and anything inside a picture unit or the sound.
- **Raw results:** `summary.txt` and `files.jsonl.gz` in `analysis/video-structure/`

### Do four statements about lengths, frame rates and upload times hold?
Partly. Four of the 48,250 numbered clips examined have 15 frames a second, where one had been reported. The BRILL videos held do not change in length. Three tweet numbers of lost EL clips fit the pace of the series.

**Question:** do four statements about lengths, frame rates and upload times, made on Reddit from 2016 to 2021, agree with the files?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the headers of 29,159 [[brill|BRILL]] and 48,250 [[original-series|numbered]] files, `analysis/videos.csv`, and the numbers of five [[el|EL]] tweets.
- **Method:** the criteria were written first. Frames, frame rate and length were read from each header. The time of a tweet was calculated from its number.
- **Run:** `headers.py` and `el_tweets.py` in `analysis/reddit-reading/`

| Statement | Result |
| --- | --- |
| [mdw, May 25, 2021](https://www.reddit.com/r/UnfavorableSemicircle/comments/nkm58f/): one numbered clip has 15 frames a second and 60 frames | Four have: ♐41129, ♐269416, ♐479658 and ♐552115. They were posted on April 18, June 12 and August 11, 2015. 48,245 others have 30 a second and 120 frames |
| [BSKillah, February 25, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hjgj/): BRILL videos were shown as 5 or 6 seconds long, later mostly 6 | No change up to 29273: all pictures last 5.00 seconds and all sounds 5.02 to 5.06. For the lost videos it is undecided |
| [SaintNewts, June 23](https://www.reddit.com/r/UnfavorableSemicircle/comments/6j2d54/) and [August 29, 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/6wsl7g/): the tweets of EL 75, 76 and 77, found by guessing numbers | They fit. EL 75 was sent at 05:22:31, 76 at 05:23:14 and 77 at 05:23:56 UTC on March 8, 2016. They lie 8 seconds from the straight line between EL 0 and EL 311, where one step is 42.3 seconds |
| [hiandbye7, February 21, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/46v4tg/): a long pause after BRILL 25053 | Confirmed: from 12:28:03 to 16:31:18 UTC |

- **Also found:** among the EL numbers between 0 and 75 are two at which the program calls for [[letters#the-37th-sound|the 37th sound]], and between 77 and 311 five. The pace is the same in both stretches, 42.2 and 42.3 seconds a number, so these numbers took about their normal turn.
- **Control:** none was needed for the headers. For EL, the times of EL 0 and EL 311.
- **Failed checks:** the statement that there is exactly one such clip, and the change in length.
- **Could not see:** why the four clips differ, and the lost BRILL videos. ♐400074 has no readable count of frames.
- **Raw results:** `CHECKS.txt` (T5, T8), `headers.txt` and `el_tweets.txt` in `analysis/reddit-reading/`

## What archives still hold

### BRILL's 116 gaps

116 numbers are missing from the saved part of BRILL. This test asked whether another collection has them. The collections on archive.org lack exactly the same 116, so the gaps are not a fault of the copy held here.

**Question:** does archive.org have the 116 [[brill|BRILL]] videos that are not held?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** the file lists of two archives held here: `youtube1.7z` and `Unfavorable Semicircle Archive.rar`.
- **Method:** list the numbers from 0 to 29273 that no file name has.
- **Run:** `7z l -ba ARCHIVE | python3 -I analysis/log-checks/brill_missing.py`
- **Result:** both hold 29,158 and lack the same 116 as this project's table.
- **Could not see:** other archives, or numbers above 29273.
- **Raw results:** the command prints them

::evidence analysis/log-checks/brill_missing.py | the test

### The February 2016 list

A list of the original videos was made while the channel was still up. This test compared it with the saved files. Only 3 of 48,262 are missing, so the original series is nearly complete.

**Question:** how many original videos on a list made while the channel was up are not held?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** `sources/web-finds/google-sheets/1v8QMBkjsx_nonbrill_in_number_order.xlsx`, and `analysis/videos.csv`.
- **Method:** compare YouTube addresses.
- **Run:** `python3 -I analysis/log-checks/feb2016_list.py`
- **Result:** 48,262 in the list, 48,259 held. Missing: Qc55Qf6q04k, WyP2iffVoXk and hyvyy9c4pJQ.
- **Could not see:** videos gone before the list was made.
- **Raw results:** the command prints them

::evidence analysis/log-checks/feb2016_list.py | the test

### Thumbnails of lost videos

YouTube sometimes keeps the small picture of a deleted video. This test requested those of 28 lost videos, all of which are gone.

**Question:** does YouTube still have pictures from the lost videos?

- **Date:** December 23, 2026, 09:28 UTC. **Status:** Repeatable, while YouTube answers the same way.
- **Inputs:** the first 28 rows of `analysis/web-lookups/lost.tsv`. **23 are lost BRILL videos and 5 are BRINE videos**, not 28 BRILL.
- **Method:** ask for each address `https://i.ytimg.com/vi/ID/hqdefault.jpg`.
- **Run:** `curl -s -o /dev/null -w '%{http_code}' ADDRESS`
- **Result:** all 28 answered 404, not found.
- **Could not see:** the other 117 rows of that file, and other picture sizes.
- **Raw results:** `analysis/web-lookups/gone.tsv`, written from the record of the session

::evidence analysis/web-lookups/gone.tsv | every address and its answer

### How long did the script wait between two clips?
Each stretch of a series has one fixed wait, which changes at once, between 0.6 and 109 seconds. The setting was likely in whole seconds. A missing number took about 1.5 seconds.

**Question:** how long did the script of NIL and DEPTH wait between two clips, and how long did a clip take that never appeared?

- **Date:** December 25, 2026. **Status:** run once. Exploratory: the pattern was noticed in finished measurements and not predicted.
- **Inputs:** `analysis/tweets/depth.json` and `analysis/tweets/nil.html`, the times at which Twitter received each clip and each post
- **Method:** the wait is the time from one post to the start of the next upload. For a single missing number, two waits are subtracted from the pause; the rest is the time the missing clip took.
- **Run:** `python3 -B analysis/fresh-reader/posting_waits.py`; the picture with `analysis/posting-page/v2/waits.py`
- **Result, DEPTH:** 108.7 seconds from number 0, 43.7 from 2383, 50.5 from 8746, 108.6 from 9700, 60.6 from 9914 and 43.8 from 11209.
- **Result, NIL:** 37.7 seconds from number 0, 60.7 from 2541, 40.7 from 3035, 0.6 from 5264 and 37.7 from 5301.
- **Result, changes:** seven of the nine follow directly after a stop, so the script was likely restarted with another setting. All waits lie 0.5 to 0.8 seconds above a whole number (corrected on December 25, 2026, from "0.6 to 0.8": the wait from DEPTH 8746 is 50.54).
- **Result, missing numbers:** the middle value is 1.61 seconds in DEPTH (117 places) and 1.48 in NIL (94). The shortest are 0.83 and 0.63 seconds.
- **Control:** a posted clip left out by calculation takes 1.47 seconds in DEPTH and 1.62 in NIL. A missing or unreadable file would take almost no time, and is therefore unlikely as the cause.
- **Unexplained:** a few dozen waits about 3 seconds longer, and a rise to 110 seconds at DEPTH 9895 to 9913.
- **Could not see:** whether a post failed late or was deleted afterward
- **Raw results:** `analysis/fresh-reader/posting_waits.txt`

::image analysis/posting-page/v2/waits.png | The wait before each clip, by the number of the clip. Each flat stretch is one setting

### NIL and DEPTH from Twitter's servers

Old pages record the direct addresses of some Twitter videos. This test tried six of them, all of which are gone.

**Question:** do the saved video addresses still work?

- **Date:** December 23, 2026, 08:49 UTC. **Status:** Repeatable, while Twitter answers the same way.
- **Inputs:** six addresses: two NIL videos, two DEPTH videos and **two DEPTH preview pictures**. So four videos were tried, not six.
- **Method:** ask for each.
- **Run:** `curl -s -o /dev/null -w '%{http_code}' ADDRESS`
- **Result:** all six answered 404.
- **Could not see:** the other 20,000 or so. Most DEPTH addresses are in `analysis/tweets/depth.json`.
- **Raw results:** `analysis/web-lookups/gone.tsv`

::evidence analysis/web-lookups/gone.tsv | every address and its answer

### Are the copies that people said they had saved still reachable?
One was recovered, and it holds no lost video. A pack of the second channel's BRILL, deleted from its host, survives complete in the Wayback Machine. It adds 99 sound tracks and 98 preview pictures to 100 videos already held. Every other address either leads to files already held, or no longer gives its file.

**Question:** is any copy that people said between 2016 and 2021 they had saved still publicly reachable, and does one hold a lost video?

- **Date:** December 25, 2026. **Status:** run once. Several services failed during the search, as stated below.
- **Inputs:** the saved Reddit threads and community wiki; about 1,050 posts and 2,100 comments of the subreddit from PullPush, a public archive of Reddit; the 32 known YouTube addresses of lost videos (29 of [[brill|BRILL]], 3 of the original series).
- **Method:** every address of a file host was opened once, without an account. Dead ones were looked up in the Wayback Machine. New files were compared with those held by checksum.

| Copy | Public name | State |
| --- | --- | --- |
| Database of February 26, 2016, 88,282 lines | its_safer_indoors | Gone. The later versions on the community wiki's page "Files" (JSON and MongoDB) are gone too, with no copy in the Wayback Machine |
| 77,442 videos of the first channel | 59ekim | Online. The same file as the one held |
| Second channel in every format, on MEGA | Telespentry | The folders open, and all 208 are empty. Its BRILL part is the pack that was recovered |
| Large archive, on MEGA | Dom | The folders open, and all 45 are empty. The copy at archive.org is complete and held |
| [CAB](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/), MUL and LIMIT | mechaPantsu | Gone |
| Newing BROTHER, and DEPTH's sounds | hellajt | Gone |
| LOVE as MP4, FLV and 3GP | Fiddlerblue | Gone |
| Program that downloads the tweets' videos | KingRodian | Online. It holds no videos |
| Videos and programs | tomasfra | The whole folder is gone from the site. SQEN and most pictures are held |

- **The recovered pack:** `BRILL_series.zip`, 14,215,205 bytes, [posted by Park-Leather](https://www.reddit.com/r/UnfavorableSemicircle/comments/kjches/) in December 2020 and [saved on January 20, 2021](https://web.archive.org/web/20210120150304id_/https://download1321.mediafire.com/4qgau0mp4acg/z3t2rhixsb8hndw/BRILL+series.zip). It has BRILL 49999 to 50099 without 50088, which is missing here as well.
- **Is it genuine?** All 100 WebM files and all 100 MP4 files are byte for byte those already held from two other collections. The new M4A tracks follow the WebM sound closely (likeness 0.997 or more).
- **Search by video address:** apart from the Wayback Machine, none of the archives asked through one [public search page](https://findyoutubevideo.thetechrobo.ca/) has any of the 32. The Wayback Machine has pages for six, all saved in 2019 or later, after the suspension.
- **Common Crawl:** its index lists 10.3 million captures of YouTube watch pages in 17 crawls from March 2015 to December 2016. None is of a known video of the first channel, among about 77,400. Four well-known videos, added as a control in ten of the crawls, were found in all ten.
- **Correction:** the "mega folder of the whole youtube account" of September 2016 was the second channel only.
- **Could not see:** lost videos whose address is unknown, which is nearly all of them; copies kept by people; comments of February to May 2016 beyond those already saved, since PullPush refused further automated requests; some deleted Dropbox files, for which the Wayback Machine gave no answer.
- **Run:** `python3 -I analysis/lost-copies/compare_zip.py BRILL_series.zip .` compares the pack. `probe.py`, `wayback.py`, `mega.py`, `finder.py` and `cc_watch.py` in the same folder repeat the lookups.
- **Raw results:** `addresses.tsv`, `probe.tsv`, `mega.tsv`, `wayback.txt`, `wayback-2.txt`, `wayback-3.txt`, `finder.tsv`, `cc_watch.tsv`, `compare_zip.txt` and `brill2.tsv` in `analysis/lost-copies/`

::evidence analysis/lost-copies/addresses.tsv | every address and its state

### The community's old database

The community made a full database in 2016, and its files are no longer at their address. This test looked for a copy in the Wayback Machine. None exists there, although 75 of the database's web pages were saved.

**Question:** does any copy survive of the database files the community made in 2016?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** the address `unfavorablesemicircle.com/ufsc_dbdump_2016-02-26.zip`, and the Wayback Machine's index of the whole site.
- **Method:** ask the site for the file, then list every address the Wayback Machine saved from the site, and all addresses starting with `ufsc`.
- **Run:** `curl 'https://web.archive.org/cdx/search/cdx?url=unfavorablesemicircle.com/ufsc*&fl=timestamp,original,statuscode,length'`, and the same with `url=unfavorablesemicircle.com&matchType=domain`
- **Result:** the site answers 404. The Wayback Machine saved the address four times, in 2019 and 2025. All four are redirects or "not found", never the file. It does hold 75 saved copies of the site's database and transcription pages, which are held here.
- **Could not see:** copies held by people. A second file, `filedropper.com/ufscbasic`, was looked up in the same run, and nothing came back.
- **Raw results:** `wayback-lookups.txt`, `site.cdx` and `db.cdx` in `analysis/web-lookups/`

::evidence analysis/web-lookups/wayback-lookups.txt | the answers

### Are seven reuploads found on YouTube genuine?
Not decided for six of them. The seventh, 230511, is very likely a copy of the first channel's video of that number.

**Question:** seven reuploads held by this project are in neither public archive under the same uploader. Can the material held show whether they are the creator's videos?

- **Date:** December 24, 2026. **Status:** run once. No criterion was set beforehand.
- **Inputs:** LAN 46, WHR 27, XR 44, BRILL 50100 and a clip titled only "unfavorable semicircle" in `sources/web-finds/youtube-reuploads/`; TULLY and 230511 in `sources/web-finds/youtube-stabilitory-newing-reupload/`. For comparison, 99 clips of [[brill|BRILL]] 50000 to 50099 and the ♐230511 of the archive of 2023. Nothing was downloaded.
- **Method:** the frames and the loudness of each file were measured. The titles of the first three, TULLY and the number 50100 were searched for in the community's wiki, the saved Reddit threads, the saved lists of titles and the saved pages of the channels.
- **Run:** `python3 -B analysis/unlisted-reuploads/compare.py`
- **Result, 230511:** the copy is 128 × 128 pixels with a black border, and the brown square in it is 50 × 50, the size of the original. The middle colors are (88, 60, 37) and (85, 59, 38), the strongest dot is 0.34 down and 0.66 across in both, and both are silent.
- **Result, BRILL 50100:** black, with no value above 1 of 255, and silent. All 99 clips compared have sound that comes within 6.3 decibels of the loudest possible. Dark clips occur among them, so the black alone does not count against it.
- **Result, titles:** none of the four words was found with its number, and no BRILL 50100. An older video of the first channel is titled ♐50100, which is another series.
- **Could not see:** videos that were posted and never listed. The absence of a title is therefore no proof of a forgery. The contents of LAN, WHR, XR and TULLY were looked at, but not compared with other videos.
- **Raw results:** `compare.txt` in the same folder

### Is a better copy of any video already held?

YouTube's MP4 copies of the 16 BRINE videos, held in the 2023 archive, give the recording hidden under the hiss with somewhat less noise than the copies used until now. For most other videos the copy already in use is as good or better.

- **Date:** December 24, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** 593 files held and 351 from the 2023 archive: 256 videos with more than one copy. Also the 99 videos BRILL 50000 to 50099, and 200 short clips drawn at random.
- **Method:** the criteria were written first. Copies were lined up and compared by channels, highest pitch, length, and error, the last from three copies or from passages that repeat. For BRINE, the left side was divided by its ratio to the right and taken away from it. Pictures were compared at 40 moments.
- **Run:** `bash analysis/better-copies/run.sh WORK PYTHON`
- **Result, BRINE (measured in stretches of plain hiss, see the third check):** the hiss left over is −101 to −103 dB in the MP4 and −35 to −38 dB in the WebM. The recording in BRINE 0, 2, 3, 7, 8, 9 and 14 stands 85 to 90 dB above it, against 18 to 24.
- **Result, others:** the MP4 has the smaller error in HOLDOUT (1.5 dB) and in GOLDEN below 500 Hz (7 to 11 dB). The WebM has it in FOND (1.3 to 1.8 dB). Neither format is always better.
- **Stereo:** no two-channel copy of LOCUS or ROOT is held. The report of static "panned by ~40% to the left" fits BRINE, where the right side is 40.5% weaker.
- **Second check:** the left side of BRINE 8's WebM with the right side of its MP4 leaves −33 dB. The clean result needs both sides of one file.
- **Third check, which limits the result for BRINE:** the silence in the MP4 is made by its compression. AAC sets loudness in steps of 2 to the power 1/4, and in 85% to 88% of the blocks of plain hiss the right side is the left side times 2 to the power −3/4, exactly. Taking one from the other then leaves nothing, whatever was there. `lead_check.py` therefore judges both copies by the same recording in DEPTH, which has no hiss. For five pieces in BRINE 8, 2 and 7 the likeness is 0.986 to 0.997 with the MP4 and 0.977 to 0.994 with the WebM. The part not explained by DEPTH is up to 4 dB lower from 40 to 800 Hz and 8 to 12 dB lower from 800 to 1,700 Hz. The figures of 85 to 90 dB do not describe the noise under the recording itself.
- **Failed checks:** BRINE 0's MP4 was expected within 3 dB of Tomas F's WAV and is 21 to 22 dB better; the WAV is the same sound rounded to 16 bits. In every BRINE MP4, 9 to 46 other stretches rise 28 to 45 dB above the rest. They are not explained and may be compression noise.
- **Changed on the way:** the test for holes in the spectrum failed its control and was dropped. The tests for repeats, length and BRINE's two sides were added, and the channel mark was tightened. All changes are dated in `CHECKS.txt`.
- **Found on the way:** the MP4 files used in the [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|SLIM test]] were made from the WebM files and are no second copy. The archive's file "SLIM 1" is a copy of SLIM 2.
- **Later result:** for the picture of LANYARD the archive's MP4 is clearly better, because the copy in use holds old pictures. [[test-log-pictures#do-lanyards-pictures-change-at-a-fixed-distance-return-or-follow-the-sound|A test of single frames]] showed it; the comparison at 40 moments had missed it.
- **Could not see:** pictures held over several frames; missing frames, which were not counted by decoding; which of two differing copies of 198571 and 606318 is damaged; public collections that were not downloaded.
- **Raw results:** `CHECKS.txt`, `brine.txt`, `repeats.txt`, `verdict.tsv`, `picture-verdict.tsv` and `slim.txt` in `analysis/better-copies/`

### Were the MP4 files counted as second copies really copies?
Some were not. The MP4 files of this wiki's video player are made from the WebM files, and four tests of CLEAN had counted them as further copies. Repeated with YouTube's own MP4 files, the letters and the list of characters stay the same. One conclusion about the noise is refuted, and the loop at the end of CLEAN's right channel remains undecided.

**Question:** two files that were compressed separately confirm each other; a file and its conversion do not. Which tests on this wiki used a conversion as a second copy, and does their result hold?

- **Date:** December 25, 2026. **Status:** run once. The marks were those of the older tests or were written before the run.
- **Inputs:** every script, record and page that names a second copy. CLEAN 0 to 3 as WebM (2019 archive) and as YouTube's MP4 (2023 archive, sound at 96 kbit/s).
- **Method:** the origin of each file was decided by the encoder named in it, its bit rate and its starting time. The older programs were then run on YouTube's MP4 without change, apart from the 0.0333 seconds by which it begins later.
- **Run:** `shift.py`, `odd_rar.py`, `noise.py`, `noise_line.py`, `words_rar.py`, `loop_old.py`, `loop_tones.py`, `loop_free.py` and `gap_rar.py` in `analysis/mp4-copies/`, with the folder of the MP4 files in `CLEAN_RAR` and a folder for the pulses in `ROUND7_TMP`
- **Result, use of files:** conversions were counted as copies in tests of [[clean|CLEAN]] and, as was already known, of [[slim|SLIM]]. In the tests of BROAD and LOCK a conversion was used, but nothing depends on it. The tests of BRINE, LOCUS, GOLDEN, RECOVER, WINGSET, LANYARD, LIMIT, BRING and DUAL used YouTube's files.
- **Result, [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|the unclear lines]] of CLEAN's list:** the same 13 numbers in YouTube's MP4 of CLEAN 0 and 1. All 26 values lie within 0.27 of them, and 208 of 208 control characters are right.
- **Result, noise:** the errors on 178 known characters had looked the same in "both formats", and were therefore thought to be older than YouTube's files. Between the WebM and YouTube's MP4 their correlation is 0.25, and −0.01 once a difference in volume is removed. The remaining error is 0.68 in the WebM and 0.18 in the MP4. Most of the noise is thus made by the compression of the WebM.
- **Result, words:** "generation" misses by 0.12 on average, the next word by 1.22. "Hours" misses by 0.21, the next word by 0.61.
- **Result, [[test-log-sound#does-the-loop-at-the-end-of-cleans-right-channel-hold-three-or-four-characters|the loop]]:** three values fit its start best (1.31, the next 1.47 times worse), four its end (1.35, the next 1.46 times worse); a factor of 1.5 was required. The WebM had given 1.33 and 1.33, although its noise is three times as strong. The middle of the loop is one tone of 83.33 Hz without a second at 166.67 Hz, which suits three or four characters alike.
- **Result, all values of the loop free:** four characters fit best in CLEAN 0 and three in CLEAN 1, at most 1.17 times better than the next. The values move by 3 to 24 steps with the assumed start. No value is certain to 0.35, so no word was compared.
- **Controls:** known text that breaks off is described with a misfit of 0.21 (0.65 in the WebM). Planted loops are recognized in 39 or 40 of 40 cases in both forms of the test (27 to 40 in the WebM).
- **Criteria not met:** all those for the loop, and the one for "hours", where the next word was to be three times worse. In the free solution 85% and 87% of the planted values were right, where 95% was required.
- **Could not see:** how the edges of the loop were made. They, and not the noise, limit the reading.
- **Found on the way:** the 2023 archive also holds YouTube's MP4 of the long [[brill-49999|BRILL 49999]], of which the WebM had been called the only original. `tools/copies.py` now lists the held files of a video with their origin.
- **Raw results:** `CHECKS.txt`, `uses.tsv` and the `.txt` files in `analysis/mp4-copies/`

### Which tags did the videos have?
Yes on the second channel, unknown on the first. Of 314 second-channel videos in a list of 2017, 101 had tags: RELOCK had "unfavorablesemi" and "relock", BRILL 49999 "unfavorable semi" and "brill", N* BRILL "unfavorablesemi", and 98 BRILL videos their own title. The 213 later ones had none. For the first channel, which the advice of February 24, 2016, concerned, no saved page shows the field.

**Question:** did the creator type tags, YouTube's hidden keywords, on the videos, and what were they?

- **Date:** December 25, 2026. **Status:** run once. No criteria were set beforehand; the fields are read, not measured.
- **Inputs:** 31 saved channel pages and 8 saved pages of unrelated videos, already held; the two lists that dances-with-shills [published on September 13, 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/6zv6xo/), for the [second channel](https://pastebin.com/mkieDTyb) and [Stabilitory Newing](https://pastebin.com/PfgLxz3m), read from the Wayback Machine; 20 video pages fetched there.
- **Method:** a page of YouTube states tags in three places: `<meta name="keywords">`, `<meta property="og:video:tag">` and `"keywords"` in the player's data. `pages.py` reads all three.
- **Search:** 241 video addresses were looked up in the Wayback Machine for 2015 to 2017: 79 of the first channel, 156 of the second, 3 of Stabilitory Newing and 3 others. The nine left over from an earlier search are among them. Eight have no copy, and the ninth is an unrelated video of carnival music.
- **Run:** `python3 -I` with `fetch.py`, `pastes.py`, `lookups.py` and `pages.py`, in `analysis/video-tags/`; each file states its arguments

| Videos | Posted (UTC) | Tags in the list of 2017 |
| --- | --- | --- |
| RELOCK | February 26, 2016, 01:46 | unfavorablesemi; relock |
| BRILL 49999, the long video | February 26, 2016, 04:08 | unfavorable semi; brill |
| N* BRILL | March 9, 2016, 20:15 | unfavorablesemi |
| ♐ BRILL 49999 to 50099, 98 videos | March 9, 2016, 20:48 to 21:16 | the exact title, such as "♐ BRILL 50000" |
| 213 videos, REDLOC to HOLDOUT | March 19, 2016, to June 24, 2017 | none |
| 82 videos of Stabilitory Newing | September 3, 2016, to June 1, 2017 | none |

- **Check of the list:** 15 saved pages of 14 second-channel videos, from March 29, 2016, to October 25, 2017, agree with it without exception. RELOCK's page of August 26, 2016, has "unfavorablesemi, relock" in all three places, a year before the list. The other 13 videos have an empty field. The tags of the 100 other videos rest on the list alone.
- **The channel's own keywords:** the second channel's page had `"semicircle unfavorable"`, in quotation marks, on March 28 and May 5, 2016, and `unfavorable semicircle` from May 30, 2016, to April 11, 2017. The owner of a channel types these in its settings. The first channel had none on February 19, 2016.
- **First channel:** six of the 79 videos have a capture, all from after the suspension. Three are redirects and three say that the account was terminated.
- **Controls:** nine pages of unrelated videos, 2011 to 2015, all show their uploaders' tags. YouTube's standard words, "video, sharing, camera phone, video phone, free, upload", stand on the first channel's own pages and on none of the 15 video pages, where a missing tag leaves the field empty.
- **What the advice of February 2016 meant:** probably real tags. Standard words are not written on a video's page, and only two descriptions are known on the first channel. The one saved comment that speaks of the content supposes that "the first tag" was a number of videos, and compares it with 50,137. This suggests a number, and more than one tag. No second-channel video has a bare number as a tag.
- **Could not see:** an unrelated video without tags from the same weeks. Common Crawl's index gave no answer to seven requests (error 504), and archive.today asked for a CAPTCHA; both were left there. 40 of the 79 first-channel addresses are videos listed on the channel's page of February 2016; about 77,300 others were not looked up. Seven of the second channel's 321 videos are missing from the list, among them BRILL 50038, 50048 and 50088.
- **Raw results:** `tags-2017.tsv`, `pages.tsv`, `lookups.tsv`, `requests.tsv` and the `.txt` files in `analysis/video-tags/`

::evidence analysis/video-tags/tags-2017.tsv | the tags of 396 videos, from the two lists of 2017
::evidence analysis/video-tags/pages.tsv | every saved page with its date, address and fields
