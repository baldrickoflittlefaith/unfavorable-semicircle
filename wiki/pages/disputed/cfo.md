---
title: CFO
family: "Third channel: pictures and shapes"
tags: [one pixel per frame, edges that join, silent, found by the community, disputed author]
summary: "An hour of flashing color that forms a marbled picture. Copies of the picture join from left to right, but from top to bottom the join is not better than chance."
date: 2018-08-18
group: disputed
state: partly solved
shows: "A marbled picture whose left and right edges join"
channel: "[[third-channel|Third channel]] (disputed)"
length: "1:05:56"
sources: [CFO]
evidence:
  - analysis/disputed-pages/facts.txt | the size, and the test of the edges
  - analysis/disputed-pages/draw.py | joins the four copies
  - analysis/widths-and-delock/sizes25.txt | the first measurement of the size
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

CFO is a video of 1 hour 5 minutes 56 seconds, posted on August 18, 2018, at 01:06 UTC, 84 days after [[diff]]. Its 118,698 frames are the pixels of a picture of marbled bands. It is still at [youtube.com/watch?v=dklWhhjfArs](https://www.youtube.com/watch?v=dklWhhjfArs). It has a sound track in which every sample is 0.

::video one-offs/cfo

## The picture

::image analysis/widths-and-delock/pictures/cfo-365.png | CFO at its true size, 365 × 271

Mark America Great Again made the [[composites|composite]] on the community wiki. ShadowMorphyn sees three places where the pattern bends as if around a ball. What the picture represents is unknown.

Every sixth frame is a repeat, as in [[port#the-picture|PORT]]. Without the repeats 98,915 pixels remain, which is [[true-sizes|365 × 271]] exactly [@1]. The [[words#term-match-correlation-or-likeness|likeness]] of pixels one row apart is 0.19, against 0.04 as the median of 1,013 other distances. It is low because neighboring pixels of the picture differ strongly.

mnat published a size of 438 × 271 on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt3_cfo_bowtie_and_diff_bt709_neo_pan_null`). This is the same picture with the repeats left in: 438 × 271 is 118,698, the number of frames in the file.

::composite one-offs/cfo@438 | The video as saved, with the repeats

### Joining copies

The community noticed that copies of the picture join up, and listed it with [[composites#pictures-that-tile|others that do]], such as [[brother]].

::image analysis/disputed-pages/cfo-four-copies.png | Four copies at the true size, joined by this project

The facing edges were compared with neighboring lines inside the picture (1 is identical, 0 is unrelated):

| Edges | Likeness | Neighboring lines inside | Unrelated lines as alike as this |
| --- | --- | --- | --- |
| Right against left | 0.185 | 0.236 | 1% of pairs of columns |
| Bottom against top | 0.086 | 0.220 | 21% of pairs of rows |

The left and right edges join nearly as well as the inside of the picture does. For the bottom and top the figure does not exceed what unrelated rows often give. The bands there meet by eye in places, for example at the middle of the edge, but the test does not confirm a join.

::cloud one-offs/cfo | tukkek sees a cradle inside

## Behavior in a player <span id="behaviour-in-a-player"></span>

Like [[diff|DIFF]], it made the YouTube player on an Android phone [stall at 0:10](https://www.youtube.com/watch?v=jka_w-QgG00). The cause is unknown.

## The name

The name may be short for [chief financial officer](https://en.wikipedia.org/wiki/Chief_financial_officer), or [carrier frequency offset](https://en.wikipedia.org/wiki/Carrier_frequency_offset), a term from radio. Holy Snicker Puffs suggested "Child Furniture Object", after the cradle.
