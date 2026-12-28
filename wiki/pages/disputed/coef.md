---
title: COEF
family: "Third channel: pictures and shapes"
tags: [one pixel per frame, sound not explained, found by the community, disputed author]
summary: "A video of four minutes with loud, shifting noise and quick flashes. The flashes form a small gray picture with a dark, slanting line."
date: 2018-03-29
group: disputed
state: partly solved
shows: "A small gray picture, 83 wide"
channel: "[[third-channel|Third channel]] (disputed)"
length: "4:12"
sources: [COEF]
evidence:
  - analysis/widths-and-delock/sizes25.txt | the width once the repeats are out
  - analysis/disputed-pages/facts.txt | the same, measured again
  - analysis/mnat-repo/third/sounds.txt | the steps of the tones
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

COEF is a video of 4 minutes 12 seconds, posted on March 29, 2018. Its 7,560 frames are the gray pixels of a small picture. It is still at [youtu.be/GJvERY41FqA](https://youtu.be/GJvERY41FqA).

::video one-offs/coef

## The picture

::composite one-offs/coef@99.6 | The video as saved, with its repeated frames. At 99.6 it stands straight

Mark Aardvark found the picture, about 99 frames to a row. That is the width with the repeated frames left in; without them it is 83. Pale, streaky shapes are split by a dark, slanting line. What it shows is unknown.

::image analysis/disputed-pages/coef-83-enlarged.png | COEF without the repeats, 83 wide, enlarged eight times

Every sixth frame is a repeat, as in [[port#the-picture|PORT]]. Without the repeats 6,300 pixels remain. The [[words#term-match-correlation-or-likeness|likeness]] of pixels one row apart is 0.69 at a width of 83, and 0.60 one place off. That makes 75 full rows and 75 pixels of the next [@1]. The last row is not full, so the video likely stops before the picture is finished, and [[true-sizes#what-is-still-open|the height is unknown]]. [[port]], [[run]], [[node]] and [[cfo]] fill theirs exactly, and [[gen]] to within one pixel.

In 3D the colors make a single straight line from dark to white, because everything is gray.

## The sound

The sound is a constant and very loud stream, at a mean level of −2.9 dB from start to end. Two listeners described it:

- Unstable Olding heard "a combination of [[port|PORT]], [[retio|RETIO]] and the voice used in [[depth|DEPTH]]".
- ben's fractals thought that somebody was changing the timing of a comb filter, an effect made of very short echoes. Four of them stacked gave a similar sound. The high whine would be the shortest echo that the effect allows. This project looked for [[test-log-soundtracks#do-gen-coef-and-diff-hold-an-inverted-echo-as-run-does|an inverted echo]] like that of [[run|RUN]] and found none. An echo 0.07 to 0.8 seconds later would have been seen from 10% of the sound's height. Echoes as short as those of a comb filter, about 0.008 seconds or less, are seen by this test only if they are at least half as high as the sound, so the idea is neither supported nor refuted.

Both descriptions are judgments by ear.

From 3:37 to 4:00 the tones very likely move in equal steps of 48 hundredths of a semitone, which makes 25 to the octave. Ordinary instruments have 12. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `coef_25_edo_pitch_lattice`). This project repeated it with its own program. The strongest tone between 1,600 and 3,200 Hz was taken 981 times, and every number of equal steps from 5 to 60 was tried. In both halves of the stretch 25 fits best, with 0.57 and 0.64, where 1 means that every tone lies on a step and 0 that the tones are spread evenly. No other number except its double exceeds 0.39. One step lies at 1,000 Hz, to within a fiftieth of a step.

The steps were found in these 23 seconds only. In the five other stretches 25 ranks between 13th and 43rd of the 56 numbers, so they do not describe the whole soundtrack. mnat also tested whether the 25 steps stand for letters and found that they do not, among other reasons because several tones sound at once ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `coef_polybius_cipher_refuted`). [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|This project confirmed it]]: 34% of the steps return to the tone before last, against 5% in English letters [@2].

::sound analysis/mnat-repo/third/coef-steps.mp3 | COEF from 3:37 to 4:00, at 0.4 of its volume

The community keeps a [copy of the sound](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/tree/master/docs/COEF.flac).

## The name

COEF is possibly short for [coefficient](https://en.wikipedia.org/wiki/Coefficient), a number that multiplies something in an equation.
