"""Compares three texts of the post of 9 June 2022 word by word. From the project folder:
nice python3 -I analysis/answers-page/walk/compare.py > analysis/answers-page/walk/compare.txt
1. text-from-image.txt: read for this page from answers.jpg, enlarged three times, with ♐ for each small picture of the sign.
2. The community's transcription, sources/community-wiki/docs/ANSWERS.md (the parts in <code>).
3. The text on wiki/pages/creator/answers.md, between the words "TEXT BEGINS" and "TEXT ENDS"."""
import re, html, difflib
W = "analysis/answers-page/walk/"
def words(t): return re.findall(r"\S+", re.sub(r"([/&(])\s+(?=\S)", r"\1", t.replace("/ ", "/")))
image = words(open(W + "text-from-image.txt").read())
wiki = words("\n".join(html.unescape(x) for x in re.findall(r"<code>(.*?)</code>", open("sources/community-wiki/docs/ANSWERS.md").read(), re.S)))
def show(name, a, b):
    print(f"== {name}: {len(a)} and {len(b)} words"); n = 0
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if op != "equal": n += 1; print(f"{n:3} after \"{' '.join(a[max(0, i - 4):i])}\": [{' '.join(a[i:j])}] -> [{' '.join(b[k:l])}]")
    print(n, "differences\n")
show("image -> community transcription", image, wiki)
page = open("wiki/pages/creator/answers.md").read()
if "TEXT BEGINS" in page:
    t = page.split("TEXT BEGINS")[1].split("TEXT ENDS")[0]
    t = re.sub(r"<!--|-->", "", t); t = re.sub(r"(?m)^(#+ .*|\|? *(Item|---).*|::.*|</?details.*|\*.*)$", "", t)      # headings, table heads, this project's notes
    t = re.sub(r"\[\[([^]|]*\|)?([^]]*)\]\]", r"\2", t); t = re.sub(r"(?m)^> ?|\\", "", t)
    t = re.sub(r"(?m)^\| *(.*?) *\| *(.*?) *\|$", r"\1 \2", t)
    show("image -> page", image, words(html.unescape(t)))
