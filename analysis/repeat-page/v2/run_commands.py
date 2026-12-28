"""Runs the commands of "Repeating the work" in new folders without a network, with the programs as they stand in the
repository, and writes down the time and the largest memory of each, with its output.

    python3 -I analysis/repeat-page/v2/run_commands.py WORKFOLDER MOREVIDEOS [WORD in the command]

MOREVIDEOS is a folder with "BRILL 49999.mp4", taken from the packed file of the archive of 2023, because only YouTube's
WebM of that video lies unpacked in the project.
It is started in the project folder. The programs are taken from the last commit (git show), not from the open files, so
that a program missing from the repository is noticed. The videos are links to the copies held by this project, under the
names that the public archives give them. The network is cut off (unshare -rn), so a missing input stops a program.
get_files.py then only compares size and checksum with the archives' lists. Memory is that of the largest single process."""
import csv
import fnmatch
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

root = Path.cwd()
work = Path(sys.argv[1])
more = Path(sys.argv[2])
word = sys.argv[3] if len(sys.argv) > 3 else ""
results = root / "analysis/repeat-page/v2/runs"
results.mkdir(exist_ok=True)
ARCHIVE = {"2019": root / "archive-org/unfavorablesemicircle_201912",
           "2023": root / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"}
with open(ARCHIVE["2019"] / "ALREADY-IN-PROJECT.tsv", encoding="utf-8") as file:      # path in the archive, path here
    ELSEWHERE = dict(line.rstrip("\n").split("\t")[:2] for line in file if "\t" in line)
# A small process between this one and the command: Linux counts the memory of the process that starts a program as its own
MEASURE = ("import resource,subprocess,sys; c=subprocess.run([\"sh\",\"-c\",sys.argv[1]]).returncode; "
           "print(\"PEAK\",resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss); sys.exit(c)")
R = "analysis/repeat-page/"
# The files that step 4 of the page copies into one folder
MAIN = [R + n for n in "composite.py read_text.py letters.py letters.txt fire.py voice.py lock_icon.py breadth_check.py "
        "breadth_mesh.txt shape.py stem_discs.py get_files.py".split()] + [
        "analysis/repeat/files.tsv", "analysis/repeat/clips.tsv", "analysis/poem-page/read_poem.py",
        "analysis/holdout-page/read_holdout.py", "analysis/season-15-page/jpeg_labels.py"]
GET = [R + "get_files.py", "analysis/repeat/files.tsv"]
# folder: (programs, videos as (title, archive), commands)
SETS = {
    "main": (MAIN, [], [
        "python3 composite.py LOCK", "python3 lock_icon.py", 'python3 composite.py PORT "BRILL 49999"',
        "python3 letters.py", "python3 fire.py", "python3 jpeg_labels.py", "python3 read_text.py DIFF",
        "python3 read_text.py PORT", "python3 voice.py", "python3 voice.py season8", "python3 read_poem.py",
        "python3 read_holdout.py", "python3 breadth_check.py", "python3 shape.py", "python3 stem_discs.py",
        "python3 shape.py CULLET", "python3 get_files.py files.tsv LOCK --list"]),
    "season8": ([R + "get_files.py", "analysis/repeat/clips.tsv"], "season8",
                ["python3 get_files.py clips.tsv original-series --season 8"]),
    "fend": (GET + ["analysis/fend-page/v2/fend_read.py"], [("FEND *", "2019")],
             ['python3 get_files.py files.tsv "FEND *" --archive 2019', "python3 fend_read.py ."]),
    "fond": (GET + ["analysis/fond-page/walk/fond_read.py"], [("FOND *", "2019")],
             ['python3 get_files.py files.tsv "FOND *" --archive 2019', "python3 fond_read.py ."]),
    "breadth": (GET + ["analysis/breadth-page/walk/breadth_shape.py"], [("BREADTH *", "2019")],
                ['python3 get_files.py files.tsv "BREADTH *" --archive 2019',
                 "python3 breadth_shape.py *BREADTH*0*.webm *BREADTH*1-*.webm"]),
    "dual": (GET + ["analysis/dual-page/dual_shape.py"], [("DUAL *", "2019")],
             ['python3 get_files.py files.tsv "DUAL *" --archive 2019', "python3 dual_shape.py *DUAL*.webm"]),
    "cullet": (GET + ["analysis/cullet-page/walk/cullet_shape.py", "analysis/programs-page/walk/cullet_order.py"],
               [("CULLET", "2019")], ["python3 get_files.py files.tsv CULLET", "python3 cullet_shape.py *CULLET.mp4",
                                      "python3 cullet_order.py *CULLET.mp4"]),
    "third": (GET + [R + "read_text.py", "analysis/node-page/walk/node_read.py", "analysis/run-page/walk/run_read.py",
                     "analysis/third-channel-page/walk/dots_short.py"],
              [("NODE", "2023"), ("RUN", "2023"), ("574016", "2023"), ("COEF", "2023"), ("NEO", "2023"), ("AZO 0", "2023")],
              ["python3 get_files.py files.tsv NODE", "python3 node_read.py *NODE.mp4",
               "python3 get_files.py files.tsv RUN", "python3 run_read.py *RUN.mp4",
               "python3 read_text.py marks *RUN.mp4", "python3 read_text.py marks *NODE.mp4",
               "python3 get_files.py files.tsv 574016", "python3 get_files.py files.tsv COEF",
               "python3 dots_short.py *574016.mp4 *COEF.mp4", "python3 get_files.py files.tsv NEO",
               "python3 read_text.py letters *NEO.mp4", 'python3 get_files.py files.tsv "AZO 0"',
               'python3 read_text.py letters *"AZO 0"*.mp4']),
    "newing": (GET + ["analysis/newing-page/bar3.py"], [("RATE", "2019")],
               ["python3 get_files.py files.tsv RATE --archive 2019", "python3 bar3.py 128 1 RATE.webm"]),
    "crimp": (GET + ["analysis/crimp-page/read_crimp.py"], [("CRIMP", "2019")],
              ["python3 get_files.py files.tsv CRIMP --archive 2019", "python3 read_crimp.py *CRIMP*.webm"]),
    "moth": (GET + ["analysis/moth-page/walk/chart.py"], [("MOTH 0", "2019"), ("MOTH 55", "2019")],
             ['python3 get_files.py files.tsv "MOTH 0" --archive 2019', 'python3 get_files.py files.tsv "MOTH 55" --archive 2019',
              'python3 chart.py *"MOTH 0"*.webm *"MOTH 55"*.webm']),
    "locksound": (GET + ["analysis/lock-sound-page/walk/lock_icon_short.py"], [("LOCK", "2023")],
                  ["python3 get_files.py files.tsv LOCK", "python3 lock_icon_short.py *LOCK.mkv"]),
    "harvest": (GET + ["analysis/harvest-sound-page/walk/harvest_slow_short.py", "analysis/harvest-sound-page/harvest_layers.py",
                       "analysis/harvest-shapes/harvest_vox.py"], [("HARVEST", "2019"), ("REDLOC", "2019")],
                ["python3 get_files.py files.tsv HARVEST --archive 2019", "python3 get_files.py files.tsv REDLOC --archive 2019",
                 "python3 harvest_slow_short.py *HARVEST*.webm", "python3 harvest_layers.py *HARVEST*.webm REDLOC*.webm",
                 "python3 harvest_vox.py *HARVEST*.webm"]),
    "twitter": (["analysis/twitter-page/walk/count_tweets.py", "sources/web-finds/twitter-wayback/20160328060001_unfavorablesemi.html",
                 "sources/web-finds/twitter-wayback/20160411083711_unfavorablesemi.html", "transcripts/twitter/mul-values.csv",
                 "transcripts/nil.txt"], [],
                ["python3 count_tweets.py 20160328060001_unfavorablesemi.html 20160411083711_unfavorablesemi.html mul-values.csv nil.txt"]),
}


def rows(table):
    with open(root / "analysis/repeat" / table, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))


def link(folder, row, name=None):
    source = ARCHIVE[row["archive"]] / row["path"]
    if not source.exists() and row["archive"] == "2019" and row["path"] in ELSEWHERE:
        source = root / ELSEWHERE[row["path"]]
    if not source.exists() and row["path"].endswith("\u2650LOCK.mkv"):
        source = next((root / "one-offs/first-channel").glob("\u2650LOCK-*.mkv"))
    if not source.exists() and row.get("series") == "original-series":
        source = root / "archive-org/first-channel-clips/original" / Path(row["path"]).name
    target = folder / (name or Path(row["path"]).name)
    if not source.exists():
        print("not held:", target.name, flush=True)
    elif not target.exists():
        target.symlink_to(source)


for key, (programs, videos, commands) in SETS.items():
    if word and not any(word in c for c in commands):
        continue
    folder = work / key
    if not folder.exists():
        folder.mkdir(parents=True)
        for path in programs:
            data = subprocess.run(["git", "show", "HEAD:" + path], capture_output=True)
            if data.returncode:
                print("NOT IN THE REPOSITORY:", path, flush=True)
            (folder / Path(path).name).write_bytes(data.stdout)
        if key == "main":                    # names as each program saves them; gather.py makes the links
            subprocess.run([sys.executable, "-I", R + "gather.py", work / "videos"], check=True)
            for file in (work / "videos").iterdir():
                (folder / file.name).symlink_to(file)
            for name, title in (("HOLDOUT.webm", "HOLDOUT"),):
                link(folder, next(r for r in rows("files.tsv") if r["title"] == title and r["archive"] == "2019"), name)
            (folder / "BRILL 49999.mp4").symlink_to(more / "BRILL 49999.mp4")
            link(folder, next(r for r in rows("clips.tsv") if "\u2650970558-" in r["path"]), "970558.mp4")
        elif videos == "season8":
            for row in rows("clips.tsv"):
                if row["series"] == "original-series" and row["season"] == "8":
                    link(folder, row)
        else:
            for title, archive in videos:
                for row in rows("files.tsv"):
                    if row["archive"] == archive and fnmatch.fnmatchcase(row["title"], title):
                        link(folder, row)
    for command in commands:
        if word not in command:
            continue
        begin = time.time()
        child = subprocess.Popen(["nice", "unshare", "-rn", "sh", "-c", f"ulimit -v 5000000; {sys.executable} -I -c '{MEASURE}' "
                                  + shlex.quote(command)], cwd=folder,
                                 env={**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"},
                                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        out = child.stdout.read().decode(errors="replace")
        code = child.wait()
        out, peak = out.rsplit("PEAK ", 1)
        line = (f"{time.time() - begin:6.1f} s {int(peak) / 1024:6.0f} MB  code {code}  "
                f"[{key}] {command}")
        print(line, flush=True)
        name = "".join(c if c.isalnum() and c.isascii() else "-" for c in command[8:]).strip("-")[:70]
        (results / f"{key}--{name}.txt").write_text(f"$ {command}\n{out}")
        with open(results / "times.txt", "a") as file:
            file.write(line + "\n")
