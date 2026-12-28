"""Do the characters printed for season 8 by the first version of analysis/repeat-page/voice.py agree with this project's transcript, and with the community's of 2016?   python3 -I analysis/repeat/compare_season8.py > analysis/repeat/compare_season8.txt"""
import csv
rows = [r for r in csv.DictReader(open("analysis/repeat/clips.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["season"] == "8"]
known = {r["youtube_id"]: r for r in csv.DictReader(open("transcripts/retranscribed.csv", encoding="utf-8"))}
text = open("analysis/repeat/runs/voice-season-8.txt").read().split("file names: ")[1].split("\n")[0]
rows = [known[n[:n.rindex(".")][-11:]] for n in sorted(r["path"].split("/")[-1] for r in rows)]; assert len(rows) == len(text)
for key in ("transcript", "old_transcript"):
    v = [(a, "*" if len(r[key]) > 30 else r[key]) for a, r in zip(text, rows)]
    print(key, "| clips", len(v), "| with a label", sum(b != "" for _, b in v), "| the same", sum(a == b for a, b in v), "| whole readings", sum(a == "*" for a, _ in v))
