"""Runs commands in one folder without a network, one after the other, and writes down time, largest memory and output.

    python3 -I run_list.py FOLDER RUNS COMMANDS.txt      one command a line. RUNS receives one file for each, and times.txt

The commands are given to a shell as printed on the page. Memory is that of the largest single process."""
import os, shlex, subprocess, sys, time
from pathlib import Path

folder, runs = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
MEASURE = ("import resource,subprocess,sys; c=subprocess.run(['sh','-c',sys.argv[1]]).returncode; "
           "print('PEAK',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss); sys.exit(c)")
runs.mkdir(exist_ok=True)
for command in Path(sys.argv[3]).read_text().splitlines():
    if not command.strip():
        continue
    begin = time.time()
    done = subprocess.run(["nice", "unshare", "-rn", "sh", "-c", "ulimit -v 5000000; exec " + shlex.quote(sys.executable) + " -I -c "
                           + shlex.quote(MEASURE) + " " + shlex.quote(command)], cwd=folder, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env={**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"})
    out, peak = done.stdout.decode(errors="replace").rsplit("PEAK ", 1)
    out = out.replace(str(folder), "FOLDER")
    line = f"{time.time() - begin:6.1f} s {int(peak) / 1024:6.0f} MB  code {done.returncode}  {command}"
    print(line, flush=True)
    name = "".join(c if c.isalnum() and c.isascii() else "-" for c in command.replace("python3 ", "")).strip("-")[:80]
    (runs / f"{name}.txt").write_text(f"$ {command}\n{out}")
    with open(runs / "times.txt", "a") as file:
        file.write(line + "\n")
