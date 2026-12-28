---
title: Downloading the videos
names: [download, downloads, torrent, torrent all videos, download all videos, how to download the videos]
tags: [lost videos, method, tables and lists]
finds: [download everything, where are the videos]
order: 2
section: series
summary: "How to download one video, a series or a season from the public copies, and check that it arrived whole. Two lists give the archive, size and checksum of each file. A table says which public file stands for each path in this project's commands. [[archives|Archives]] describes the collections themselves."
evidence:
  - analysis/repeat-page/get_files.py | the download program
  - tools/get_videos.py | fills a copy of the whole project with the videos, and makes the data for the website
  - tools/get_videos_lists/make_lists.py | makes the lists of tools/get_videos.py from the files held here
  - analysis/repeat/make_table.py | makes the two lists of files from the archives' own lists
  - analysis/repeat/make_table.txt | its totals, and the videos held here that are in neither archive
  - analysis/repeat/held_videos.txt | how many of the videos held are in one of the two archives
  - analysis/repeat/series_table.py | makes the table of series
  - analysis/repeat/or_110001.txt | OR_110001, measured
  - analysis/unlisted-reuploads/compare.txt | the seven reuploads of doubtful origin, measured
---
Nearly every surviving video of Unfavorable Semicircle is public in two collections at the Internet Archive: [the archive of 2019](https://archive.org/details/unfavorablesemicircle_201912) and [that of 2023](https://archive.org/details/unfavorable-semicircle-archive). Neither requires an account. The videos can also be watched here without a download, in the [player](/viewer) and on the [[clip-wall|wall of clips]].

[[repeat|Repeating the work]] provides programs that check this project's results. Most of them retrieve their own videos. The download program below is needed for [[repeat#harvest|HARVEST]], [[repeat#crem|CREM]] and [[repeat#season-8|season 8]] of the original series, for [[repeat#further-results|the programs on the pages of single videos]], and for any other video.

## Lists and download program

The program `get_files.py` needs [[repeat#requirements|Python]] only, without numpy or ffmpeg. The two lists give the archive, path, size and checksum of every video. From the checksum, a short number calculated from the whole content of a file, a damaged copy can be recognized.

::data analysis/repeat-page/get_files.py | The program `get_files.py`, which downloads the videos and checks them ([whole program](/wiki/file/analysis/repeat-page/get_files.py))
::data analysis/repeat/files.tsv | `files.tsv`: 611 files of long videos and small series
::data analysis/repeat/clips.tsv | `clips.tsv`: 100,232 short clips, with series, season and number (11 MB)

1. Save the program and the list wanted into one folder. Open a terminal (PowerShell on Windows), type `cd`, a space and the path of the folder, and press Enter. [[repeat#requirements|The preparation]] is described step by step on another page.
2. Look up the size first. With `--list` at the end, any of the commands below shows the number of files, their total size and their addresses, and downloads nothing.
3. Give the command without `--list`. On Windows, `py` stands in place of `python3`.

| Command | What it fetches |
| --- | --- |
| `python3 get_files.py files.tsv LOCK` | One video, 43 MB |
| `python3 get_files.py files.tsv "FEND 12" --archive 2019` | One copy of a video that both archives have |
| `python3 get_files.py clips.tsv original-series --season 25` | One [[original-series#seasons|season]] of the original series |
| `python3 get_files.py clips.tsv lee --list` | Nothing. It shows the sizes and addresses for [[lee|LEE]] |

The first line printed is the number of files and their size. Then each file gets a line that begins with `ok`, or with `WRONG` if its size or checksum differs from the archive's list. A wrong file must be deleted and the command given again; complete files are not retrieved twice. Without `--archive`, both copies are retrieved where both archives have one.

The videos keep their names in the archive, most of which begin with the sign ♐. The clips arrive one at a time, at about four seconds each. For BRILL or the whole original series, one of the [large files](#large-files) is therefore quicker.

<details class="data" markdown="1"><summary>Every series and video, with its size in each archive and its name in the lists</summary>

"None" for the first channel in 2019 means no single file: its videos are packed in `youtube1.7z` there.

| Channel | Series or video | Videos | Archive of 2019 | Archive of 2023 | Name for `get_files.py` |
| --- | --- | --- | --- | --- | --- |
| First channel | [[brill|BRILL]] | 29,158 | none | 1,594 MB | `clips.tsv brill` |
| First channel | [[original-series|Original series]] | 48,259, nine of them sound only | none | 5,113 MB | `clips.tsv original-series` |
| First channel | [[nameless|(no title)]] | 1 | none | 0.1 MB | `files.tsv "(no title)"` |
| First channel | [[brill-b|BRILL B]] | 1 | none | 0.7 MB | `files.tsv "BRILL B"` |
| First channel | [[delock|DELOCK]] | 1 | none | 3.2 MB | `files.tsv DELOCK` |
| First channel | [[lock|LOCK]] | 1 | none | 43 MB | `files.tsv LOCK` |
| First channel | [[or|OR]] | 3 | none | 77 MB | `files.tsv "OR_*"` |
| First channel | [[per|PER]] | 1 | none | 0.2 MB | `files.tsv PER` |
| First channel | [[quot|QUOT]] | 1 | none | 0.2 MB | `files.tsv QUOT` |
| Second channel | [[brill|BRILL 50000 to 50099]] | 99 | 2.7 MB | none | `clips.tsv brill-50000` |
| Disputed | [[bering|BERING]] | 1 | 4.5 MB | none | `files.tsv BERING` |
| Second channel | [[breadth|BREADTH]] | 2 | 125 MB | 828 MB | `files.tsv "BREADTH *"` |
| Second channel | [[brill-49999|BRILL 49999]] | 1 | 20 MB | 22 MB | `files.tsv "BRILL 49999"` |
| Second channel | [[brine|BRINE]] | 16 | 21 MB | 47 MB | `files.tsv "BRINE *"` |
| Second channel | [[bring|BRING]] | 1 | 9.9 MB | 5.5 MB | `files.tsv BRING` |
| Second channel | [[broad|BROAD]] | 10 | 551 MB | 486 MB | `files.tsv "BROAD *"` |
| Second channel | [[brother|BROTHER]] | 32 | 179 MB | 204 MB | `files.tsv "BROTHER *" --channel second` |
| Second channel | [[clean|CLEAN]] | 8 | 65 MB | 148 MB | `files.tsv "CLEAN *"` |
| Second channel | [[crem|CREM]] | 1 | 0.7 MB | 1.2 MB | `files.tsv CREM` |
| Second channel | [[crimp|CRIMP]] | 1 | 1.2 MB | 1.2 MB | `files.tsv CRIMP` |
| Second channel | [[diagonal|DIAGONAL]] | 1 | 5.0 MB | 18 MB | `files.tsv DIAGONAL` |
| Second channel | [[dual|DUAL]] | 10 | 370 MB | 543 MB | `files.tsv "DUAL *"` |
| Second channel | [[fend|FEND]] | 20 | 95 MB | 438 MB | `files.tsv "FEND *"` |
| Second channel | [[fold|FOLD]] | 1 | 0.5 MB | 0.6 MB | `files.tsv FOLD` |
| Second channel | [[fond|FOND]] | 8 | 322 MB | 153 MB | `files.tsv "FOND *"` |
| Second channel | [[golden|GOLDEN]] | 1 | 104 MB | 290 MB | `files.tsv GOLDEN` |
| Second channel | [[harvest|HARVEST]] | 1 | 389 MB | 405 MB | `files.tsv HARVEST` |
| Second channel | [[holdout|HOLDOUT]] | 1 | 62 MB | 55 MB | `files.tsv HOLDOUT` |
| Second channel | [[hull|HULL]] | 1 | 0.3 MB | 0.3 MB | `files.tsv HULL` |
| Second channel | [[jalvinsach|JALVINSACH]] | 1 | 84 MB | 108 MB | `files.tsv JALVINSACH` |
| Second channel | [[lanyard|LANYARD]] | 1 | 1.1 MB | 1.1 MB | `files.tsv LANYARD` |
| Second channel | [[limit|LIMIT]] | 1 | 19 MB | 0.1 MB | `files.tsv LIMIT` |
| Second channel | [[locus|LOCUS]] | 16 | 2,214 MB | 5,382 MB | `files.tsv "LOCUS *"` |
| Second channel | [[lone|LONE]] | 1 | 0.9 MB | 0.8 MB | `files.tsv LONE` |
| Second channel | [[love|LOVE]] | 1 | 1.6 MB | 0.2 MB | `files.tsv LOVE` |
| Second channel | [[max-tend|MAX_TEND MALFORM]] | 1 | 5.7 MB | 16 MB | `files.tsv "MAX_TEND MALFORM"` |
| Second channel | [[moth|MOTH]] | 55 | 5,026 MB | 1,471 MB | `files.tsv "MOTH *"` |
| Second channel | [[n-brill|N_ BRILL]] | 1 | 118 MB | 242 MB | `files.tsv "N_ BRILL"` |
| Second channel | [[numbered-second-channel|numbers only]] | 10 | 13 MB | 30 MB | `files.tsv "[0-9]*" --channel second` |
| Second channel | [[rapid|RAPID]] | 1 | 20 MB | 133 MB | `files.tsv RAPID` |
| Second channel | [[recover|RECOVER]] | 1 | 0.1 MB | 0.1 MB | `files.tsv RECOVER` |
| Second channel | [[redloc|REDLOC]] | 1 | 2.9 MB | 2.7 MB | `files.tsv REDLOC` |
| Second channel | [[relock|RELOCK]] | 1 | 34 MB | 30 MB | `files.tsv RELOCK` |
| Second channel | [[reset-strange-yd|RESET_STRANGE_YD]] | 1 | 91 MB | 47 MB | `files.tsv "RESET_STRANGE_YD*"` |
| Second channel | [[sqen|RESQEN]] | 1 | 0.8 MB | 0.5 MB | `files.tsv RESQEN` |
| Second channel | [[retio|RETIO]] | 1 | 1.8 MB | 2.0 MB | `files.tsv RETIO` |
| Second channel | [[slim|SLIM]] | 4 | 36 MB | 46 MB | `files.tsv "SLIM *"` |
| Second channel | [[sqen|SQEN]] | 1 | 0.5 MB | 0.5 MB | `files.tsv SQEN` |
| Second channel | [[stem|STEM]] | 1 | 73 MB | 502 MB | `files.tsv STEM` |
| Second channel | [[upright|UPRIGHT]] | 1 | 0.2 MB | 0.3 MB | `files.tsv UPRIGHT` |
| Second channel | [[wingset|WINGSET]] | 1 | 2.3 MB | 1.4 MB | `files.tsv WINGSET` |
| Second channel | [[zufcho|ZUFCHO]] | 1 | 0.1 MB | 0.1 MB | `files.tsv ZUFCHO` |
| Stabilitory Newing | [[belt|BELT]] | 25 | 161 MB | 111 MB | `files.tsv "BELT *"` |
| Stabilitory Newing | [[sn-brother|BROTHER]] | 56 | 82 MB | 125 MB | `files.tsv "BROTHER *" --channel stabilitory-newing` |
| Stabilitory Newing | [[rate|RATE]] | 1 | 11 MB | 7.9 MB | `files.tsv RATE` |
| Twitter | [[april-10|April 10]] | 932 | none | 27 MB | `clips.tsv april-10` |
| Twitter | [[cab|CAB]] | 1,009 | none | 44 MB | `clips.tsv cab` |
| Twitter | [[el|EL]] | 1,394 | none | 41 MB | `clips.tsv el` |
| Twitter | [[lee|LEE]] | 7,653 | none | 225 MB | `clips.tsv lee` |
| Twitter | [[mul|MUL]] | 3,979 | none | 173 MB | `clips.tsv mul` |
| Twitter | [[nil|NIL]] | 4,282 | none | 122 MB | `clips.tsv nil` |
| Twitter | [[point|POINT]] | 3,253 | none | 98 MB | `clips.tsv point` |
| Twitter | [[ria|RIA]] | 214 | none | 6.3 MB | `clips.tsv ria` |
| Twitter | [[574016|574016]] | 1 | none | 0.3 MB | `files.tsv 574016` |
| Twitter | [[ddr-done|DDR_DONE]] | 1 | none | 0.2 MB | `files.tsv DDR_DONE` |
| Twitter | [[fmi|FMI]] | 16 | none | 0.5 MB | `files.tsv "FMI *"` |
| Twitter | [[revi|REVI]] | 1 | none | 0.3 MB | `files.tsv REVI` |
| OT channel | [[cullet|CULLET]] | 1 | 236 MB | none | `files.tsv CULLET` |
| OT channel | [[loyal|LOYAL]] | 1 | 39 MB | none | `files.tsv LOYAL` |
| Third channel (disputed) | [[azo|AZO]] | 5 | none | 370 MB | `files.tsv "AZO *"` |
| Third channel (disputed) | [[cfo|CFO]] | 1 | none | 57 MB | `files.tsv CFO` |
| Third channel (disputed) | [[coef|COEF]] | 1 | none | 2.7 MB | `files.tsv COEF` |
| Third channel (disputed) | [[diff|DIFF]] | 1 | none | 1.0 MB | `files.tsv DIFF` |
| Third channel (disputed) | [[form|FORM]] | 3 | none | 147 MB | `files.tsv "FORM *"` |
| Third channel (disputed) | [[gen|GEN]] | 1 | none | 31 MB | `files.tsv GEN` |
| Third channel (disputed) | [[neo|NEO]] | 1 | none | 382 MB | `files.tsv NEO` |
| Third channel (disputed) | [[node|NODE]] | 1 | none | 91 MB | `files.tsv NODE` |
| Third channel (disputed) | [[port|PORT]] | 1 | none | 64 MB | `files.tsv PORT` |
| Third channel (disputed) | [[root|ROOT]] | 1 | none | 345 MB | `files.tsv ROOT` |
| Third channel (disputed) | [[run|RUN]] | 1 | none | 117 MB | `files.tsv RUN` |

Some videos have two files in one archive, in two formats, and the sizes count both. The file of [[revi#the-sound|REVI]] has its two channels of sound added into one; a [copy on YouTube](https://youtu.be/UY7M225eQ8A) has both.

</details>

## A complete copy of the project <span id="complete-copy"></span>

The repository holds the programs, tables and texts of this project without the videos. {repository} The program `tools/get_videos.py` in it downloads the videos and puts each file at the path that the other programs expect, so that the analysis can be continued from its present state. It uses the functions of `get_files.py` and needs [[repeat#requirements|Python]] only. For the other programs, `./setup.sh` in the same folder installs the Python packages and names every other program that is missing. These commands are given in the main folder of the repository:

```sh
python3 tools/get_videos.py
python3 tools/get_videos.py --all
```

The first command shows what is there, the sizes and the free space, and downloads nothing. The second downloads 12.4 GB, which take 21 GB of disk space once unpacked. After an interruption the same command continues where it stopped. The size and checksum of every file are checked, and files that remain missing are listed at the end with the reason.

| Option | Files chosen |
| --- | --- |
| `--channel twitter` | One group: `first`, `second`, `stabilitory-newing`, `ot`, `twitter`, `third`, `community-wiki`, `tomasf` or `documents` |
| `--series locus` | One series or video |
| `--name "LOCUS 1*"` | The files whose title fits |
| `--collection 2019` | Those from the archive of 2019. `2023` and `web` are the other sources |
| `--list`, added to any of these | The same files, which are named and not downloaded, with the size of the download |

The first channel arrives as `youtube1.7z`, 298 MB, which holds 77,442 files of 7.5 GB together. All but two of its 77,417 short clips are identical to those in the archive of 2023; these two are taken from there. Small requests skip this package: up to 40 files that are together smaller than it are fetched one by one from the archive of 2023. [[lock|LOCK]] alone, at 43 MB, is an example. Of the packed archive of 2023 only the parts that are needed are downloaded, 1.1 GB of 12.8. They are unpacked by [7-Zip](https://www.7-zip.org) or bsdtar, which macOS and recent versions of Windows contain as `tar`. Without either program the Internet Archive unpacks each file by itself, which takes about 25 hours for the 22,735 Twitter clips.

Eight videos that are only on YouTube cannot be downloaded by the program, among them the two joined recordings of [[depth|DEPTH]]. The program lists their addresses and paths.

::evidence tools/get_videos.py | the program

## The two archives <span id="large-files"></span>

| | [Archive of 2019](https://archive.org/details/unfavorablesemicircle_201912) | [Archive of 2023](https://archive.org/details/unfavorable-semicircle-archive) |
| --- | --- | --- |
| Item name | `unfavorablesemicircle_201912` | `unfavorable-semicircle-archive` |
| Holds | The second channel and Stabilitory Newing as single files, mostly in the WebM format served by YouTube, and the [[ot-channel|OT channel]] | All other channels, in one file of 12.8 GB. The second channel is mostly in MP4, with only three videos of [[moth|MOTH]] and nine of [[dual|DUAL]] |
| First channel | All of it in one file, `youtube1.7z` (298 MB), which unpacks to 7.5 GB | As single videos inside the large file |
| Checksum published | SHA-1 of each file | SHA-1 of the large file, and in it a CRC-32 of each video |

The large file of 2023 need not be downloaded whole. The Internet Archive also gives out single videos from inside it, at an address of this form, with every special character of the inner path written as a code:

```
https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/Unfavorable%20Semicircle%20Archive%2FThird%20YouTube%2F%E2%99%90PORT.mp4
```

A script made the two lists from the archives' own file lists.

### Files in neither archive

<span id="or-110001"></span>OR_110001, a video of 11 hours described under [[or|OR]], is in neither list above. It is public only inside `youtube1.7z` of the archive of 2019 (661,450,702 bytes, 990,000 frames). The program [7-Zip](https://www.7-zip.org) unpacks it alone: `7z e youtube1.7z -r "OR_110001*"`.

No public copy is known of [[sern|SERN]], [[zoro|ZORO]], BRILL 50088, the lost BRILL videos and most of DEPTH, SECOND and STRAND as separate clips. [[missing-videos|Missing videos]] and [[archives]] give the gaps of the other series.

<details class="data" markdown="1"><summary>Videos that are public elsewhere: DEPTH, SECOND, STRAND and BRILL 37067</summary>

This project holds 100,581 [[channels#totals|videos as files of their own]], and all of them but BRILL 37067 are in one of the two archives with identical content [@1]. The identical files number 100,612, because some videos are held in two formats or as second copies. The following originals or copies of originals are not in the two archives. All of them came from public pages:

| Video | Source |
| --- | --- |
| [[depth|DEPTH]], two joined recordings | YouTube: [long](https://youtu.be/k77jUxAMAo0), [short](https://youtu.be/EZjXKBDxSE0) |
| [[second|SECOND]], five clips | YouTube: [737](https://youtu.be/FC3TFXtwRKo), [2054](https://youtu.be/vOra5i8zTsE), [2055](https://youtu.be/ti-dVW442Q4), [2057](https://youtu.be/9tj_mZ8aAaE), [2106](https://youtu.be/r9Fsa2TjMXA) |
| [[strand|STRAND]], two clips | YouTube: [0](https://youtu.be/Zi-uLgHqHm0), [1](https://youtu.be/_rWvYAIGyHo) |
| [[brill|BRILL 37067]] | YouTube: [copy](https://youtu.be/nTceMc5r1Jw) |

</details>

<span id="unverified-copies"></span>Seven further reuploads, posted on YouTube by other people between December 2020 and June 2025, are held, and the authenticity of six has not been established. They are not presented as the creator's videos on this wiki, although some searches of all soundtracks included them. The six could be lost videos, altered copies or imitations. No original, no dated list with their titles and no statement of their source is held that could decide it. The seventh, 230511, is very likely a copy of a known video.

<details class="data whole" markdown="1"><summary>The seven reuploads: who posted each, what it contains, and what is known of its origin</summary>

| Title | Posted by | Contents | Origin |
| --- | --- | --- | --- |
| [LAN 46](https://youtu.be/dlF3CK1TgOM), [WHR 27](https://youtu.be/eMac1rb_sY4) and [XR 44](https://youtu.be/uyC9p_vEv1E) | "Unfavorable Semicircle - Found", June 19 and 20, 2025 | 21, 3 and 26 seconds, 640 × 480 pixels, with sound. LAN shows blurred lights, WHR white shapes on black, and XR a small square that changes color | Not established. The channel calls its videos things that its owner "or others have recovered," without naming a source. The titles are not in the community's wiki, the saved Reddit threads or the saved lists of titles |
| [BRILL 50100](https://youtu.be/AxUNUKdJ1eI) | "unfavorable semicircle [ARCHIVE]", December 31, 2020 | 6 seconds, black and silent | Not established. The last [[brill|BRILL]] video known is 50099. All 99 saved clips from 50000 to 50099 have sound |
| [unfavorable semicircle](https://youtu.be/LktOEvuf53c) | "qxjz", April 12, 2021 | 11 seconds of changing flat colors, with sound | Not established. It has no other title, and no source is given |
| [TULLY](https://youtu.be/WDrP-kR5mFE) | "Stabilitory newing", September 20, 2021 | 25 seconds, silent: white bars on colored noise | Not established, and doubtful. The community [[channels#copies-and-mirrors|lists this channel as fake]]. It was made on February 13, 2021, more than three years after the real [[stabilitory-newing|Stabilitory Newing]] was deleted |
| [230511](https://youtu.be/l0UKrcynyKY) | The same channel, February 16, 2021 | 4 seconds, silent: a brown square in a black border | Very likely a copy of the [[original-series|first channel's]] ♐230511, which is in both archives. The color agrees within 3 of 255 levels, and the dot is at the same place |

The test log describes [[test-log-files#are-seven-reuploads-found-on-youtube-genuine|the comparison]].

</details>

## For continuing the research <span id="for-continuing-the-research"></span>

A visitor who wants only the videos does not need this part. It concerns the website, the sources and the commands of a copy of [the repository](#complete-copy).

### Website data, Reddit threads and fonts <span id="website-data-reddit-threads-and-fonts"></span>

The website needs further data made from the videos, such as the color of each frame. The page of the repository, `README.md`, gives the commands. A part of the videos is enough: the website then shows these, and says where one is missing.

The Reddit threads that this project read are not in the repository. `python3 tools/get_threads.py` fetches those that a program or a citation needs from the Internet Archive's Wayback Machine, slowly and as text; with `--all` it fetches the others too, in several hours.

::evidence tools/get_threads.py | the program for the threads

Some tests of the tiny text in [[golden|GOLDEN]] compare it with common typefaces. The 20 free font files that they read are not in the repository either. `python3 tools/get_fonts.py` downloads them in the versions used and compares each with its checksum.

::evidence tools/get_fonts.py | the program for the fonts

### Commands with local paths <span id="local-paths"></span>

Many commands in the [[test-log]], and the lists of files at the foot of each page, name files in this project's own folder. A reader who has the repository can fetch the videos into the same paths with [`tools/get_videos.py`](#complete-copy). For a single command, the videos can be replaced by public files. The scripts and results can also be read under [[files|All project files]].

| Path in a command | Public file |
| --- | --- |
| `one-offs/`, `brine/`, `stabilitory-newing-BROTHER/`, `stabilitory-newing-BELT/`, `archive-org/unfavorablesemicircle_201912/` | The file of the same name in the archive of 2019. For the first channel's single videos, that of 2023 |
| `archive-org/first-channel-clips/original/` and `/brill/` | `clips.tsv`, under `original-series` and `brill` |
| `archive-org/unfavorable-semicircle-archive/extracted/` | The same path in the archive of 2023 |
| `viewer/composites/NAME.rgb` | The average color of each frame of the video NAME, three bytes a frame. `composite.py` calculates the middle color in its place |
| WORK | A folder made from the project folder. [[test-log-letters]] explains it |
