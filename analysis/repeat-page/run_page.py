"""Runs every program of the wiki page "Repeating the work" as printed there, and saves what each prints in runs/.

    python3 analysis/repeat-page/run_page.py PAGE_ADDRESS EMPTY_FOLDER [FOLDER_OF_VIDEOS [NAMES]]

The programs are taken from the page's own download links, and the commands from its text, not from this folder. A
new Python environment with numpy is made in EMPTY_FOLDER. Files in FOLDER_OF_VIDEOS are linked in before the run
under the names the programs use; each program checks them against the public checksum. Without it all is downloaded."""
import html
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

page, work = sys.argv[1], Path(sys.argv[2]).resolve()
runs = Path(__file__).resolve().parent / "runs"
runs.mkdir(exist_ok=True)
work.mkdir(parents=True)
text = urllib.request.urlopen(page).read().decode().replace("\ufe0e", "")     # a mark the page adds to the sign \u2650

for link in re.findall(r'href="([^"]+)" download=', text):
    address = urllib.parse.urljoin(page, html.unescape(link))
    urllib.request.urlretrieve(address, work / urllib.parse.unquote(address.split("?")[0].rsplit("/", 1)[1]))
print("from the page:", *sorted(p.name for p in work.iterdir()))
if len(sys.argv) > 3:
    for file in Path(sys.argv[3]).resolve().iterdir():
        (work / file.name).symlink_to(file)
subprocess.run([sys.executable, "-m", "venv", work / "env"], check=True)
subprocess.run([work / "env/bin/python", "-m", "pip", "-q", "install", "numpy"], check=True)

NAMES = {
    "composite.py LOCK": "composite-lock", "read_text.py DIFF": "read-text-diff", "read_text.py PORT": "read-text-port",
    "letters.py": "letters", "fire.py": "fire", "voice.py": "voice", "voice.py season8": "voice-season-8",
    "lock_icon.py": "lock-icon", 'composite.py PORT "BRILL 49999"': "composite-port-brill", "breadth_check.py": "breadth",
    "shape.py": "shape", "stem_discs.py": "stem-discs", "shape.py CULLET": "shape-cullet",
    "read_poem.py": "poem",
}
printed = {html.unescape(c) for c in re.findall(r"python3 ([a-z_]+\.py[^\n<]*)", text)}
times = []
only = sys.argv[4:]                         # names of single runs, if not all are wanted
for command, name in NAMES.items():
    if command not in printed:
        print("NOT ON THE PAGE:", command)
        continue
    if only and name not in only:
        continue
    begin = time.time()
    done = subprocess.run("nice env/bin/python " + command, shell=True, cwd=work, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT)
    times.append(f"{name}: {time.time() - begin:.1f} seconds" + (f", FAILED {done.returncode}" if done.returncode else ""))
    print(times[-1], flush=True)
    (runs / f"{name}.txt").write_text(done.stdout)
    if name == "poem":
        continue                           # its output stands on the poem's own page
    # Every line printed should stand on the page. Of the long text in DIFF the page shows only the start
    lines = [line.strip() for line in done.stdout.splitlines() if not line.startswith("downloading")]
    missing = [line for line in lines[:8 if name == "read-text-diff" else None] if line not in html.unescape(text)]
    print("   as on the page" if not missing else f"   NOT on the page: {missing}", flush=True)
if not only:
    (runs / "times.txt").write_text("\n".join(times) + "\n")
