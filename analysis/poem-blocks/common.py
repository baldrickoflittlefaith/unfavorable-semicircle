"""common.py   The poem's string with its blocks, shared by the programs of this folder. Reads poem-scatter/table.tsv and poem-page/characters.tsv only."""
import csv, collections, re, os
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(H)
R = list(csv.DictReader(open(A + "/poem-scatter/table.tsv", encoding="utf-8"), delimiter="\t")); KEY = "number on the poem's path"
P = sorted((r for r in R if r[KEY] != ""), key=lambda r: int(r[KEY])); PL = [int(r["place"]) for r in P]; D = [b - a for a, b in zip(PL, PL[1:])]
RD = [r["reading"].replace("<CR>", "\r").replace("<LF>", "\n") for r in P]; RD = [c if len(c) == 1 else "\ufffd" for c in RD]
REM = [d % 235 for d in D]; BL = [d // 235 for d in D]                       # places moved on in the text, blocks
LINES = """By the swing of the square man|the tide of the seawater|seeps beneath the hidden rock|In the murkiness a generation will soon arrive|Violet orange often|gives rise to the the blue moon of yesteryear|A day in a drop, is an ocean in a monsoon|To generate clouds a storm becomes frightened.|A synchronized system is well distilled.|While, truth is carefully allocated|Such is a message of a simple thing.|A source of lost ancient wishes.|The time of tommorow is the bed of tracks|Hidden best of all is the distortion in flesh|The aggregate is abrasive, the |A time for new ages, comes wind of silence|For the lost past, is a answer to hope|The future has penmanship, |Ink of its work has already been split.""".split("|")
TEXT = "\r\n".join(LINES)                                                     # the text string as adopted, 722 characters
IDX = [0]
for r in REM: IDX.append(IDX[-1] + r)                                         # number of every path mark in the text string
assert IDX[-1] == len(TEXT) - 1
UNITS = [(m.start(), m.end()) for m in re.finditer(r"[^ \r\n]+(?:\r\n| (?:\r\n)?|$)", TEXT)]   # word + its space and/or CR LF
assert UNITS[0][0] == 0 and UNITS[-1][1] == len(TEXT) and all(a[1] == b[0] for a, b in zip(UNITS, UNITS[1:]))
UOF = [u for u, (a, b) in enumerate(UNITS) for _ in range(a, b)]
def word(u): return TEXT[slice(*UNITS[u])]
def vis(s): return s.replace("\r\n", "¶").replace("\r", "␍").replace("\n", "␊").replace(" ", "_")
def slots():
    """blocks per slot; a slot = border between text characters i and i+1. Unsplit steps of two places are returned as (i, total)."""
    s = [None] * (len(TEXT) - 1); two = []
    for k, (r, b) in enumerate(zip(REM, BL)):
        if r == 1: s[IDX[k]] = b
        else: two.append((IDX[k], b))
    return s, two
