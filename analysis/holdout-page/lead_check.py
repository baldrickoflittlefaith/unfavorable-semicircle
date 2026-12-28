"""Lead's check of "HOLDOUT is 23 files of 240 seconds joined in the order of their names as text". Reads only the break list in analysis/holdout-file/text.txt (made before the claim) and the text of 708 characters.
Prediction, fixed before running: in the playing order str-sorted 0..22 = 0, 1, 10 ... 19, 2, 20, 21, 22, 3 ... 9, block k begins at character 240 k of the endlessly repeated text, within 3. These places are 12 apart or more in the 708 characters, so a wrong number is seen.
PASS: all 23 blocks within 3 and no other of 100,000 random orders with more than 8. Rival orders printed: as played, numbered from 1."""
import re, random
t = open("analysis/holdout-file/text.txt").read(); br = [(int(a), 1) for a in re.findall(r"(\d+) \d+:\d+ '.' in", t)]; cut = re.findall(r"cut at piece (\d+) .*?after '(.*?)' to '(.*?)'\n", t); print(len(br), "single characters missing,", len(cut), "jumps")
import sys; T = "".join(re.sub(r" +", " ", re.sub(r"[^A-Za-z ]", "", l)).strip() for l in open("analysis/poem/poem.txt").read().split("\n")); T = T.replace("abrasive theA time for new ages comes wind", "abrasive the bureaucracy belatedA time for new ages comes at a cost and wind").replace("penmanshipInk", "penmanship Ink"); assert len(T) == 708, len(T)
D = T + T; jump = {int(p): D.index(b) % 708 for p, a, b in cut}; start = {0: 0}; pos, last = 0, 0
for p in sorted([p for p, _ in br] + list(jump)):
    pos = jump[p] if p in jump else (pos + p - last + 1) % 708; start[p] = pos; last = p
S = [start[p] for p in sorted(start)]; print(len(S), "blocks begin at character", S)
def near(order): return sum(min((s - 240 * k) % 708, (240 * k - s) % 708) <= 3 for s, k in zip(S, order))
n = len(S); name = sorted(range(n), key=str); print("order of names", name, "fits", near(name)); print("as played", near(range(n)), "| numbered from 1:", near([k - 1 for k in sorted(range(1, n + 1), key=str)])); random.seed(1); print("best of 100,000 random orders", max(near(random.sample(range(n), n)) for _ in range(100000)))
