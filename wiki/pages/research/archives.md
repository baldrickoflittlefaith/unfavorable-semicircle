---
title: Archives
names: [archive, internet archive, list of archives]
tags: [lost videos, tables and lists]
order: 10
section: series
summary: "Which copies of the videos survive, what each public collection holds, and what is saved here. The instructions for a download are on [[downloading|Downloading the videos]]."
sources: [archives]
---
The two main YouTube channels, Stabilitory Newing and the first Twitter account no longer exist, so their videos survive only as copies. The disputed [[third-channel|third channel]] is still online. This page lists what is held here, and the public collections it came from. [[downloading|Downloading the videos]] has a list of every public file with its size and checksum, and a program that downloads one video, a series or a season. The videos held here can be watched in the [player](/viewer) and on the [[clip-wall|wall of clips]], and [[repeat#overview-of-the-programs|short programs]] check nineteen of the main results from the public files. [[channels#totals|One table]] gives the number of videos posted, held and lost for each account.

## Videos held here <span id="what-we-hold"></span>

| Collection | Videos | Gaps |
| --- | --- | --- |
| [[original-series|Original series]] | 48,259 | 3 of the 48,262 that were public in February 2016[@first-channel-1]. Of nine of those held only the sound is saved. More never appeared, or went earlier: see [[missing-videos]] |
| [[brill|BRILL]], first channel | 29,158, and one later copy[@brill-4] | 116 up to 29273, then about 10,850 more |
| BRILL, second channel | 99 of the last 100 | 50088 |
| [[brine|BRINE]] | 16 | None |
| [[stabilitory-newing|Stabilitory Newing]] | 56 BROTHER, 25 BELT, RATE | None known |
| [[or|OR]] | 4 | None. The longest, of 11 hours, is in the packed file of the first channel |
| One-off videos | 65 files, among them the four of OR, RATE, and 17 from the [[third-channel|third channel]] | [[sern|SERN]] and [[zoro|ZORO]] |
| Second-channel series | 175: FEND, FOND, ten numbered videos, BROTHER, SLIM, LOCUS, CLEAN, BREADTH, MOTH, DUAL and BROAD | MOTH 46 |

## Public archives

- **[archive.org, unfavorablesemicircle_201912](https://archive.org/details/unfavorablesemicircle_201912):** both main channels, Stabilitory Newing, CULLET and LOYAL. The first channel is one packed file, `youtube1.7z` (298 MB), with 77,442 files inside. The others are single files, 10.6 GB in all.
- **[archive.org, unfavorable-semicircle-archive](https://archive.org/details/unfavorable-semicircle-archive):** one 12.8 GB file, mirrored by Nostalgic from Dom's collection. It has a catalog of what is missing and is the main source for Twitter videos and the third channel. The Internet Archive also [[downloading|gives out single videos from inside it]], without the rest.
- **[First channel on MediaFire](http://www.mediafire.com/?94a040t5vwsprwx):** 77,442 files, a large but incomplete collection. It is the same file as `youtube1.7z`.
- **[BRILL of the second channel](https://web.archive.org/web/20210120150304id_/https://download1321.mediafire.com/4qgau0mp4acg/z3t2rhixsb8hndw/BRILL+series.zip):** a pack of 14 MB kept by the Wayback Machine, with the 100 videos also held here, 99 separate sound tracks and 98 preview pictures.

### Copies that are gone

[[test-log-files#are-the-copies-that-people-said-they-had-saved-still-reachable|Every address of a saved copy]] found in the Reddit threads and on the community wiki was opened on December 25, 2026. These no longer give their files:

| Copy | State |
| --- | --- |
| [Dom's collection on MEGA](https://mega.nz/folder/yQw2RaoR#DP89I-1yRbd_1ABzer1_IA) | The folders open, and all 45 are empty. The copy at archive.org is complete |
| [Second channel on MEGA](https://mega.nz/#F!ThAi2TZT!kFlgV0_JDaFeQdVWmJG7bg) | The folders open, and all 208 are empty. Its BRILL part is the pack above |
| [tomasf's site](http://tomasf.se/projects/semi/videos/) | Not found. It held most of the major videos, among them [[sqen|SQEN]], which is held here |
| [CAB](https://www.unfavorablesemicircle.com/files/ARCHIVE_VIDEO_CAB.zip) and [MUL](https://www.unfavorablesemicircle.com/files/ARCHIVE_VIDEO_MUL.rar), whole series | Not found. Both series are in the large archive |
| The community's video database, as [JSON](https://www.unfavorablesemicircle.com/files/dump-jsonarray.json.gz) or [MongoDB](https://www.unfavorablesemicircle.com/files/dump-mongo.tar.gz) | Not found, and no copy is known |
| [Second mirror](https://files.hitscan.org/files_two/archives/Unfavorable%20Semicircle%20Archive/) of the archive.org files | No answer |

## Twitter videos

The big archive's catalog lists how much of each series survives:

| Series | Saved | Numbers issued |
| --- | --- | --- |
| [[el|EL]] | 1,394 | 4,891 |
| [[ria|RIA]] | 214 | 625 |
| [[lee|LEE]] | 7,653 | 16,384 |
| [[cab|CAB]] | 1,009 | 1,024 |
| [[mul|MUL]] | 3,979 | 4,096 |
| [[april-10|April 10]] | 932 | 932 |
| [[nil|NIL]] | 4,282 | 30,663 |
| [[point|POINT]] | 3,250 | 5,819 |

Some numbers were never seen online: [[channels#totals|the totals]] subtract them[@channels-1]. LEE's numbers run from 0 to 16,323 in the saved clips, but [[lee#where-did-it-end|a few more were likely posted]].

[[depth|DEPTH]], [[second|SECOND]] and [[strand|STRAND]] are listed as missing. This project saved two joined recordings of DEPTH from YouTube, the longer one 4 hours 14 minutes, and found copies of five SECOND clips and two STRAND clips there.

## Other files

- [Flat and 3D composites](https://www.unfavorablesemicircle.com/composites-2021-04-28.zip) up to April 2021.
- The times in the community's video database were [[history#when-was-the-ban|UTC]][@first-channel-2], although they are marked EST and EDT.

## Saving a video without loss <span id="saving-videos-yourself"></span>

[yt-dlp](https://github.com/yt-dlp/yt-dlp) saves a video in every format that YouTube offers. With its repairs turned off, the files stay as YouTube has them. The command of festercluck is the following:

```
yt-dlp --all-formats --fixup never --write-all-thumbnails -w --autonumber-start 0 -o "%(title)s-%(id)s-%(container)s-%(autonumber)s.%(ext)s" ADDRESS
```
