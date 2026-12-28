# Unfavorable Semicircle

Unfavorable Semicircle is the name of a group of YouTube, Twitter and Google+ accounts that posted about 182,000 unexplained videos, mostly from 2015 to 2017. Most are a few seconds long, and in most of these a voice reads one letter or digit. Some contain hidden pictures, 3D objects, texts and computer files, stored in the colors of the frames or in the sound.

The center of this repository is a wiki on the videos. It is separate from the [community's own wiki](https://www.unfavorablesemicircle.com/), on which it builds. With it come the programs and records behind each statement, and the viewers that the wiki uses: a video player, a composite maker, and viewers for 3D shapes and sounds. The videos themselves are not included, apart from ten short ones.

The programs, pages and measurements were made with Claude, an AI model made by the company Anthropic, under the direction of the wiki's owner. The wiki can be read at <https://baldrickoflittlefaith.github.io/unfavorable-semicircle/>. Corrections can be sent as [GitHub issues](https://github.com/baldrickoflittlefaith/unfavorable-semicircle/issues).

The published copy leaves out some working files, test records and parts of data files.

## Main results

| Result | Certainty |
| --- | --- |
| A poem of 19 lines is stored in the sound of FEND, FOND and MAX TEND, as a text file played as if it were a recording. HOLDOUT and RESET STRANGE YD spell a longer version, one noise to a character. The poem was published first by mnat | Proven |
| The sound of DUAL spells "THERE IS ALWAYS MORE", each letter a height of the wave held for about two seconds. Published first by mnat | Proven |
| The pictures have round sizes, such as 512 × 512, once repeated and lost frames are allowed for | Proven for 15 series and videos, very likely for six more |
| The bottom panel of HARVEST shows the reservoir La Grande 4 in Quebec from above. Published first by mnat | Proven |
| The colors of CULLET, STEM and POINT are lists of corners that form 3D objects. Published first by mnat. BREADTH was made in the program Blender | Proven. What the objects represent is unknown |
| Half of the pixels of FOND are the corners of a 3D surface, in the order of Blender's tool Remesh. Published first by mnat | Proven for the corners. The order, and that Blender made it: very likely |
| The sound of LOCK plays the programs of the games Hearthstone and Doom 3 backward. BRINE, LOCUS, BROAD, GOLDEN and HULL play other computer files. Published first by mnat; Piecat and Fufeng Industries had recognized the icons of the two games | Very likely for the two programs in LOCK; the pictures stored in them, which can be drawn from the sound: proven. Proven for the other five videos and series |
| The spoken letters look like random picks. In five Twitter series a random number generator selected them, so they carry no message | Proven. For the original series on YouTube, that they look random is very likely. Whether the letters on YouTube carry a message is unknown; none was found |

What most pictures show is unknown, and the purpose is stated only by [an account that is likely the creator's](wiki/pages/creator/answers.md). The full list, with what was known before and by whom, is in [`findings.md`](wiki/pages/research/findings.md). Open questions and failed attempts are in [`ledger.md`](wiki/pages/research/ledger.md).

## Contents

| Folder | Contents |
| --- | --- |
| [`wiki/pages/`](wiki/pages) | The wiki, as Markdown files. [`home.md`](wiki/pages/home.md) and [`what-is-this.md`](wiki/pages/start/what-is-this.md) are the places to begin |
| [`wiki/`](wiki) | The program that turns these files into a website, with the rules for [writing](wiki/STYLE.md) |
| [`analysis/`](analysis) | One folder for each test: scripts, raw results and figures. Some older scripts have placeholders such as `WORK_FOLDER` for paths; `bash analysis/work-folder.sh ../work` makes a folder `work` beside the repository, in which they run (on Linux; it uses the GNU forms of `cp` and `sed`) |
| [`checks/`](checks) | The check programs offered on the wiki's pages, one folder for each page. Most need only the public videos; some also need a picture, a page or a program file by others, which their tables name |
| [`viewer/`](viewer) | The web server for the wiki, the player with the composite maker, and the 3D viewer |
| [`tools/`](tools) | Programs used more than once |
| [`transcripts/`](transcripts) | The spoken letters of the short videos, as tables |
| [`sources/`](sources) | Saved copies of public pages about the videos. Reddit threads are not published; `tools/get_threads.py` fetches them |
| [`findings/`](findings), [`lock-audio-composites/`](lock-audio-composites), [`stabilitory-newing-composites/`](stabilitory-newing-composites) | Single pictures made early in the work |

The Markdown files can be read here directly. Links written as `[[page]]`, lines that begin with `::` and words in braces, such as `{corrections}`, work only on the built website.

## Set up

On Linux and macOS, and on Windows inside the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/), with git and Python 3.12 or later:

```sh
git clone https://github.com/baldrickoflittlefaith/unfavorable-semicircle.git
cd unfavorable-semicircle
./setup.sh
```

A ZIP file from GitHub is not enough for `./setup.sh --wiki`, which reads the list of files from git.

It lists the programs that are missing, with the command that installs them, and puts the Python packages into the folder `.venv`. The command `. .venv/bin/activate` lets `python3` use them in the present terminal. It changes nothing outside the repository. A copy made with `git clone` takes about 1.6 GB on the disk, of which about 0.65 GB are its history, and `.venv` takes about 450 MB more.

`./setup.sh --check` also runs six quick check programs, and `./setup.sh --wiki` opens the wiki on the computer without the videos: text, tables and saved pictures. It uses port 8793, or the next free one; `./setup.sh --wiki --port 8900` chooses another. `./setup.sh --help` lists the choices for the videos, threads and fonts.

## Reading the poem

[`read_poem.py`](checks/poem/read_poem.py) reads the poem from public copies of three videos and is given none of its words. It needs Python 3 with numpy, which `./setup.sh` puts into `.venv`, ffmpeg and 2 GB of free memory. The commands below make a folder `poem` beside the repository. The program downloads 53 MB from the Internet Archive into it, checks the files, and prints the text.

```sh
. .venv/bin/activate
mkdir ../poem && cd ../poem
python3 ../unfavorable-semicircle/checks/poem/read_poem.py
```

[`read_holdout.py`](checks/holdout/read_holdout.py) reads the longer version from HOLDOUT; `-h` lists its arguments. Further programs that need no other project files are in [`analysis/repeat-page/`](analysis/repeat-page). They are run inside that folder; [`repeat.md`](wiki/pages/start/repeat.md) gives the commands and the expected results.

## Getting started

The other videos are not in the repository. [`tools/get_videos.py`](tools/get_videos.py) downloads them, almost all from the Internet Archive, puts each file where the programs expect it and checks it. Without an option it shows the sizes and the free space, and downloads nothing. It needs Python 3.9 or later, and 7-Zip or bsdtar for unpacking.

| Step | Command | Size and time |
| --- | --- | --- |
| Everything | `python3 tools/get_videos.py --all` | 12.4 GB to download, 21 GB on the disk, and 1 GB more while files are unpacked |
| One part, for a single question | `python3 tools/get_videos.py --series stem` | 73 MB for STEM, 43 MB for LOCK. `-h` lists the choices: channel, series, name and archive. With `--list` added, the program names the files and the size of the download, and downloads nothing |
| Data for the website | `python3 tools/get_videos.py --derive` | With all videos 5 GB more on the disk and about six hours of calculation on six processor cores; with LOCK and STEM alone about 11 minutes, measured on such a computer while it had other work. `--derive --list` names the steps |

A part of the videos is enough for a working website. `--derive` then prepares the videos that are here and prints which are absent. The player, the composite maker and the 3D viewer show those that are here, and a page of the wiki says where a video is missing. After further downloads, the same command adds them.

A download that was broken off continues when the same command is given again. Eight videos are only on YouTube and are not downloaded; the program lists their addresses.

The Reddit threads that the project read are not in the repository either. [`tools/get_threads.py`](tools/get_threads.py) fetches those that a program or a citation needs from the Internet Archive's Wayback Machine, and all of them with `--all`.

The 20 font files that some tests read are free, but not in the repository. [`tools/get_fonts.py`](tools/get_fonts.py) downloads them, 20 MB, and checks each. Fonts that other programs expect on the computer are named at the top of that script.

The website needs ffmpeg, Go 1.24 or later and the packages in [`requirements.txt`](requirements.txt). On Linux and macOS, these commands lead from the repository to the complete website; with `--series lock` in place of `--all` they lead to the one with LOCK alone:

```sh
./setup.sh
. .venv/bin/activate
python3 tools/get_videos.py --all
python3 tools/get_videos.py --derive
viewer/ufsc-viewer -dir viewer
```

It is then at `http://127.0.0.1:8793`. On Windows the downloads work, but the website needs the [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/). The repository should be cloned there too, because two of its files have names that Windows does not allow.

## Building the website

After videos have been added, this command indexes them, builds the wiki and restarts the server, where that runs under systemd. The environment `.venv` must be active. New soundtracks appear in the sound viewer only after `python3 viewer/sounds.py` and then `python3 wiki/build.py`:

```sh
sh viewer/rebuild.sh
```

After a change to a wiki page alone, `python3 wiki/build.py` is enough. In a copy without the videos, or with a part of them, `python3 wiki/text_only.py` takes its place, and `python3 tools/get_videos.py --derive` that of `viewer/rebuild.sh`. The server listens on `127.0.0.1:8793`; [`ufsc-viewer.service`](viewer/ufsc-viewer.service) runs it under systemd.

| Address | Contents |
| --- | --- |
| `/` | Leads to the wiki |
| `/wiki/` | The wiki's home page. `/wiki/all` lists every page |
| `/viewer` | The video player |
| `/viewer#composites` | The composite maker |
| `/3d` | The 3D viewer |
| `/wiki/sound-viewer`, `/wiki/timeline-viewer`, `/wiki/clip-wall` | The viewers for sounds, for upload times and for the short clips |

The wiki's page [`tools.md`](wiki/pages/research/tools.md) describes each viewer.

## Certainty and method

Each result is rated with one of five words of fixed meaning: proven, very likely, likely, possible and unknown. They are defined in [`how-this-project-works.md`](wiki/pages/research/how-this-project-works.md). The [test log](wiki/pages/research/test-log.md) records the tests with their inputs, method, command and result, including tests that failed. Some test records are left out, as stated above. [`proofs.md`](wiki/pages/start/proofs.md) names the programs behind each finding.

## Credits and rights

The work rests on that of the community that has studied the videos since 2015. [`credits.md`](wiki/pages/research/credits.md) names its members and their discoveries, each credited to the earliest dated source found. In December 2026 mnat published [283 findings and programs of their own](https://github.com/MaheshNat/unfavorable-semicircle); [a page of the wiki](wiki/pages/research/mnat-comparison.md) compares them with this one's.

- **Programs** written for this project: [MIT License](LICENSE).
- **Texts, tables and pictures** made for this project: [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0.txt). A link to this repository or the wiki is enough as credit.
- **Not covered by either:** the videos and everything taken from them, such as stills and sounds, and everything in `sources/`, saved pages, quotations, and pictures, sounds, programs, books, word lists and data by others wherever they stand. Wording taken over from the community wiki is not covered either. These belong to their authors.
