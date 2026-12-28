"""Runs the commands of "Repeating the work" in an empty folder without a network, one after the other, and writes down
the time and the largest memory of each, with its output.

    python3 -I analysis/repeat-page/time_all.py EMPTYFOLDER FOLDER_OF_VIDEOS RESULTFOLDER [WORD in the command]

FOLDER_OF_VIDEOS comes from gather.py. The network is cut off with `unshare -rn`, so a missing input stops the program.
Memory is that of the largest single process (Python or ffmpeg), as the system reports it."""
import os
import subprocess
import sys
import time
from pathlib import Path

here = Path(__file__).resolve().parent
work, videos, results = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
results.mkdir(parents=True, exist_ok=True)
if not work.exists():
    work.mkdir(parents=True)
    for name in ("composite.py read_text.py letters.py letters.txt fire.py voice.py lock_icon.py breadth_check.py "
                 "breadth_mesh.txt shape.py stem_discs.py get_files.py").split():
        (work / name).write_bytes((here / name).read_bytes())
    (work / "read_poem.py").write_bytes((here.parent / "poem-page/read_poem.py").read_bytes())
    for name in ("files.tsv", "clips.tsv"):
        (work / name).write_bytes((here.parent / "repeat" / name).read_bytes())
    for file in videos.iterdir():
        (work / file.name).symlink_to(file)
COMMANDS = [
    "python3 composite.py LOCK", "python3 read_text.py DIFF", "python3 read_text.py PORT", "python3 letters.py",
    "python3 fire.py", "python3 voice.py", "python3 voice.py season8", "python3 lock_icon.py",
    'python3 composite.py PORT "BRILL 49999"', "python3 read_poem.py", "python3 breadth_check.py",
    "python3 shape.py", "python3 stem_discs.py", "python3 shape.py CULLET",
    "python3 get_files.py files.tsv LOCK --list", 'python3 get_files.py files.tsv "FEND 12" --archive 2019 --list',
    "python3 get_files.py clips.tsv original-series --season 25 --list", "python3 get_files.py clips.tsv lee --list",
]
for command in COMMANDS:
    if len(sys.argv) > 4 and sys.argv[4] not in command:
        continue
    begin = time.time()
    child = subprocess.Popen(["nice", "unshare", "-rn", "sh", "-c", "ulimit -v 6000000; exec " + command], cwd=work, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = child.stdout.read()
    _, status, used = os.wait4(child.pid, 0)
    line = f"{time.time() - begin:6.1f} s {used.ru_maxrss / 1024:6.0f} MB  code {os.waitstatus_to_exitcode(status)}  {command}"
    print(line, flush=True)
    name = "".join(c if c.isalnum() else "-" for c in command[8:]).strip("-")
    (results / f"{name}.txt").write_text(f"$ {command}\n{out}")
    with open(results / "times.txt", "a") as file:
        file.write(line + "\n")
