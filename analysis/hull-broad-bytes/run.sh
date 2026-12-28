# run.sh PYTHON WORK GENUINE_LIST WORDS HELD_LIST : the steps in order. WORK: empty folder (about 0.5 GB). GENUINE_LIST: a text file with the paths of genuine Unreal packages (12 were used: those listed for season 15, among them MyCharacter, HMDWarpChanger, BrickGameMode, VRPlayerController, OceanSimulator and Blueprint_Effect_Fire).
# WORDS: a list of English words. HELD_LIST: paths of public programs. WORK/api.txt: names of Windows functions, one a line, found in four or more of those programs. About 50 minutes with a graphics card. Written afterwards; not run from start to finish.
set -e; cd "$(dirname "$0")"; P="nice $1 -B"; W="$2"; G="$3"
$P look.py > look.txt; $P phase.py $W > phase.txt; $P fit.py $W > fit.txt; $P hullrate.py $W > hullrate.txt; $P hullrate2.py $W > hullrate2.txt
$P head.py $W > head.txt; $P read.py $W > read.txt; $P words.py $W > words.txt; $P average.py $W "$G" "$4" > average.txt; $P record.py $W "$G" > record.txt
$P pulse.py $W > pulse.txt; $P gain.py $W > gain.txt; $P loud.py $W "$G" > loud.txt; $P help.py $W "$G" > help.txt; $P sure.py $W "$G" > sure.txt
$P broad_words.py $W "$G" hull > words_hull.txt; $P broad_words.py $W "$G" > words_broad.txt; $P manifest.py $W > manifest.txt; $P tail.py $W > tail.txt; $P imports.py $W $W/api.txt > imports.txt
$P flat.py $W > flat.txt; $P held.py $W "$5" > held.txt; $P rows.py $W 1355 1468 > rows.txt; $P gain_broad.py $W > gain_broad.txt; $P lastcut.py $W > lastcut.txt
$P signatures.py $W > signatures_broad.txt   # signatures_hull.txt came from an earlier, larger form of the program
$P follow.py $W > follow.txt; $P png.py $W > png.txt; $P figure.py $W hull-broad-files.png
# near.py WORK FILE follows one held file through BROAD
