"""holdout_letters.py: does HOLDOUT have every letter of the poem as corrected?   python3 -B analysis/poem-page/holdout_letters.py > analysis/poem-page/holdout_letters.txt
From the project folder. Takes the poem (analysis/poem/poem.txt), leaves out spaces, line ends, commas and full stops, and adds the two passages that only HOLDOUT has.
For each letter it then counts how often the 21 letters around it (10 on each side) stand in HOLDOUT's text as read, unrepaired (analysis/holdout-page/holdout.txt)."""
import re
poem = re.sub(r"[\[\],.\s]", "", open("analysis/poem/poem.txt", encoding="utf-8").read()); print("letters in the poem of FEND, FOND and MAX TEND:", len(poem))
full = poem.replace("abrasivetheAtime", "abrasivethebureaucracybelatedAtime").replace("agescomeswind", "agescomesatacostandwind"); print("with HOLDOUT's two passages:", len(full))
part = open("analysis/holdout-page/holdout.txt", encoding="utf-8").read().split("THE WHOLE TEXT")[1].split("\n")[1:]
read = ""
for l in part:
    m = re.match(r" *\d+  (.*)$", l)
    if not m: break
    read += m[1]
print("characters read in HOLDOUT:", len(read)); read = read.replace(" ", "")
n = [sum(read.startswith(full[max(0, i - 10):i + 11], j) for j in range(len(read))) for i in range(len(full))]
print("letters whose surroundings stand in HOLDOUT exactly at least once: %d of %d; fewest %d, most %d" % (sum(x > 0 for x in n), len(full), min(n), max(n)))
