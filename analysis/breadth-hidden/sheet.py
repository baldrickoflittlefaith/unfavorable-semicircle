"""W5: numbers of the sheet.   python3 -B analysis/breadth-hidden/sheet.py > analysis/breadth-hidden/sheet.txt"""
last = (102 * 788570 + 414) // 90                       # list entry of a video's last frame; both videos start at entry 4
a = last - 6 + 1; before = 54 - 4                       # corners of BREADTH 0 from ring 0 on; corners of BREADTH 1 before its first whole ring (group 9)
print("BREADTH 0, corners from ring 0 to its last frame:", a, "=", a / 96, "rings"); print("corners of the ring cut by the join: end of BREADTH 0", a % 96, "+ start of BREADTH 1", before, "=", a % 96 + before, "for a ring of 96, so", a % 96 + before - 96, "corners are sent twice")
t = a + (last - 4 + 1) - (a % 96 + before - 96); print("whole list from ring 0 on:", t, "=", t / 96, "rings =", t / 1376, "rows of 1,376"); print("293,088 =", 293088 / 1376, "rows =", 293088 / 96, "rings; a whole number of rings is a whole number of rows once in", 1376 // 32, "times by chance")
