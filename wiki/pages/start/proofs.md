---
title: Proofs of the findings
names: [proof, proofs of findings, from each claim to its proof]
menu: Proofs
also: {findings: }
tags: [method, tables and lists]
order: 2.5
section: research
summary: "For every finding that is proven or very likely: the public files it starts from, the programs that show it in their order, what to look for, and what is not covered. Then how the commands for repeating the work were tested."
filter: Filter the claims
evidence:
  - analysis/readable-checks/claims.tsv | the statements added on December 25, 2026, with the programs of the folder `checks`
  - analysis/repeat-page/v3/claims.tsv | each statement of the page and how it was checked, December 25, 2026
  - analysis/repeat-page/v3/run_list.py | runs a list of commands in one folder without a network
  - analysis/repeat-page/v3/runs | what each command printed when the page was followed literally
  - analysis/repeat-page/v3/runs/times.txt | the time and memory of each
  - analysis/repeat-page/v3/runs-changed | the same after the error messages of the programs were improved
  - analysis/repeat-page/v3/compare.py | compares the outputs printed on the page with those of the runs
  - analysis/repeat-page/v3/compare.txt | its result
  - analysis/repeat-page/v2/runs/times.txt | an earlier run of all commands, on an overloaded computer
  - analysis/repeat-page/v2/run_commands.py | the program for the earlier run
  - analysis/repeat/runs/times.txt | the first run of December 23, 2026, downloads included
---
[[findings|The findings]] about the Unfavorable Semicircle videos can be checked one by one. This page names, for each finding that this project calls proven or very likely, the programs that show it. [[repeat|Repeating the work]] explains how to install what the programs need, and is the place to begin.

## From each claim to its proof <span id="chains"></span>

The tables below hold every result that the [[findings]] grade as proven or very likely, whole or in part, by subject. A chain begins with files that anybody can fetch and ends with the claim. Each step is a program that can be read, with the result to look for and a **control**, which is the same measurement where nothing should be found. Under each claim stands what the chain starts from. If a claim has several programs, they are given in their order, and the output of one is the input of the next where its description says so. A step that serves several claims is described at the first of them, and the others lead there.

In every chain, the values that a program states as given are taken on trust. Where more has to be taken on trust, such as a transcript or a picture that comes with the programs, the row names it.

A program's name leads to the page of its subject, where the box "Check this page" gives the program, the addresses and checksums of the videos, and the full command. Times are from a computer that was busy with other work.

::chains steps

The remaining claims rest on longer research programs, which are published with their results in the [[test-log]]. They cannot be repeated in one step from the public files, and the last column says why.

::chains open

## Tests of the commands <span id="tests-of-the-commands"></span>

On December 25, 2026, the commands of the first table on [[repeat#the-checks|Repeating the work]] were given in a new folder, as printed, without a network and with this project's copies of the public videos. Only `fresh.py` failed, because it looked for its files in the project's own folder. It was corrected, the other programs received clearer error messages, and all but the long run for HARVEST were repeated with the same figures. [The outputs printed on that page](/wiki/file/analysis/repeat-page/v3/compare.txt) are those of these runs. The downloads were not tested in them.

Programs from the folder `checks` were added later on that day. Of their 22 commands, 21 were each given in an empty folder in the same way, and the search for the start of the random numbers in a working folder. All ended without an error. The [results of each command](/wiki/file/analysis/readable-checks/runs.txt) include its time and memory on a computer that was busy with other work; the times in the tables are the shortest measured. `random_letters.py`, `clean_words.py` and `fend_shape.py` (with FEND 1) were also run on a Mac and gave the same figures. A reader without knowledge of the project then explained every program in its own words, and unclear passages were changed.

<details class="data" markdown="1"><summary>Which downloads were tried, and the earlier runs</summary>

The downloads tried on December 23 and 24, 2026, were LOCK (14 seconds with its picture), PORT and BRILL 49999 (26 seconds together), DIFF, ♐917263, the Unreal file, the ten clips with the voice, STEM and season 8. The archive can be much slower.

The downloads not tried were ♐970558, BREADTH 1, CULLET, HOLDOUT, HARVEST, the three videos with the poem, the videos of the programs in the folder `checks`, the program files of other makers, the two pictures from the community's wiki, and the videos of the further results. For the videos, `get_files.py` or the program itself found the checksum of the copy held equal to the public one.

All 37 commands of an earlier version of that page, the 21 further programs included, were [run on December 25, 2026](/wiki/file/analysis/repeat-page/v2/runs/times.txt), with the same figures.

</details>
