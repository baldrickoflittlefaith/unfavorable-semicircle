"""Does every OLD wording in sentences.txt stand exactly once on its page?   python3 -B sentences_check.py"""
import re; t = open("sentences.txt").read()
for page, old in re.findall(r"^=== (\S+\.md)\nOLD: (.*)$", t, re.M): print(page, open("../../wiki/pages/" + page).read().count(old))
