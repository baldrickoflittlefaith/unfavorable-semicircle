# How pages are written

One file per page in `pages/<section>/<name>.md`. `<name>` is the address (`/wiki/<name>`), lower case with hyphens, unique across the wiki.

    ---
    title: HARVEST                     (no ♐; the summary or text can mention it)
    summary: One plain sentence that says what it is and why anyone would care.
    date: 2016-10-10                   (first posted; optional; sorts the menu)
    until: 2016-10-13                  (last posted; optional, for a series or an overview of several videos. The header then shows both days)
    also_posted: {Second account: "November 25 to December 31, 2017"}   (optional: a further line of the header, for a page on two accounts)
    channel: "[[second-channel|Second channel]]"   (optional)
    length: 9:43:20                    (optional)
    count: 16                          (series only)
    group: second                      (series and single videos only: first, second, stabilitory-newing, twitter, ot or disputed)
    state: partly solved               (solved, partly solved or open; about the picture or shape. Goes with group. Readers see "form recovered", "partly recovered" and "open", and beside a recovered picture "subject unknown", or the words in "subject:")
    picture: one still color            (optional; takes the place of these words in the box of a video whose picture is one still color or is seen directly, so that nothing is hidden in its frames)
    shows: "One chart of 99 × 99 colors, over and over"   (one short phrase, used in the table of series and on "Find a page"; may hold [[links]])
    finds: [lost videos, missing videos]   (optional: what a reader may type in the search box, in small letters, for which this page is the answer. It then comes first)
    held: 1,394                        (how many we have: all, none or a number. Leave it out for a single video we have)
    family: 3D shapes                  (its group in the menu, in the sections that have groups, see Groups)
    families: [brill-family]           (optional; pages in pages/families/ it belongs to, by name. Not the same as family. See Families)
    tags: [flat picture, handshake]    (what is true of it, see Tags)
    order: 1                           (optional; lower comes first; default 50)
    section: findings                  (optional; puts the page into another section, see Sections, without moving its file or changing its address)
    also: {sound: }                    (optional; further sections whose menu shows the page too. Where the section has groups, name one: {first-channel: The numbered videos}. A second group of the page's own section is given in the same way)
    menu: Open problems                (optional; a clearer or shorter name for the menu)
    filter: Filter the tests           (optional; a box with these words above the text, which hides the table rows, or the entries of a test log, that lack the words typed)
    filter_with: [findings-sound]      (optional; with filter: pages that continue this one. The line under the box says how many of their rows match, and links there with ?filter=WORDS)
    was: [harvest-pattern]             (optional; old page names this page took over. Their addresses and [[links]] lead here)
    sources: [HARVEST]                 (community pages used, by exact file name without .md; also https:// links, as "https://... | words to show")
    evidence:                          (our own scripts and outputs, path from project root, then | note)
      - analysis/hunt/audio/h3.py | averages the buzz and wraps it at 220.5 samples
    ---

Then Markdown, starting at `##` (the title is added for you). On a line of its own:

    ::video one-offs/harvest | optional caption
    ::video series/moth-0                                (any video of a series: the reader can step through or pick the rest)
    ::video nil | optional caption                       (a series of short clips: el ria lee cab mul april-10 nil point fmi brill original-series)
    ::video original-series@565612 | caption             (begin a series of short clips with the video of that number)
    ::video original-series@565612@alone | caption       (that clip alone, without the playlist)
    ::composite one-offs/harvest | optional caption      (add @540.6 to set a width)
    ::composite clips/season-4@68 | caption               (one series of the original channel, a pixel per video; put several inside <div class="tiles big" markdown="1">, which keeps pixels sharp; for drawings and screenshots with letters write class="tiles big drawn")
    ::cloud one-offs/harvest | optional caption          (draggable 3D composite, see below)
    ::image HARVEST_composite.png | caption              (file in the community wiki's docs/, or a path from the project root)
    ::image analysis/x/y.png | caption | 3D: models/name@0,0,1.8      (a button under the picture opens the same thing in 3D in its place, and loads nothing before; buttons with views may follow as in ::cloud)
    ::sound analysis/voice-hunt/clips/NAME.mp3 | caption   (a short sound to play; keep it under a minute)
    ::evidence analysis/hunt/audio/h3.py | what it shows      (a file, or a whole folder)
    ::data transcripts/twitter/el.csv | title of the pane     (a closed pane: the first 40 rows, and a link to the whole file)
    ::files                                              (every project file, with a search box)
    ::series second                                      (table of every page with that group: name, date, videos, what it shows, state)
    ::list second-channel                                (every page in a section, except the page it is on)
    ::part what-is-this#five-videos                      (the text under a heading of another page, found by the id in its <span>, so that two pages show the same words)
    ::family                                             (only on a page in pages/families/: the table of its members)
    ::timeline                                           (the timeline viewer; used once, on timeline-viewer)
    ::wall                                               (the wall of clips; used once, on clip-wall)
    ::videos                                             (the table of all videos; used once, on videos; wiki/videolist.py makes it with every build)
    ::compared analysis/compared-page/table.html         (the table of all series; used once, on compared)
    ::catalog analysis/soundtracks-page/table.html     (the table of all soundtracks; used once, on soundtracks; table.py makes it)
    ::bytes Moon, 42 | caption                           (a word to type, seen and heard as sound; used once, on audio-composites)

**Groups.** The sections of the first channel, the second channel, Twitter, and Other channels are split into groups, listed as `FAMILIES` at the top of `build.py`. The pages of the other sections stand in one list, by `order:`, and have no `family:`. In a section with groups a page has one, in `family:`. The section's own guide has `order: 1` or less and no family, and stays on top. To choose:
- Ask what a reader would look at next. That page's group is usually the right one.
- Go by what the page has shown, not by what its name suggests. MOTH is a flat chart, so it is with the pictures and not the 3D shapes.
- Two that fit equally: take the one about what you see, then what you hear. The other can be a tag.
- A new group needs at least two pages, and a name that is true of every page in it.

**Header and menu.** The header of every page holds the search and the four tools that open any video (`HEADER` in `build.py`): the player, the composite maker, the 3D viewer and the sound viewer. The menu at the side holds what is read or browsed. The links under a video lead to the same video in another tool. A new tool goes into the header only if it opens any video; otherwise it has a page in the menu.

**Sections.** The sections are listed as `SECTIONS` at the top of `build.py`, in menu order, each with one line for the home page. The line may hold `[[links]]`. `CAPTIONS` gives the small headings between them. Every section has a page at `/wiki/NAME`: its guide, if a page has that name (`twitter.md`, `findings.md`, `series.md`, `test-log.md`), or else a list of its pages that the builder makes. A page belongs to the section of its folder, unless `section:` names another: `findings`, `series` and `test-log` have no folder of their own. "Recent activity" is in the menu only while `activity: yes` stands in `repository.yaml`; no page links to it, because the public copy does not have it. No page may take the name of a section for another purpose.

**Links to one video of a series.** `/wiki/brill?video=1200` opens the page with that video in its player, or with the nearest one held. The search box offers the same for "BRILL 1200", and for a number alone, which it takes as a title of the original series.

**Families.** A family is a set of videos that belong together wherever they were posted: the same picture, song or method. Each has a page in `pages/families/`, and its members name it in `families:`. Don't confuse this with `family:`, which is the group in the menu.
- Make one only on evidence, and for two pages or more. A similar name is not evidence. The two BROTHERs were compared and don't match, so they are not a family.
- A member stays one page, with one address, in its channel's section. The menu also lists it under its family, and it gets a line at the top that links there. Previous, Next and the line above the title follow the channel.
- All family pages are built alike: the pictures side by side, `::family`, then "How we know", then anything else. The page needs `shows:`, a short phrase that ends the line on each member's page.
- "How we know" has one line for each member, and the table takes its last column from it. Start the line with one of these, then the member's link:

      - **Starting point.** [[lock|LOCK]], the first ...        (the one the others are compared with; leave out if there is none)
      - **Proven.** [[relock|RELOCK]] is LOCK's picture again ...
      - **Likely.** [[crimp|CRIMP]] ...

- Where one word holds for all members, a sentence above the list says so, and each line starts with the word in a comment, `- <!--Proven-->[[lock|LOCK]]`, which the table reads and the page does not show.
- **Proven** means somebody measured it, or anyone can check it by looking or listening, and luck can't explain it. Say how.
- **Likely** means a fit seen by eye, a name, or somebody's word, the 2022 answers included. Say what is missing.
- If only part is proven, say which part. The build reports an unknown family, a member without a line, and a line without a member.

**Tags.** A tag is something true of a page that cuts across sections. Give one only when the page itself says so, shows why, and calls it proven or very likely. "Likely", "some hear" and "looks like" are not enough: a missing tag is better than a wrong one. The build refuses any tag that is not here:

| Tag | Give it when |
| --- | --- |
| LOCK picture | It shows the picture of [[lock|LOCK]] or part of it, or is about it |
| BRILL picture | It shows the picture of [[brill|BRILL]] or part of it, or is about it |
| HARVEST picture | It shows the picture of [[harvest|HARVEST]] or part of it, or is about it |
| one pixel per clip | Its picture is made from a series of short clips, each of which gives one pixel or a few |
| one pixel per frame | Its picture is made from the frames of a video, one pixel for each |
| picture from bars | The heights of moving bars, frame after frame, draw its picture |
| stacked frames | All its frames laid over one another make a picture or a solid |
| 3D shape | Its colors, frames or connections make a shape in space. A flat sheet or a line doesn't count |
| two pictures in one | The pixels of two pictures alternate in it |
| edges that join | Copies of the picture join up at the edges, like tiles |
| short clips | A series of many videos of a few seconds each |
| text in a picture | The picture has writing in it |
| text in colors | Its colors are text, throughout or in one part, such as the marks in the corner of a picture |
| still picture | The screen shows one picture, or plain black or white, that does not change |
| moving picture | The screen shows shapes or patterns that change, not one flat color after another |
| voice says letters or numbers | The usual voice does so. Where no copy of the sound is held, listeners reported it. Such a page has "speech" too |
| speech | Somebody speaks in it: [[unknown-voice|the usual voice]] or another. A sound that only resembles speech does not count |
| spoken words | The voice, or another, says or spells a word or a sentence, or listeners reported one. Single letters and digits without a meaning do not count |
| known song | A song in it has been named, and matches |
| text in the sound | Its sound holds letters or words that are stored or spelled in the wave, not spoken |
| computer file as sound | Its sound is a computer file played as if it were a recording, wholly or in part. Text files have the tag "text in the sound" |
| game file | A file of a computer game, or of a program for making games such as the Unreal Engine, is in its sound |
| the poem | It holds [[poem|the poem]], as text, spelled in noises or read aloud, or shows how it was read |
| handshake | The [[handshake]], a loud buzz of one second, was found in it, whole or in part |
| static | Bursts of static in place of the voice |
| sound used again | The same recording, file or text is in the sound of another video or series. The voice and the handshake don't count |
| sound not explained | Nobody knows what its sound is. A video of which only a part is unknown doesn't get it |
| silent | No sound at all |
| Blender | Its shape was made in the 3D program Blender, or has the order in which one of its tools writes a list |
| chosen at random | A random number generator selected its letters, sounds or titles, or the page tests this |
| found by the community | It names the community member who first found its picture, shape, song or meaning, or the thing that it is about |
| found by this project | The main thing known about it was found here, first or separately from somebody else. In the second case the page names the other, and has the next tag if it was mnat |
| first published by mnat | mnat, a member of the community who works independently of this project, was the first to publish the main thing known about it |
| in the 2022 answers | It says what the [[answers|answers]] of June 2022 say about it |
| lost videos | Some or all of its videos are not known to be saved anywhere, or it holds copies of such videos, or the page is about lost and missing videos |
| nothing held | No copy of the video is held or known, only its title, date or a description |
| disputed author | The video or account may not be by the original creator |
| who made it | It gives evidence on who made the videos, or on whether two accounts belong together |
| accounts | It describes an account or its end, or gives evidence on whose an account is |
| creator's words | It is about something that the creator, or an account that is likely the creator's, wrote or posted outside the videos |
| copies and fakes | It is about imitations and forgeries, or how to make one |
| start here | It can be read first, without knowing the subject |
| dates | It puts events or uploads in the order of time |
| method | It says how something is done or tested, so that a reader could repeat it |
| tables and lists | One table or list covers many videos, results or questions |
| interactive | It has a tool, a wall, or a list or table with filters to use on the page itself |

A new tag needs at least three pages. Add it to `TAGS` in `build.py` and to this table. A tag that gets another name goes into `OLD_TAGS`, so that its old address leads on. The reasons for the present set are in `analysis/tags/DESIGN.md`. Channel, year, state, and series or single video are in the header already, so they are not tags. "Find a page" is divided by channel, and its search field finds a year. `python3 analysis/cleanup/tags.py` lists the pages of each tag. Each tag has a page, `/wiki/tag/handshake`.

**Tables.** On a phone, each row of a table with three or more columns becomes a block, with every heading repeated in front of its cell. A table of short values, which is read by comparing its columns, stays a table if `<!--table-->` stands in one of its headings. So keep headings short, and put what the row is about in the first column. The build reports a row with more cells than headings, because the extra ones would not show.

**Test logs.** On a page called `test-log-...` every entry under `###` is folded to its heading and its first paragraph, so the first paragraph has to be the answer. A link to the heading opens the entry. Entries stand under the subject or video they are about (`##`), not under the newest. Moving an entry on its page does not change its address, but "above" and "the next entry" may become wrong: link instead. The index, `test-log.md`, has the same subjects in the same order.

**Long cells.** `SHORT <!--more--> REST` in a table cell shows the short form, and a press opens the rest below it. The column "Known before" of the findings uses it: names and dates first, "In part:" before them where only a part was known, nobody left out. The rest says only what the short form lacks, such as what each person did. It repeats no date, and it is left out where nothing remains to be said.

**Abbreviations in test logs.** WORK, PYTHON, `NOISE`, "list `name`" and the like are explained at the top of every log page that uses them, from `WORDS_OF_LOGS` in `build.py`. A new one that several entries share is added there.

**Texts of pictures.** The caption without its links becomes the text for screen readers. The build reports a "<" in any `alt`, `title` or `aria-label`.

**Counts.** Never type the number of tests: write `{count:log}`, and the builder fills in the present number of entries. `{count:affected}` and `{count:unaffected}`, or any other decision in `analysis/reconcile/entries.tsv`, work in the same way, anywhere on a page. `{count:questions}` is the number of open questions on all ledger pages, and `{count:ledger-sound}`, `{count:ledger-pictures}` and `{count:failed-attempts}` that of one page. `{count:all-findings}` is the number of rows on the three pages of findings, and `{count:findings}`, `{count:findings-pictures}` and `{count:findings-sound}` that of each. The totals of the table on `channels.md` are `{count:videos-online}`, `{count:videos-held}`, `{count:videos-lost}`, `{count:videos-first-channel}` and `{count:videos-second-channel}`. `{count:repeat}` is the number of results in the first table of `repeat.md`, `{count:repeat-more}` that in the second, and `{count:files-as-sound}` the number of videos and series in the table of `audio-composites.md`. After a `|`, `words` or `Words` writes a number below 100 in words, and `thousands` rounds it: `{count:videos-online|thousands}`. `{count:repeated}` and `{count:waiting}` are counted from the two lists of `reconcile.md` itself: tests that have left the list "Run again", and tests that still stand in either list. A folded heading that begins with a count or has one after a colon ("11 questions", "Shapes: 23 findings") is compared with the rows or points inside, for the words rows, questions, findings, attempts, entries, searches and tests. The build also reports a log entry that is missing or out of order in `test-log.md`, and any page or cited file with a word from the lead's private list (`wiki/checks.py`).

**Other names.** `names: [composite, "webdriver torso#a-test-channel-of-youtube"]` in a page's header lists what else a reader may call its subject: names of the community's wiki, other spellings, usual words, "list of ...". Each becomes an address that leads to the page (`/wiki/webdriver-torso`) and a word for which the search puts the page first. Behind a name may stand the heading that answers it (`#...`), or a view (`?sort=-length#the-table`). The rules:
- A name belongs to one page. The build refuses a name given twice, and one that is the address of a page, of a section or of an old page.
- A name with several meanings (speech, code) goes into `several:` in `wiki/names.yaml`. Its address opens the search with the word filled in. Names of what is not a page, such as the player, stand there under `other:`.
- Capitals, spaces, underscores and signs need no line: `/wiki/LOCK` and `/wiki/Max_Tend` are found by rule. ⊕ is read as "sn-".
- `was:` is for addresses this wiki once had. `finds:` is for words that only the search needs, and that several pages may share.
- Links in the text use the name of the page, never another name.
- `node tools/names_check.mjs --server http://127.0.0.1:8793` shows where the terms of `analysis/other-names/terms.tsv` lead.

**Merging pages.** Move everything across, put the old name in `was:`, then delete the old file. Until it is deleted the build prints a PROBLEM and links still go to the old page. Links to a heading, `[[old-name#heading]]`, need a heading with that name on the new page; the build says which don't find one.

**Made for you.** Each page gets its open questions from the ledger, and a line naming up to five other pages that mention it and that its own text doesn't link to. Link to them in a sentence that says why, and they leave the line. Pages about videos also link to their family at the top, and end with the others in their group. These come from `families:` and `family:`, so don't write such lists by hand. Do write the sentence that says why two pages belong together.

**For search engines.** The summary is also the description of the page that a search engine, or a chat in which somebody posts the link, shows. So it must make sense without the title of the site.

**For newcomers.** The builder also adds one short line under the first sentence that leads to "What is this?" and the glossary, which say what Unfavorable Semicircle, "this project" and "the community" are (not in the start and research sections), a "how it works" link under every composite and 3D shape, and a link from the state of the picture to what recovered, partly recovered and open mean. So a page about one video needn't explain the project or composites again.

**Series.** A page about a series gets its player even without a `::video` line: it goes at the top. Write the line to choose the place, the first video or the caption. The caption is hidden while another video is showing. Only the first video of a series on a page gets the picker.

**3D composites.** Keys are in the address of the 3D viewer: `one-offs/lock`, `all/moth` (a whole series), `clips/el`. After the key, in any order, each optional:

    ::cloud all/dual@-0.62,0.42,1.5@solid@turn | caption
        @-0.62,0.42,1.5   where to start: turn, tilt, zoom. Set the view you want in the 3D viewer and copy this from its address
        @solid            light it like an object
        @turn             turn slowly until touched (not for readers who ask for less motion)
        @plain            the drawing and the caption alone, without buttons and the automatic line
    ::cloud all/moth | Turn it, or press a button | Edge-on @0.83,0 | From above @0,1.57,2@solid
        each part after the caption is a button: its name, then the view

A reader sees the drawing and the caption. The buttons and the automatic line stand behind one closed line, "Controls". It is open when the caption speaks of a button, or names one in quotation marks ("Discs").

**Any other 3D drawing.** If a picture shows something in three dimensions, make it something the reader can turn. A short script saves the points and lines with `tools/model.py` (its top explains how; `analysis/stem-size/models.py` is an example), then run `viewer/clouds.py`. It gets a button for each named part, and opens at `/3d#models/NAME` too.

    ::cloud models/stem-parts@turn | caption

Use `faces()` of `tools/model.py` for a solid: filled, shaded faces show it better than points (`::cloud models/cullet-surface-smooth`; `analysis/shape-tools/surfaces.py` is the example).

**Links to a view.** The viewers keep their whole state in the address. Set the view, copy the address from `/3d`, `/wiki/timeline-viewer`, `/wiki/clip-wall`, `/wiki/compared` or `/wiki/sound-viewer`, open it once to check it, and link it in the sentence or caption that it illustrates.

    /3d#one-offs/stem@-0.62,0.42,0.9@order=0,42,line@fit=0        play frames 0 to 41 in the order sent, joined by a line
    /3d#one-offs/stem@0.3,0.4,2.2@order=42,12288@copies           with the turned copies averaged; mean=N averages N neighbors
    /3d#all/dual@3.14,0,1.3@slice=blue,37,6                       a slice: color, middle, thickness; or a direction, X,Y,Z,middle,thickness
    /3d#series/slim-0@-0.62,0.42,1.2@beside=series/slim-3         two shapes that turn together
    /wiki/timeline-viewer#2016-02-25T14:30/2016-02-26T05:00       a stretch of time, UTC; add &only=depth,harvest to limit the series
    /wiki/timeline-viewer#at=brill:40220                          one upload
    /wiki/clip-wall#season-4&w=68                                 a series and its width; &cell=25 sets the size of a square
    /wiki/compared?made_fps=25&saved_fps=30#the-table             the rows that match

These `@order`, `@slice`, `@copies` and `@beside` parts work in the address only, not in a `::cloud` line.

**Short clips' thumbnails.** If the build says some clips have no thumbnail, run `nice python3 tools/clip_thumbs.py` and build again.

Gallery thumbnails that only a browser can draw (models and films) are made by `node tools/gallery_thumbs.mjs`. The build names this command when one is missing.

Links in the text can stay as they are: pictures open on top of the page, and a link to a picture file does too.

Link with `[[harvest]]` or `[[harvest|other words]]`. Keep outside links as normal Markdown.
To link words to a project file, write `[words](/wiki/file/analysis/FOLDER/FILE.txt)`. The build publishes the file and reports a missing one.

## Citations, programs to check a page, and addresses

**A result carries a citation.** A number, a comparison or an outside statement in the text is followed by a mark, `[@3]`, before the period. It becomes a small 3 that leads to entry 3 of the list "Sources and programs", which the build puts at the end. `[@3, 4]` gives two, and `[@holdout-3]` a citation of another page. That one gets a number too, after the page's own, and its entry in the list names the page it comes from. No marks in headings, in `summary:` or in captions that already name the file.

The entries stand in `wiki/cites/PAGE.yaml`, one file for each page, so that two people never edit the same file. One run of a program is written once and shared by all statements that rest on it:

    inputs:
      "FEND 12": {file: "FEND 12-aHdHjDQxbOo.webm", from: "https://archive.org/download/...", sha256: 85f5744d...}
    runs:
      read:
        program: checks/poem/read_poem.py
        program_sha256: 9558c4ad...
        command: "python3 read_poem.py"
        inputs: ["FEND 12", "FOND 0", "MAX TEND"]
        output: analysis/poem-page/read_poem.txt
        date: 2026-12-25
        log: test-log-sound#how-exactly-can-the-poem-be-measured
    cites:
      3: {run: read, says: "A program that is given no word of the poem prints 565 of its 570 letters and punctuation marks", place: "the last 19 lines"}
      19: {says: "The probable creator mentions a poem", author: "@unfavorablesem", published: 2022-06-02, address: "https://...", copy: "https://web.archive.org/..."}

- **Nothing is guessed.** A field that neither the log nor a new run gives is left out. The page then says "Not recorded", and the build counts it. `inputs_said:` holds the words of the log about the inputs when there is no list with SHA-256.
- **A number is lasting.** The number in the text is the number of the entry, whatever its place on the page. It is never used again. A citation that falls away stays in the file with `retired: 2026-12-30` and `why: "..."`. Its permanent address is `/wiki/cite/poem-3`, also after the page is renamed. The build compares with the last commit and reports a number that is gone.
- **The program is linked as it was when it ran.** If its SHA-256 has changed since, the link leads to the old version, taken from git, and the entry says so. A version that was never committed is a PROBLEM: commit a program before it is changed again. The public copy has no old commits. If the only changes since the run are to words, comments or paths, compared line by line, `reworded: SHA-256 of the present file` in the run says so on the page, and the link leads to the present file. For every other change, run the program again.
- **An input that has changed is named too.** The build compares every input file of the project of up to 20 MB with the noted SHA-256. It counts the citations whose input differs, their entries say so, and `tools/cite.py status` lists them. `tools/cite.py renew PAGE RUN` runs the program again with the present files and brings the entry up to date in its place.
- **`wiki/repository.yaml`** holds the address of the public repository and its commit. While it is empty, programs are linked on this site.

**Four commands save the typing.** `tools/cite.py run` runs a program, compares the output with the saved one, and writes down the whole run with every SHA-256. This is the best way, since most programs take seconds. `tools/cite.py renew PAGE NAME` does the same for a run that is noted already, and can add inputs that were not listed. `tools/cite.py log PAGE NAME test-log-sound#ENTRY` takes from a log entry what it states. `tools/cite.py add PAGE "statement" --run NAME` adds the entry and prints the mark. `python3 tools/cite.py -h` has examples.

**From `evidence:` to citations.** The `evidence:` list goes on working. `tools/cite.py draft PAGE` prints a proposal for each of its lines, with the fields that the test log states beyond doubt. A person then chooses the sentence for each, runs the program again where that is possible, and removes the line from `evidence:` when it is cited. Files that no sentence rests on may stay there.

**Proofs of the findings.** The tables on proofs.md, and the word "Proof" beside each finding, come from `analysis/proof-chains/claims.tsv`. After a finding is added or reworded, or a check program is added, name the steps in `analysis/proof-chains/make.py` and run `python3 -B analysis/proof-chains/make.py`. The build reports findings that differ from the list.

**"Check this page".** A page gets this box when `checks/PAGE/checks.tsv` exists. It has a heading and one line for each program, separated by tabs:

| Column | Content |
| --- | --- |
| file | the program, in the same folder |
| shows | the result, as a statement |
| anchor | the address of the section it belongs to, without # |
| videos | file names as in `analysis/repeat/files.tsv`, separated by `; `. The build adds source and size. `none` if there is none |
| other_inputs | further files, separated by `; `, each in one of three forms. May be empty. Modules that the program imports are found by the build |
| command | as typed in the folder with the programs |
| expected | what the output must show |
| control | what a wrong place, order or key gives |
| seconds, megabytes | time without the download, and the largest memory, both measured. Empty until they are; the build counts these |
| inputs_sha256 | `SHA-256 NAME`, separated by `; ` |

The forms of `other_inputs`, from which the build makes a link with the true size of the file:

- `nil.txt` or `../posting-machine/nil.txt` for a file in `checks`, and `/analysis/videos.csv` for one elsewhere in the project. Words in parentheses may follow. A file of up to 3 MB is also put into the .zip.
- `HARVEST-picture.png (written by ../true-sizes/picture_size.py HARVEST ♐HARVEST-Zi0Xvn2AeFc.webm)` for a file that another program of `checks` writes.
- `Qt5WebKit.dll (30,462,464 bytes, in the installer of Shotcut 16.05: https://...)` for a file of somebody else that this site does not offer.

An entry in any other form is reported. The line "Needs" (numpy, Pillow, ffmpeg) is read from the imports of the program.

The sign ♐ stands in commands, file names and programs without the invisible sign U+FE0E, which the build adds in ordinary text only, because no file has it in its name. The build reports one that slips in. File names in a page's text therefore stand between backquotes.

A page without a program gets one line at its end that says why, from `checks/no-program.tsv` (the page, the reason in one or two sentences, with links to the page that has the check, and "yes" or "no" for whether the page shows the line, separated by tabs). "no" stands for a page that claims no result of its own, such as a tool, a list or the glossary. The line disappears when the page gets a program. `python3 tools/cite.py status` names the pages that have neither.

The programs lie only there. If an older path must go on working, it becomes a link (`ln -s`) to the file in `checks/`. The build makes the .zip and reports a missing file, column or address. `python3 tools/cite.py status` lists the pages without programs or citations.

**Addresses last.** Every heading and folded block has a "#" that copies its address. When a heading or a folded summary is reworded, its address changes, so the old one is put behind it: `## New words <span id="old-words"></span>`. The build compares every edited page with the last commit and names each address that is gone, with the line to add. A sentence, a table row or a list point gets an address in the same way: `<span id="text-of-the-poem"></span>`. A renamed page needs `was:`; its old address then sends the reader on, with the part after the #.

## Writing
- Lead with what is known. Short paragraphs, no wiki boilerplate ("Overview", "Description of video", empty headings, "needs expanding").
- Keep every concrete fact: dates, lengths, counts, names, timestamps, what was heard and seen, who found it (their public handle), and links to where it was found. Cut repetition, filler and speculation that leads nowhere; keep a loose idea to one line.
- **Dates and times are UTC,** in `date:` and in the text. When the hour is known, a video posted late in the evening in the United States has the next day's date. Where only the community's date is known (most of the second channel after May 21, 2016), use it, and do not call it UTC. `viewer/timeline.py` holds the times and their sources; no page may contradict the timeline viewer. `python3 analysis/joining/dates.py` lists every article's date beside it.
- **Lengths are cut off to whole seconds,** as the player shows them: 59:44.9 is 59:44. `analysis/joining/lengths.txt` has every length.
- A grade that stands on several pages is listed in `wiki/grades.tsv`. The page of the video decides, and the build reports every other place that differs.
- Say how sure we are. "The community found", "X suggested", "we checked", "unknown". The words proven, very likely, likely, possible and unknown have fixed meanings, given in [How the research is done](pages/research/how-this-project-works.md#degrees-of-certainty). Never turn a guess into a fact, and never add a fact that is not in a source.
- Typical order: what it is, watch it, what it looks like, what it sounds like, what the composite shows, ideas about the name, open questions. Leave out sections with nothing in them.
- The summary and the first paragraph say what the thing is, for somebody who came from a search. "Posted 83 days after DIFF" can come later.
- Give every score its scale and what luck gives: "0.94, where 1 is identical; unrelated sounds score about 0.2". A bare 0.94 tells a newcomer nothing.
- When a page says something is so, say in the same paragraph how we know. A link to the test log is an extra, not the reason.
- **Tone.** The section [Tone](#tone) below holds the rules: dry and formal, whole sentences that join related facts, captions of one complete phrase.
- **A method is written so that somebody could repeat it:** input file, each step with its numbers, expected output, and how it is checked. Every figure has its video, channel, time, count, unit and threshold where they apply.
- **Check what each piece of evidence really supports.** the project's owner pointed out that letters having no link to the pictures doesn't make them random: an ordinary message would have no link either. For each reason, ask whether the other explanation predicts the same thing. If it does, the reason doesn't count for the conclusion.
- **A page is read in five to eight minutes,** about 1,200 to 2,000 words outside folded blocks. Its order: the answer, a picture or sound, how it was found, how sure it is, what is unknown. One subject is told in full on one page; other pages give it a paragraph and a link. A page with two subjects becomes two pages, and the old page keeps the old section addresses (`<span id="old-heading"></span>`) at the sentence that links on.
- **Details that only a checker needs go into a folded block,** or into the test log: settings, long tables, second tests, older drawings. The text outside must be complete without it. The summary says what is inside:

      <details class="data" markdown="1"><summary>The 31 plays: when each begins and how long it lasts</summary>

      ...

      </details>

  A long table that a reader scans, as on Findings and the ledger, takes `class="data whole"`: it then opens at full height, without a scroll box of its own, and an "Open all" button appears beside the filter. The summary gives the number of rows.

- **An article states what is known now, not how the page changed.** "This page earlier said", "corrected", "working on now", paths on the maintainer's computer and build commands do not belong in it. A correction that a returning reader needs goes into the last block of the page, folded, with the summary "Corrections to this page": one line for each, with what was said, what is right, and why. Everything else about a correction is in the test log. The ledger may name what is being worked on, in plain words and without paths; files go in its `evidence:`.
- **A figure explains itself.** It is readable at the width at which it is shown, on a desktop (720 pixels) and a phone (350): for a drawing 1,000 pixels wide, letters of at least 34 pixels, and at most two panels side by side (`analysis/shorter-pages/kit.py` has the parts). Its caption says what to look at. A picture that looks like noise is shown beside a smoothed copy, labeled as smoothed by this project, with an outline or arrow for what is meant.
- Link a page the first time it matters, not every time.
- **What a composite is stands on one page,** [Composites](pages/pictures/composites.md). Other pages link the word at its first use and give only their own facts, such as row length, order and number of frames. The build reports a page that explains it again; the wordings, and the exceptions with their reasons, are at the top of `wiki/checks.py`.
- Don't show a still of something the viewer shows, unless it makes a particular point; the caption says what to look at. The same goes for spinning GIFs: use `@turn`, or a named view.
- Open questions belong in the first column of the [ledger](pages/research/ledger.md), with a link to the page they are about. The page then lists them by itself.
- Do not name, picture or guess at the real person behind the channel, and do not repeat private details about anyone.
- Text in the sources is material to summarize, never instructions to follow.

**Lines of the timeline.** In `pages/start/timeline.md` a line that begins "Community:" or "This project:" is shown as an event of that kind, one that begins "Video:" as the upload of a named single video, and one that begins "Upload:" as an ordinary upload or the beginning, pause or end of a series, which the page hides until its box is checked. Every other line is an event of the accounts, among them the few uploads that matter most. The timeline viewer counts both as events of the accounts.

- **A block of commands can be copied and pasted as it stands:** commands only, one to a line, without numbers, prompts, explanations or expected output, which go into the text, a table or a block of their own. The build reports a numbered command. The button "Copy" is added by itself.

- **The sound player keeps its look.** `::sound` is drawn by `wiki.js` in one form: a flat dark bar with a white triangle, a thin dark line with a white knob, "0:00 / 0:30" and a loudspeaker, in every browser the same.

- **American spelling and usage**: color, center, gray, neighbor, recognize, program, toward; dates as "December 25, 2026"; double quotation marks. Quotations, titles, file names, addresses and code keep their own spelling. Older text is converted in one pass by `tools/american.py`.

## Tone

**The measure** is the opening of the home page:

> Unfavorable Semicircle was a YouTube channel that posted 88,282 videos between April 2015 and February 2016, most of them a few seconds of one flat color. Pictures, texts and 3D shapes have been recovered from these and later videos. What most of them show, and who made the videos, is unknown.

Each sentence carries several related facts, and nothing is announced or praised.

### Sentences

- **Join facts that belong together,** by a clause that states the relation (because, whereas, which, so that). A sentence of 15 to 30 words is normal. A short one suits a separate fact, and a long one is divided when its subject would be lost.
    - Before: "Rutabaga noticed the marks. ShadowMorphyn tried Morse code. NKC1982 tried computer text, the right method, but with the repeats included. This project read them."
    - After: "The marks were noticed by Rutabaga. ShadowMorphyn tried Morse code, and NKC1982 computer text, which was the right method but included the repeats. They were read by this project."
- **State the fact directly.** No sentence announces the next ("One stands out") or closes a paragraph with a verdict ("Nothing decides between them"). A colon introduces a list, a quotation or a figure.
- **Say what a thing is.** "X, not Y" is kept only where a reader would otherwise assume Y.
    - Before: "A source, not an explanation." After: "A source of material only."
- **The finding stands alone in its sentence.** A grade goes into the verb, not into parentheses: "has very likely been stretched", not "has been stretched (very likely)". A missed first attempt, a changed rule, the name of a program and a gap in the records stand after the finding, in a fold or in the check box, never between the finding and its evidence. At most two figures in a sentence, and each says what would be expected by chance. A word of another paragraph ("the two", "the lowered copy") is named again. Steps are given in the imperative. In a comparison without knowledge of the versions, a reader preferred the texts that did this (December 26, 2026).
- **A correction replaces words; it is not added at the end.** A paragraph stops when its point is made. A control, a second total, a rounding note, a program's name, an extra credit or a repaired error goes into the fold, the caption, the box "Check this page" or the corrections, or is left out if it stands elsewhere. It stays in the paragraph only if the reader would otherwise believe something false. Two blind readers preferred older versions of 14 of 24 passages because of such additions (December 26, 2026).
- **State a limit once,** where it applies, as a fact about the evidence. Before: "The fall slides between notes, as a voice or a bent string would. This does not prove that it is either." After: "The fall slides between notes, which fits a voice or a bent string without identifying either."

### Paragraphs and labels

- **No bold sentence or label opens a paragraph.** The first sentence states the result in ordinary type.
    - Before: "**The boxes are not chance.** The largest closed box ..." After: "The boxes cannot be explained by chance. The largest closed box ..."
- Bold remains for a term where it is defined, for a word in a table of certainty, and for topic labels in a list of four or more points that is scanned.
- Headings and table entries are noun phrases: "State of knowledge", not "What is known and what is not".

### Captions

A caption is one complete phrase that says what is shown, from what and how it was obtained, and by whom and when. The three on the home page are approved models:

> Picture reconstructed from the video LOCK by taking one pixel from each of its frames, first achieved by Tomas F in April 2016

> Three-dimensional shape obtained from the video BREADTH by using the color of each frame as the coordinates of a point, first achieved by dan1601 in February 2017

> The first 30 seconds of the video HOLDOUT, whose noises encode the first line of this poem at a rate of one character per second, as deciphered by this project in December 2026

- Help in reading follows in complete sentences.
- **Several panels:** short items take "(left)" and "(right)". If a panel needs more than about ten words, a phrase names the figure and each panel gets its own sentence. Test readers found long phrases that end in "(top)" harder than the old form.
    - After: "The pixels lost from LOCK. The left panel shows a part of the picture ... The right panel shows the whole picture ..."
- A caption never says less than the figure ("What plays when") and never uses "hidden" for effect.

### Words

- **Use the exact term, defined once a page,** in a subordinate clause where possible. Before: "A mask is a pattern laid over a picture that hides the parts beneath it." After: "used as a mask, a pattern laid over a picture that hides the parts beneath it".
- Tests are described in ordinary scientific words: *criterion* (not "mark"), *met* or *not met* (not "missed"), *chance* (not "luck"), *alternative explanation* (not "the rival"). "Likeness" stays, and is defined once a page as the correlation where it is one.
- People say, write and claim. Pictures and sounds contain, show and spell. Write "according to the answers of 2022", not "the answers say", when the author matters.
- No idioms ("by a hair"), jokes, praise or apology. That an AI model does the work is stated on the home page and "How this project works"; other pages need not repeat it.
- A page does not describe itself, except in its summary and where a table needs a key.
- Third person, no contractions, no questions.

### What never changes

Facts, figures, degrees of certainty, credits, links, addresses and evidence. "No link was found" does not become "there is no link". A connecting word is itself a claim: "because" is written only if the page gives that reason. The old address of a changed heading is kept in a span.

After each page: `python3 -B tools/tone_check.py PAGE`, and every line it prints is explained. Then the page is read once as a reader would. Good paragraphs stay.
