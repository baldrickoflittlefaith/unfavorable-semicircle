---
title: PORT
family: "Third channel: pictures and shapes"
families: [hidden-text]
tags: [one pixel per frame, text in colors, sound not explained, found by the community, found by this project, first published by mnat, disputed author]
summary: "The third channel's first video, found by decoding a tweet. Its picture is a tangle of colored strokes, and marks in one corner say \"help me\"."
date: 2017-12-31
group: disputed
state: partly solved
shows: "Tangled colored strokes, 332 × 332. The corner says \"help me\""
channel: "[[third-channel|Third channel]] (disputed)"
length: "1:13:38"
sources: [PORT]
evidence:
  - analysis/disputed-pages/read_text.py | reads the words from the video file
  - analysis/disputed-pages/read_text.txt | what it prints for PORT, RUN and NODE
  - analysis/disputed-pages/facts.txt | the size, the repeats and the words, measured again
  - analysis/disputed-pages/sounds.txt | the tone and its times
  - analysis/widths-and-delock/check/corner_words.py | the first check of the words
  - analysis/mnat-repo/third/sounds.txt | where the last playing stops
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
  - analysis/diagrams-words/port_letter.py | draws the first letter
---

PORT is a video of 1 hour 13 minutes 38 seconds. It was posted on December 31, 2017, at 23:51 UTC and found the next day, when Peter decoded the [[tweets-2017|New Year's Eve tweet]]. Each of its 132,269 frames is nearly one plain color, and the colors are the pixels of a picture. It is still at [youtu.be/ATWYnH7yFfE](https://youtu.be/ATWYnH7yFfE). Some players show its length as 1:13:29, because the picture ends 9.1 seconds before the sound.

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Statement | Certainty |
| --- | --- |
| The marks at the bottom left say "help me" | Proven. In the right reading every mark is a printable character |
| The picture is 332 × 332 pixels | Proven. Without repeats there are exactly 332 × 332 frames, and the rows fit at that length only |
| The sound plays one passage of 715.354 seconds again and again, and its last 13.6 seconds do not belong to it | Proven. The likeness with the passage is 0.98 before that point and 0.00 after it |
| Who made the video, and what the picture shows | Unknown. The maker is [[third-channel#authorship|disputed]] |

::video one-offs/port

## The picture

::image analysis/widths-and-delock/pictures/port-332.png | PORT at its true size, 332 × 332

The picture shows a long yellow stroke, a purple arch and red and blue patches, on black. What it represents is unknown.

extra found the width of 398 frames to a row. The [[true-sizes#an-example-port|true size]] follows in two steps:

1. The video was made at 25 pictures a second and saved at 30. Every sixth frame therefore repeats the one before. Without the repeats 110,224 of the 132,269 frames remain.
2. Each pixel is compared with the one a full row later. The [[words#term-match-correlation-or-likeness|likeness]] is 0.60 at 332, 0.53 one place off, and −0.01 in the median of 914 other distances. 110,224 is 332 × 332 exactly.

Both steps can be carried out in [[decoding#frames-1|Decoding, step by step]]. The program [[repeat#pictures-from-colours|`composite.py`]] downloads PORT, LOCK and BRILL 49999, measures their rows and draws the three pictures. It runs for 5 to 75 seconds after the download.

::composite one-offs/port@398.4 | The video as saved, with the repeats. It stands straight at 398.4 frames to a row, and at no whole number

::cloud one-offs/port | The colors run out from black in six arms, one for each main color

### "help me"

The black and white marks at the start of the first row say "help me". This project read them on December 23, 2026[@1].

::image analysis/widths-and-delock/pictures/port-message.png | The marks, enlarged, without the repeated frames

Unstable Olding first noticed the marks, and compared them with those in the top row of [[depth]], which are not plain text and have not been read. ShadowMorphyn read PORT's as Morse code, "NDMTEGD", with the repeated frames still among them, which lengthens some marks and not others.

::image PORT_composite_-_top_left_corner_zoomed_in.png | The marks as the community saw them, with the repeats

### Reading procedure

The same procedure reads [[run|RUN]] and [[node|NODE]].

1. All 2,500 points of a frame are averaged to one color.
2. The repeats are left out. In PORT they are the frames whose number, counted from 0, leaves 4 when divided by 6.
3. Each frame is classified. A black frame (every channel below 55) is 0, a white frame (every channel above 200) is 1, and any frame between is gray. The gray frames separate the characters: in PORT one stands before the first and one after each. They are upright lines in the picture, nine columns apart.
4. The frames are taken in groups of nine. Each group consists of one gray frame and then eight black or white ones. The eight are a binary number, the largest place first; 01101000, for example, is 64 + 32 + 8 = 104.
5. The number is looked up in ASCII, the common code for letters, where 104 is h.

::image analysis/diagrams-words/port-letter.png | The first letter, from the 21st frame of the video on

PORT's first gray mark is the 18th pixel. The next seven groups give 104, 101, 108, 112, 32, 109 and 101, which is "help me". Black frames follow.

::evidence analysis/disputed-pages/read_text.py | the procedure as a program: `python3 read_text.py marks VIDEO 332`. [[repeat#two-further-programs|Where to get the video]]

No correction is needed in any of the three videos. All seven of PORT's groups are printable characters and form two English words. Random groups of eight give a printable character in 37% of cases, so seven in a row would occur about once in 1,000 tries, before the words are considered. The same reading was tried on 67 color files of this project, at every start and every place of the repeat, and only these three gave words.

### The bottom left

The marks lie in a strip 64 pixels wide and 5 high, purple with one black row. Ten upright gray lines cross it, and nine of them reach the last row of the picture:

::image analysis/port-bottom/bottom-rows.png | The strip, enlarged. Orange: the nine columns that are broken in the last row

The strip is not text by the code of the first row ([[test-log-letters#do-the-marks-in-ports-bottom-rows-say-something|log entry]])[@2]. That code gives "help me" in the first row and nothing in any other. Other settings of it give at most five plain characters in a row in the strip, against nine by chance elsewhere in the picture.

unfavorablist picked out two 1s in it, and the whole was read by eye as "5 T 1 1 S S 5 1". This reading is not supported: between 18% and 35% of other strings of the same pattern fit the strip as well.

The strip begins abruptly, and does not continue the rows above it. A small picture placed in the corner would look like this, but what it shows is unknown. Short text in another code is not excluded.

::image PORT_composite_-_bottom_left_corner_zoomed_in.png | The bottom left corner of PORT's [[composites|composite]], enlarged by the community

## The sound

A sputtering, almost musical stereo track runs through the whole video, at a mean level of −20.5 dB. Members of the community thought that it might be looped, and noted that it rises in pitch near the end. The rise in pitch has not been measured.

### The repeated passage

One passage of 715.354 seconds is played six times[@3], from 0:00, 11:55, 22:52, 34:48, 52:28 and 1:04:23. The second playing is cut after 656.906 seconds and the sixth after about 541.5, at 1:13:24. Two excerpts stand between the fourth and the fifth. All four distances measured are whole numbers of samples at 44,100 a second, so the soundtrack was assembled at that rate or a multiple of it. The test log describes [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|how this was tested]].

The last 13.6 seconds are proven to be something else: up to there the likeness with the passage is 0.98 in each second, and after it 0.00[@4]. No copy of them was found in the rest of the video at the same speed, forward or backward. Without the high tone, most of their power lies lower, half of it below 786 Hz. mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, that they occur nowhere else in the file, and found the passage of 715.354 seconds independently ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `port_sound_is_one_looped_piece`).

### Left against right

mnat reports a faint copy of each side in the other, upside down and 68.7 to 68.8 milliseconds apart ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `port_phat_phase_whitened_68ms_echo`). It shows only when all frequencies are made equally loud. One test by this project, limited to 300 to 6,000 Hz, [finds it](/wiki/file/analysis/mnat-sounds/after_repo.txt) at 68.75 milliseconds as the deepest of all places in both halves of the passage. A second one has it as the deepest place in the second half only. It is therefore very likely, and its cause is unknown.

### The high tone

ShadowMorphyn counted 28 bursts of a high tone. This project's count, made by the strength near 2,815 Hz in steps of 0.1 seconds, gives 29. Twenty-eight last 52 to 53 seconds, and one, from 45:52, lasts 87. The first is at [2:39](/wiki/sound-viewer#one-offs/port&t=150&s=70&f=0-16000).

unfavorablist measured four peaks, at 2,815 Hz and roughly 5,600, 8,490 and 14,200 Hz. They are one tone with its overtones: over the whole video the strongest points lie at 2,840, 5,680, 8,520, 11,360 and 14,190 Hz, which are 1, 2, 3, 4 and 5 times 2,840 to within the 10 Hz of the measurement. The tone moves slightly inside each burst.

The community wiki gives a cut at about 13,000 Hz. In the saved copy the level is even up to 15,000 Hz and 50 dB lower above it.

[A version without the tones](https://clyp.it/0pvvwt0g) was made by the community.

::image BWSpectro_by_sm.png | Spectrogram of the bursts in both channels, dark blocks at irregular distances. Drawn by ShadowMorphyn

::image PORT_freq_analysis_tone_2.png | Strength of each pitch in the second tone, with a few narrow peaks, one of them far above the rest. Drawn by unfavorablist

## The name

[Port](https://en.wikipedia.org/wiki/Port_%28disambiguation%29) can mean moving software to another system. yam00 noted that it is also a sailing word, like [[hull]] and [[brine]].

Whether PORT is the original creator's work is discussed on [[third-channel#is-it-genuine|the channel's page]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

On December 25, 2026, a statement that the end of the video cuts the sixth playing was corrected. The passage stops 13.6 seconds earlier.

</details>
