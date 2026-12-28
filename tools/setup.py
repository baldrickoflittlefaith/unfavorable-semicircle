#!/usr/bin/env python3
"""Prepares a new copy of the repository for work. ./setup.sh starts it with a suitable Python.

    ./setup.sh                  checks the programs needed and installs the Python packages into .venv
    ./setup.sh --check          then runs six quick check programs and compares them with their stated results
    ./setup.sh --wiki           then builds the wiki and starts it on this computer. Ctrl+C stops it
    ./setup.sh --fonts          then downloads the fonts that a few tests compare with
    ./setup.sh --threads        then downloads the Reddit threads that programs and citations need
    ./setup.sh --videos         then downloads all videos, after showing the size and asking
    ./setup.sh --videos fold    only one series or video, here FOLD
    ./setup.sh --all            all of these

It never uses sudo, installs no system program and changes nothing outside the repository. It can be run again at any time:
what is there already is kept. Without the videos the wiki has its text, tables and saved pictures, but no player, composites
or sounds. After --videos, the command  .venv/bin/python tools/get_videos.py --derive  makes the website with them, or with
the one series that was chosen."""
import argparse
import csv
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV = ROOT / ".venv"
PYTHON = VENV / "bin/python"
PORT = 8793
GO = 1, 24                              # as in viewer/go.mod
PACKAGES_GB, VIDEOS_GB = 2, 26          # disk space: packages and the wiki; all videos and the data made from them
MANAGERS = ("apt", "sudo apt install"), ("dnf", "sudo dnf install"), ("pacman", "sudo pacman -S"), ("brew", "brew install")
PROGRAMS = [                            # names, what it is needed for, the package for apt, dnf, pacman and brew
    (("git",), "the wiki, and changes to the repository", "git", "git", "git", "git"),
    (("ffmpeg", "ffprobe"), "every program that reads a video", "ffmpeg", "ffmpeg-free", "ffmpeg", "ffmpeg"),
    (("go",), "the web server of the wiki", "golang-go", "golang", "go", "go"),
    (("7z", "7zz", "7za", "bsdtar"), "unpacking the videos", "libarchive-tools", "bsdtar", "7zip", "sevenzip"),
    (("gcc", "cc"), "a few fast searches in analysis/", "gcc", "gcc", "gcc", "gcc"),
]
CHECKS = [                              # page, program, a word of its command, and what its output must contain
    ("posting-machine", "random_letters.py", "nil.txt", ["28,744 of 28,744", "30,009 of 30,009 agree"]),
    ("april-10", "clock_titles.py", "april-10.csv", ["332 of the 334 titles used to find it", "331 of the 334 others"]),
    ("3d-composites", "box_order.py", "slim_surface.obj", ["+1 +2 +3 100.0%"]),
    ("missing-repeats", "missing_repeats.py", "videos.csv", ["35 pure black videos, 35 different sounds", "1,580,871", "369,198"]),
    ("letters", "letters_as_random.py", "nil.txt", ["1,342", "1,258", "or 2.7%"]),
    ("per", "per_squares.py", "per_squares.py", ["after 46 frames", "2.94 frames, with a spread of 1.1"]),
]


def say(text=""):
    print(text, flush=True)


def stop(text):
    say("\n" + text)
    sys.exit(1)


def here(names):
    """The first of these programs that is installed. ffmpeg counts only together with ffprobe."""
    if "ffprobe" in names:
        return "ffmpeg" if all(map(shutil.which, names)) else None
    if "bsdtar" in names:                              # not every 7-Zip can unpack the archive, and macOS has bsdtar as "tar"
        from get_videos import unpacking_program
        return (unpacking_program() or [None])[0]
    return next(filter(shutil.which, names), None)


def go(*words, **how):
    """Runs Go, with its own files in .venv/go and not in the home folder."""
    home = str(VENV / "go")
    return subprocess.run(["go", *words], cwd=ROOT / "viewer", **how, env=os.environ | {
        "HOME": home, "XDG_CONFIG_HOME": home, "XDG_CACHE_HOME": home, "GOPATH": home, "GOCACHE": home + "/build",
        "GOMODCACHE": home + "/mod", "GOFLAGS": "-modcacherw", "GOTOOLCHAIN": "local"})


def programs():
    """Prints the table, and returns the names of what is missing."""
    say(f"  {'Python ' + '.'.join(map(str, sys.version_info[:3])):18}{'found':10}everything")
    missing, old_go = [], ""
    for row in PROGRAMS:
        found = here(row[0])
        say(f"  {row[0][0]:18}{'found' if found else 'MISSING':10}{row[1]}")
        if not found:
            missing.append(row)
        elif found == "go" and (said := re.search(r"go(\d+)\.(\d+)", go("version", capture_output=True, text=True).stdout)) \
                and tuple(map(int, said.groups())) < GO:
            old_go = said[0]
    free = shutil.disk_usage(ROOT).free / 1e9
    say(f"  {'disk space':18}{f'{free:.0f} GB':10}{PACKAGES_GB} GB for the packages and the wiki, {VIDEOS_GB} GB more with all videos")
    if missing:
        say("\nThe rest works without the missing programs. The line for this computer's package manager installs them:\n")
        for k, (name, command) in enumerate(MANAGERS):
            say(f"    {command} {' '.join(row[2 + k] for row in missing)}")
    if old_go:
        say(f"\nThe web server needs Go {GO[0]}.{GO[1]} or later, and this is {old_go}. https://go.dev/dl has the present version.")
    if free < PACKAGES_GB:
        stop(f"There is too little free disk space. The packages and the wiki need {PACKAGES_GB} GB.")
    return {row[0][0] for row in missing}


def packages():
    """Makes .venv, if it is not there, and installs requirements.txt into it."""
    new = not (VENV / "pyvenv.cfg").exists()          # the check of Go may have made the folder
    if new:
        say("\nMaking .venv, a folder for the Python packages of this project.")
        try:
            done = subprocess.run([sys.executable, "-m", "venv", str(VENV)], capture_output=True, text=True)
        except KeyboardInterrupt:
            shutil.rmtree(VENV, ignore_errors=True)   # half a folder would stop the next run
            raise
        if done.returncode:
            shutil.rmtree(VENV, ignore_errors=True)
            stop("The folder .venv could not be made. On Debian and Ubuntu this command adds what is missing:\n\n"
                 f"    sudo apt install python3-venv\n\nPython said: {(done.stdout + done.stderr).strip()[-600:]}")
    test = "import sys, pip; sys.exit(sys.version_info < (3, 12))"
    if not PYTHON.exists() or subprocess.run([PYTHON, "-c", test], capture_output=True).returncode:
        stop("The folder .venv is there but does not work, or its Python is older than 3.12.\n"
             "Delete the folder .venv and run ./setup.sh again.")
    say("Installing the packages of requirements.txt (about 100 MB the first time)." if new else "\nChecking the packages in .venv.")
    pip = [PYTHON, "-m", "pip", "--disable-pip-version-check", "install", "--quiet", "--no-cache-dir", "-r", "requirements.txt"]
    if subprocess.run(pip, cwd=ROOT).returncode:
        stop("The packages could not be installed; the reason is shown above. The same command tries again.")
    say("The Python packages are ready.")


def tool(name, *options):
    """Runs a program of tools/, and says so if this copy does not have it."""
    if not (ROOT / "tools" / name).is_file():
        say(f"tools/{name} is not in this copy of the repository. This step is left out.")
        return False
    return subprocess.run([PYTHON, "-B", f"tools/{name}", *options], cwd=ROOT).returncode == 0


def fonts():
    say("\nFonts: 20 files, 20 MB to download.")
    return tool("get_fonts.py")


def threads():
    say("\nReddit threads: a few MB from the Wayback Machine, with a pause after each request. The next lines give the time.")
    return tool("get_threads.py")


def videos(series, yes):
    if series:
        say(f"\nVideos of {series}:")
        return tool("get_videos.py", "--series", series, "--list") and tool("get_videos.py", "--series", series)
    say("\nVideos: all of them are 12.4 GB to download and 21 GB on the disk. This is the present state:\n")
    if not tool("get_videos.py"):
        return False
    if not yes:
        if not sys.stdin.isatty():
            say("\nNothing was downloaded, because nobody can be asked here. --yes downloads without a question.")
            return False
        if input("\nDownload all missing videos now? [y/N] ").strip().lower() not in ("y", "yes"):
            say("Nothing was downloaded.")
            return True
    return tool("get_videos.py", "--all")


def check_row(page, program, word):
    """The line of this program in the page's checks.tsv."""
    with open(ROOT / "checks" / page / "checks.tsv", encoding="utf-8", newline="") as file:
        return next(r for r in csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE)
                    if r["file"] == program and word in r["command"])


def check(missing):
    """Runs the programs of CHECKS as checks/README.md says: each in an empty folder, with the files that it names."""
    say("\nSix check programs, each with the result stated in its checks.tsv:")
    good, ran = True, 0
    for page, program, word, wanted in CHECKS:
        row, folder = check_row(page, program, word), ROOT / "checks" / page
        say(f"\n  {page}/{program}: {row['shows']}")
        if program == "per_squares.py" and "ffmpeg" in missing:
            say("    left out, because ffmpeg is missing")
            continue
        ran += 1
        with tempfile.TemporaryDirectory(dir=VENV, prefix="check-") as work:
            shutil.copy(folder / program, work)
            for name in filter(None, (re.sub(r" \(.*", "", part).strip(" -") for part in row["other_inputs"].split(";"))):
                shutil.copy(ROOT / name[1:] if name.startswith("/") else folder / name, work)
            command = [str(PYTHON) if part == "python3" else part for part in shlex.split(row["command"])]
            done = subprocess.run(command, cwd=work, capture_output=True, text=True)
        said = " ".join((done.stdout + done.stderr).split())
        lacks = [w for w in wanted if w not in said]
        say(f"    stated: {row['expected']}")
        if done.returncode or lacks:
            good = False
            say(f"    DIFFERENT: {'it ended with an error' if done.returncode else 'not in its output: ' + '; '.join(lacks)}. It printed:")
            say("      " + "\n      ".join((done.stdout + done.stderr).strip().splitlines()[-12:]))
        else:
            say(f"    the same here: {'; '.join(wanted)}")
    say(f"\n{ran} of {len(CHECKS)} were run, and all of these agree." if good else "\nNot all of them agree.")
    return good


def free_port(wanted):
    """This port, or the next one that no other program uses."""
    for port in range(wanted, min(wanted + 50, 65536)):
        with socket.socket() as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    stop(f"No free port was found from {wanted} on. --port names another.")


def wiki(missing, wanted):
    """Builds the wiki and the server, and runs the server until Ctrl+C."""
    if lacking := {"git", "go"} & missing:
        say(f"\nThe wiki needs {' and '.join(sorted(lacking))}. The commands above install it.")
        return False
    if subprocess.run(["git", "ls-files", "README.md"], cwd=ROOT, capture_output=True).stdout == b"":
        say("\nThe wiki needs a copy made with git clone. A ZIP file of the repository lacks the list of files that it reads.")
        return False
    listed = ROOT / "viewer/web/manifest.json"
    some = listed.is_file() and '"slug"' in listed.read_text(encoding="utf-8")
    from get_videos import lacking, partial
    full = some and not partial(lacking())
    say("\nBuilding the wiki, which takes a few minutes." + ("" if full else " It shows the videos that have been prepared." if some else " The videos have not been prepared, so it has text, tables and "
        "saved pictures only. The player, the composite maker and the 3D viewer stay empty."))
    site, before = ROOT / "wiki/_site", 0
    if site.is_dir():
        before = site.stat().st_mtime_ns
    code = subprocess.run([PYTHON, "-B", "wiki/build.py" if full else "wiki/text_only.py"], cwd=ROOT).returncode
    if code and not (site.is_dir() and site.stat().st_mtime_ns != before):     # build.py also ends with 1 for a small fault on a page
        say("The wiki could not be built; the reason is shown above.")
        return False
    server = ROOT / "viewer/ufsc-viewer"
    if not server.is_file() or server.stat().st_mtime < (ROOT / "viewer/main.go").stat().st_mtime:
        say("Making the web server.")
        done = go("build", "-trimpath", "-ldflags=-s", "-o", "ufsc-viewer", ".")
        if done.returncode:
            say("The web server could not be made; the reason is shown above. It needs Go 1.24 or later (https://go.dev/dl).")
            return False
    port = free_port(wanted)
    say(f"\nThe wiki is at http://127.0.0.1:{port}/wiki/ until Ctrl+C is pressed. Only this computer can open it.\n")
    try:
        return subprocess.run([server, "-dir", "viewer", "-addr", f"127.0.0.1:{port}"], cwd=ROOT).returncode == 0
    except KeyboardInterrupt:
        say("\nThe wiki has stopped. ./setup.sh --wiki starts it again.")
        return True


def main():
    parser = argparse.ArgumentParser(prog="./setup.sh", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add = parser.add_argument
    add("--check", action="store_true", help="run six quick check programs")
    add("--wiki", action="store_true", help="build the wiki and start it")
    add("--fonts", action="store_true", help="download the fonts, 20 MB")
    add("--threads", action="store_true", help="download the Reddit threads")
    add("--videos", nargs="?", const="", metavar="SERIES", help="download all videos, 12.4 GB, or one series")
    add("--all", action="store_true", help="all of these")
    add("--yes", action="store_true", help="download all videos without a question")
    add("--port", type=int, default=PORT, help=f"where the wiki is served; {PORT} if not given, or the next free one")
    chosen = parser.parse_args()
    if not 1024 <= chosen.port <= 65535:
        parser.error("--port takes a number from 1024 to 65535")
    say("What this computer has, and what needs it:\n")
    missing = programs()
    packages()
    good = True
    if chosen.check or chosen.all:
        good &= check(missing)
    if chosen.fonts or chosen.all:
        good &= fonts()
    if chosen.threads or chosen.all:
        good &= threads()
    if chosen.videos is not None or chosen.all:
        good &= videos(chosen.videos, chosen.yes)
    if chosen.wiki or chosen.all:
        good &= wiki(missing, chosen.port)
    elif len(sys.argv) == 1:
        say("\nNext:\n\n    . .venv/bin/activate      lets python3 use these packages in this terminal\n"
            "    ./setup.sh --check         runs a few check programs\n    ./setup.sh --wiki          opens the wiki on this computer\n"
            "    ./setup.sh --help          shows the other choices, among them the videos")
    if not good:
        say("\nAt least one step was not completed; the lines above say which. The same command can be given again.")
    return 0 if good else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        stop("Stopped. The same command goes on from here.")
