"""Counts the searches in the table on the page sound-searches, and looks up its figures in the entries of the test logs to which the rows link. Prints every figure that the entry lacks. Run from the project folder: python3 -B analysis/audio-lists/check_log.py"""
import re, sys; sys.path.insert(0, "wiki")
P = "wiki/pages/sound/sound-searches.md"; s = open(P, encoding="utf-8").read(); rows = [l for l in s.split("## The searches")[1].split("\n") if l.startswith("|")][2:]
slug = lambda t: re.sub(r"[^\w\s-]", "", t.lower()).strip().replace(" ", "-")
E = {}
for n in ("files", "sound", "soundtracks"):
    for part in re.split(r"(?m)^### ", open(f"wiki/pages/research/test-log-{n}.md", encoding="utf-8").read())[1:]:
        h, body = part.split("\n", 1); h = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", re.sub(r"<.*?>", "", h)); E[f"test-log-{n}#{re.sub('-+', '-', slug(h))}"] = body
W = {"one": 1, "two": 2, "three": 3, "four": 4, "six": 6, "seven": 7}
print("searches in the table:", len(rows)); miss = 0
for r in rows:
    links = [l for l in re.findall(r"\[\[([^|\]]+)\|", r) if l.startswith("test-log")]; text = " ".join(E.get(l, "") for l in links); gone = [l for l in links if l not in E]
    plain = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", re.sub(r"<.*?>", "", r)); nums = sorted(set(re.findall(r"\d[\d,.]*\d|\d", plain)))
    no = [n for n in nums if not re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", text)] if text else ["no entry"]
    miss += bool(no or gone); print("|", plain.split("|")[1].strip()[:70], "| figures", len(nums), "| not in the entry:", ", ".join(no) or "none", "| no such entry: " + ", ".join(gone) if gone else "")
print("rows with something to check by hand:", miss)
