---
title: The HARVEST family
order: 3
shows: "One picture: its top quarter in pieces on Twitter, then the whole on YouTube"
summary: "DEPTH came out on Twitter in June 2016 as thousands of two-second clips. Nearly four months later HARVEST showed the whole picture on YouTube, of which DEPTH is proven to be the top quarter."
tags: [HARVEST picture, one pixel per frame, in the 2022 answers, one pixel per clip]
sources: [HARVEST, DEPTH]
evidence:
  - analysis/depth/lead_check.txt | the result of that comparison
  - analysis/depth/lead_check.py | takes out HARVEST's copied columns and compares every pixel with DEPTH
  - analysis/families/depth_harvest.py | an earlier, rougher comparison, by squeezing HARVEST
  - analysis/widths-and-delock/harvest_top_row.txt | the top row of both
---
Two works posted nearly four months apart show one picture. DEPTH, on Twitter, gives the upper quarter of it, four pixels in each clip. HARVEST, on YouTube, gives all of it, one pixel in each frame.

<div class="tiles big" markdown="1">

::image DEPTH_composite.png | Picture reconstructed from DEPTH, from the clips of June and July 2016
::composite one-offs/harvest@750 | Picture reconstructed from HARVEST, of which DEPTH is the top

</div>

The striped square, the large orange arc and the scattered red dots are in both.

::family

## Comparison

| | DEPTH | HARVEST |
| --- | --- | --- |
| Posted | June and July, then November 2016, on Twitter | October 10, 2016, on YouTube |
| Form | 29,747 clips of about two seconds, numbered 0 to 30000, with 254 numbers absent | One video of 9:43:20 |
| Pixels in each | Four in a clip | One in a frame, every 15th frame repeated |
| Part of the picture | Rows 1 to 172 | All 700 rows |
| Width as posted | 700 | 750, and 700 without the repeats |
| Gaps | White dashes, where a number is absent | None |
| Sound | [[depth#the-sound|100 pieces of one recording]] | [[harvest-sound|Two recordings, played again and again]], one with [[redloc#reuse-in-harvest|REDLOC's sound]] |

The two soundtracks share no recording except the [[handshake|handshake]], a short signal.

## Evidence for each member <span id="how-we-know"></span>

- **Starting point.** [[harvest|HARVEST]] has the whole picture, 700 × 700. The video [[harvest|repeats every 15th frame]], so it looks 750 wide.
- **Proven.** [[depth|DEPTH]] is its top 172 rows at the first width, 700. Every one of its 118,988 pixels matches HARVEST within 12 levels of 255, measured by the average color of each frame[@1]. By the middle value of each frame two pixels are 13 levels off.

The comparison was made in four steps:

1. HARVEST's colors were laid out 750 to a row, and one column in every 15 was left out, which gives 700.
2. Which column repeats was found by trying all 15. For two neighboring choices, the 8th and 9th column of each 15, which are the frame and its repeat, all 118,988 pixels agree. With any other choice 98.5% or fewer agree.
3. DEPTH's 172 rows were laid on the first 172 rows. White dashes, which are absent numbers, were not counted.
4. As a control DEPTH was laid on 200 wrong places. At most 8.7% of the pixels that are not black agreed within 12 levels. With black pixels counted it was at most 64.5%, because much of the picture is black.

The likeness had been seen by eye before, first by [a Discord user](https://discord.com/channels/193619269794267137/193619269794267137/235257014610165762) whose account has since been deleted, on October 11, 2016. On October 12, two days after HARVEST, the Reddit user Yam0048 [wrote](https://www.reddit.com/r/UnfavorableSemicircle/comments/571uqs/) of "the extended DEPTH composite included in HARVEST," with "the same 2x2 pixel patterning as the original DEPTH." The pattern is present in both and results from the way in which the two pictures at the top left are laced together.

## A related video

[[jalvinsach|JALVINSACH]], posted on July 12, 2016, between the two, is another picture, but is proven to [[jalvinsach#the-marks-of-harvest-as-a-mask|use the top row of this one as a mask]]. The 700 black and white pixels of that row are also the first row of DEPTH, as far as it is held[@2]. JALVINSACH is therefore not a member of the family, although the three pictures were made with a common piece.

## Order of the two

DEPTH was posted first, but HARVEST was not made from its public clips. Where DEPTH has white dashes, HARVEST has colors that fit their surroundings, although at least 204 of the 251 missing clips [[depth#dates-and-gaps|were not online]] when the account's tweets were counted on July 27, 2016. DEPTH's last nine rows or so came out on Twitter only in November, five weeks after HARVEST. They show no sign of being copied from it. [[depth#the-picture|Both very likely came from one unpublished picture]].

## Extent of DEPTH <span id="how-far-did-depth-go"></span>

DEPTH ends with row 172, about a quarter of the way down HARVEST. Its 30,001 numbers, 0 to 30000, stand for four pixels each, which makes 120,004 pixels, or 171.4 rows of 700. The series therefore ended at the number 30000, a round one, and not at an edge in the picture.

The 2022 [[answers|answers]], likely from the creator, describe the two together, as several "ideas in one image." They give no reason why the picture was used twice.
