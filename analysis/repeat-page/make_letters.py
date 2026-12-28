"""Makes letters.txt, the list that letters.py reads: one line for each of the ten seasons of the original
series that use every character, in the order of posting. Run from the project folder:
    python3 analysis/repeat-page/make_letters.py"""
import csv
from pathlib import Path

seasons = {name: "" for name in "2 3 4 5 7 8 11 13 14 16".split()}
with open("analysis/videos.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if row["series"] == "unnamed" and row["season"] in seasons:
            c = row["char"]
            whole_reading = "*" if c.startswith("ABC") else "."
            seasons[row["season"]] += c if len(c) == 1 and c.isalnum() else whole_reading
seasons["7"] = seasons["7"][270:]       # the first 270 say only 0 and 1
(Path(__file__).parent / "letters.txt").write_text(
    "".join(f"{'7b' if name == '7' else name}\t{text}\n" for name, text in seasons.items()))
print({name: (len(text), text.count(".")) for name, text in seasons.items()})
