"""page_text.py   Writes the whole page of the poem as plain text, page-text.txt, from table.tsv: 513 rows of 236 places.
Run from the project's folder:   python3 -B analysis/poem-scatter/page_text.py

Each character stands at its row and place. The square stands for a sign of two or three bytes, and for a control character that is not a line end.
The line ends of the poem (bytes 13 and 10) are left blank, as are the two doubtful places at the edge of the sound. Blanks at the end of a row are not written."""
ROWS, WIDE, SQUARE = 513, 236, "□"
page = [[" "] * WIDE for _ in range(ROWS)]; path = []; signs = other = 0
for line in open("analysis/poem-scatter/table.tsv", encoding="utf-8").read().splitlines()[1:]:
    _, row, place, reading, _, _, certainty, number = (line.split("\t") + [""] * 8)[:8]
    if certainty == "edge": continue
    if reading in ("<CR>", "<LF>", "<13>", "<10>"): shown = " "
    elif len(reading) == 1: shown = reading; other += 1
    else: shown = SQUARE; signs += 1
    page[int(row) - 1][int(place) - 1] = shown
    if number: path.append((int(number), shown))
with open("analysis/poem-scatter/page-text.txt", "w", encoding="utf-8") as f: f.write("".join("".join(r).rstrip() + "\n" for r in page))
print(f"{ROWS} rows of {WIDE} places: {other} characters and {signs} squares")
print("along the poem's path:", "".join(c for _, c in sorted(path))[:120])
