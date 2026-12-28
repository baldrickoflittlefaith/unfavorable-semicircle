---
title: Pop culture references
names: [list of popular culture references, pop culture]
tags: [known song, computer file as sound, game file, in the 2022 answers]
order: 4
summary: "The recognizable things found inside the videos: old records, program files of computer games, two of them with their icons, an anime theme and a sentence from Wikipedia. For two, the 2022 answers say that they were chosen on purpose."
sources: [List_of_popular_culture_references, Hearthstone]
evidence:
  - analysis/sound-pictures-page/pictures.txt | the test of the Hearthstone icon
---
Several videos contain material that other people made. Most were recognized by comparison with a known original, and the songs by ear. For only two do the 2022 [[answers|answers]], likely from the creator, say why: the sentence in HARVEST and the song in DELOCK were chosen on purpose. For the others no reason is known, and they may have been raw material that happened to be at hand.

| Item | Video | Recognized in |
|---|---|---|
| The opening of Wikipedia's article on art [@harvest-5] | [[harvest#the-sentence-about-art|HARVEST]], written in the picture | 2016 |
| The reservoir [La Grande 4](https://en.wikipedia.org/wiki/La_Grande-4_generating_station) in northern Quebec, from above [@harvest-9] | [[harvest#the-reservoir|HARVEST]], bottom panel of the picture | 2026 |
| "Away Down East in Maine", a record of 1922 [@retio-1] | [[retio|RETIO]] | 2017 |
| "Homesick", a record of 1922 [@delock-1] | [[delock|DELOCK]], and in 2024 [[redloc|REDLOC]] | 2020 |
| The icon of the card game Hearthstone, and in 2026, very likely, [[lock#the-program-of-hearthstone|the part of the program]] that contains it (about 21% is heard) | [[audio-composites|LOCK's sound]] | 2024 |
| The icon of the game [Doom 3](https://en.wikipedia.org/wiki/Doom_3), and in 2026, very likely, [[lock#the-program-of-doom-3|the part of the program]] that contains it (about 41% is heard) | [[audio-composites|LOCK's sound]] | 2024 |
| A library of *[Unreal Tournament](https://en.wikipedia.org/wiki/Unreal_Tournament_(cancelled_video_game))* (Epic Games, public test versions of 2014 to 2017), built on Unreal Engine 4. [[test-log-files#which-published-program-contains-the-libcefdll-of-locus|Proven]] | [[locus#files-in-the-sound|The sound of the other thirteen LOCUS videos]] | 2026 |
| Three files of the game *[Command & Conquer 3: Tiberium Wars](https://en.wikipedia.org/wiki/Command_%26_Conquer_3:_Tiberium_Wars)* (2007). The launcher is proven, the other two are very likely: the names are read in the sound, mnat compared two of the three files with public copies, and this project confirmed the launcher | [[locus#files-in-the-sound|The sound of LOCUS 2, 6 and 14]] | 2026 |
| Shotcut, a free video editor: its copy of `Qt5WebKit.dll`, a web page engine. [[test-log-files#which-file-holds-the-rows-of-brine-12|Proven]] | [[brine#a-part-of-qt5webkitdll|The hiss of six BRINE videos]], some of which play the next file too | 2026 |
| `libcef.dll` 3.2272.2029, a web page engine that other programs include. [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|Proven]]; the program it came from is unknown | [[brine#a-part-of-qt5webkitdll|The hiss of fifteen BRINE videos]] | 2026 |
| A theme song of the anime *Fairy Tail* | [[loyal|LOYAL]] | 2025 |
| A fire effect that is included with the game software Unreal Engine 4 | [[season-15-files|A harsh noise]] in the [[original-series|original series]] | 2026 |

Two further items need a note. Listeners heard a sample of "[Windowlicker](https://en.wikipedia.org/wiki/Windowlicker)" by Aphex Twin in [[node|NODE]]; it was not compared, but was posted on the [[third-channel|disputed channel]]. "The Most Beautiful Day" by Professor Kliq was suspected in [[sqen|SQEN]] after a [[june-2022|tweet of 2022]] linked to it. A comparison found no match, and the answers call it unrelated.

[[soundtracks|The soundtracks]] lists every sound and its known source.

## Hearthstone

[Hearthstone](https://en.wikipedia.org/wiki/Hearthstone) is a card game of 2014 by the company Blizzard. Its icon is stored in the left channel of [[lock|LOCK]]'s sound, very likely within [[lock#the-program-of-hearthstone|a part of the game's program]] that is played there.

1. In February 2024 the community drew that sound as a picture, with the loudness as shades of gray. A swirl like a compass appeared. Piecat ran a reverse image search, which returned the icon of Hearthstone.

::image Hearthstone_collage.png | LOCK's sound on the left, an iPhone version of the icon on the right

2. ShinyQuagsire traced it to the iPhone icon of April 2015, likely the current one when LOCK was posted that July.

::image hearthstone-heroes-warcraft-2015-04-27.png | The icon of 2015

3. Dom made a clean version: the clipped peaks were repaired, the [[dc-offset|DC offset]] was removed, the highest point of every 128 samples became one pixel, 56 black pixels were added after the voice, and the rest was lined up by eye. Dom judged it to be the red part of the icon, and found a second copy after the first, 192 pixels wide instead of 256.

<div class="tiles big" markdown="1">

::image Hearthstone_LOCK_ht_perfect.png | The icon drawn in gray from LOCK's sound: a spiral in a ring of points, with the upper and lower parts in different shades. Restored by Dom
::image Hearthstone_composite.png | The large copy of the icon (top) and smaller ones below it (bottom), drawn from the same sound by ShinyQuagsire

</div>

<div class="tiles" markdown="1">

::image Hearthstone2.png | The part of the sound with the smaller copy, drawn at a width at which it is hardly visible

</div>

4. This project compared the clearest part with the 2015 icon. It scores 0.61 in the right place, where 1 is identical, and at most 0.22 elsewhere. The best of 121 unrelated pictures scores 0.20. The three colors of the icon in the sound also agree with the genuine icon [@lock-sound-1].
5. The two copies belong to one Windows icon, which stores the same picture at nine sizes. In December 2026 this project found that the icon is itself a part of the game's program, `Hearthstone.exe`, and that the left channel very likely plays the end of that program, about 21% of it, backward, mixed with part of the Doom 3 program [@lock-sound-4]. The picture therefore need not have been chosen, or even noticed. [[audio-composites#why-are-there-pictures-in-the-sound|Pictures made from sound]] gives the layout of the file.

The identification of the icon is therefore proven. Whether the game had a meaning for the creator is unknown.

### Coincidences

Further links to the game were suggested after the discovery. Hearthstone has thousands of cards, so chance matches are to be expected, and none of these is evidence:

- Cards called Spell Lock and Freebird ([[max-tend|MAX TEND]] spells FREEBIRD3), and golden versions of cards ([[golden|GOLDEN]]).
- [[brill|Brill]] is a town in Warcraft, the world in which Hearthstone is set.
- In World of Warcraft a hearthstone takes its owner home, and DELOCK's song is "Homesick".
