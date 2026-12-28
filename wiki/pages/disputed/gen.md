---
title: GEN
family: "Third channel: pictures and shapes"
tags: [one pixel per frame, sound not explained, found by the community, disputed author]
summary: "A video of thirty-eight minutes with slowly blending colors. Under the blue patches of its picture are fine curving lines, like tracks in a cloud chamber."
date: 2018-10-14
group: disputed
state: partly solved
shows: "Fine curved lines, 240 × 208"
channel: "[[third-channel|Third channel]] (disputed)"
length: "38:07"
sources: [GEN]
evidence:
  - analysis/disputed-pages/facts.txt | the size and the repeats, measured again
  - analysis/disputed-pages/sounds.txt | the level of the sound to the end
  - analysis/widths-and-delock/sizes25.txt | the first measurement of the size
  - analysis/mnat-repo/third/colours.txt | the color rule and the blue patches
  - analysis/mnat-repo/third/sounds.txt | the quiet end of the sound
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

GEN is a video of 38 minutes 7 seconds, posted on October 14, 2018, 57 days after [[cfo]]. Its 59,905 frames are the pixels of a picture, and its colors change more smoothly than those of most videos. The picture track ends at 33:16, and the sound continues for 4 minutes 51 seconds. It is still at [youtube.com/watch?v=gIAt8-XQIa0](https://www.youtube.com/watch?v=gIAt8-XQIa0).

::video one-offs/gen

## The picture

::composite one-offs/gen@288 | Picture reconstructed from GEN as saved, with its repeated frames, 288 to a row. Bright blue "islands" lie over fine, curving lines

Markio found the width of 288 frames to a row. Every sixth frame is a repeat, as in [[port#the-picture|PORT]]. Without the repeats 49,921 pixels remain, which is [[true-sizes|240 × 208]] and one pixel over [@1], for which no reason is known. The [[words#term-match-correlation-or-likeness|likeness]] of pixels one row apart is 0.95, against 0.09 as the median of 638 other distances.

crispyLettuce found that the red channel alone shows the lines best:

::image GEN_red_channel.png | The red channel of the picture alone, in gray: fine crossing lines, faint circles and black patches

mnat found the size of 240 × 208 independently and published it on December 24, 2026, and a day later with details ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt3_gen_three_layer_visual_and_unclipped_gliding_sine`). The entry also reports 14 to 16 patches of one blue, and fine lines mainly in red. This project counts 16 patches of eight or more points in one blue, which together fill 4.9% of the picture. The fine detail, measured as the difference between a point and its four neighbors, is 8.3 levels in red, 6.7 in blue and 1.9 in green.

The file is labeled with the color rule BT.709. As in [[node#from-video-to-picture|NODE]], the older rule BT.601 is very likely the right one: it gives no color more than 10 levels outside the possible range, and BT.709 does so in 0.9% of the frames. The two differ here by 2.4 levels on average.

What the picture represents is unknown. unfavorablist compared the lines to a slice of the "hair" in [[run]]. Raketemensch was reminded of a cloud chamber or [bubble chamber](https://imgur.com/gallery/8uR3GK0/), where particles leave visible trails. Neither has been tested.

::cloud one-offs/gen | The colors of GEN as points in space, in which the blue islands sit apart from the rest

## The sound

The sound is a low warble with data-like noise, at a level of −6.4 dB in the average of both sides, up to [36:33](/wiki/sound-viewer#one-offs/gen&t=2180&s=30&f=0-4000). A [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|search for written text]] gave its highest scores here, but the sound is a wave that repeats while its pitch wanders, and played backward it scores nearly as high. The supposed words are therefore produced by the method. [[test-log-soundtracks#do-gen-coef-and-diff-hold-an-inverted-echo-as-run-does|No inverted echo]] was found, as [[run|RUN]] has one. One of 15% of the sound's height or more, 0.07 to 0.8 seconds later, would have been seen. The remaining 94 seconds are very faint, at −83 dB, but not zero. A track without sound, such as [[cfo|CFO]]'s, contains only zeros. Unstable Olding found "a lot of static/wind noise if you amplify it."

The pitch can be followed through the whole sound. It glides, falls suddenly and is held for up to several seconds. [[test-log-soundtracks#does-gens-pitch-return-or-stand-on-a-scale|A test]] found no even scale and no passage that returns, but its controls were narrowly missed, so neither is excluded. Whether the warble is a voice made much slower is undecided.

::image analysis/mnat-round20/gen-course.png | The pitch of GEN in three stretches of a minute, folded into one octave. Orange is the right side, blue the left

The faint end is very likely a single wandering tone, as mnat proposed on December 24, 2026. From 36:35 to 38:05, 98% of the power between 100 and 4,000 Hz (the middle value) lies within 20 Hz of the strongest tone[@2]. In the loud part it is 64 to 82%. The tone also continues without a jump, near 68 Hz, where the level falls at 36:29 to 36:33. The end is therefore likely the same warble, turned down.

::sound analysis/mnat-repo/third/gen-quiet-end.mp3 | GEN from 36:36 to 36:56, made 316 times (50 dB) louder

<details class="data" markdown="1"><summary>Corrections to this page</summary>

**December 25, 2026.** This page said that the faint end is noise, possibly added by compression, and did not mention that the picture ends before the sound.

</details>

## The name

The name is possibly short for generation.
