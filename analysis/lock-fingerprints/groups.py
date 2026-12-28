"""In which passage of LOCK does each of tukkek's 80 marks lie? Times from the page lock-sound.
  python3 -I -B groups.py LOCK.log > groups.txt"""
import re, sys
L, n = [], ""
for l in open(sys.argv[1]):
    if m := re.match(r"Searching: (\w+)", l): n = m[1]
    if m := re.match(r"\d+/\d+ @ ([\d,]+)", l): L.append((n, int(m[1].replace(",", "")) / 480))
G = [("Doom 3's table of letters, 25:19.9 to 25:48.9", 1519.9, 1548.9), ("Doom 3's colour wheel, 7:28.6 to 8:51.9", 448.6, 531.9), ("Doom 3's colour cube, 6:14.6 to 7:28.6", 374.6, 448.6), ("Doom 3's icon and mouse pointers, 4:30.7 to 4:57, over Hearthstone's icon", 270.7, 297), ("13:02 to 13:07", 782, 787)]
seen = 0
for g, a, b in G:
    q = {}
    for k, t in L:
        if a <= t < b: q[k] = q.get(k, 0) + 1
    seen += sum(q.values()); print(g, q)
print("elsewhere", len(L) - seen, "| all", len(L))
