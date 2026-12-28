"""Held-out rounds of GOLDEN (M3) and the missing letters of HARVEST (M6). python -B analysis/tiny-typeface/gap.py FOLDER_WITH_TTF"""
import sys; sys.path.insert(0, 'analysis/tiny-typeface')
from real import *
g, v, M = halves(); T = targets(M); hi = g.max(2); w = np.where(hi < 16, 0., np.where(g[..., 1] >= 16, 1., np.nan)); _, dy, k0 = place(ringed(CAP, V, 4), T)[2]; x0 = 384
used = v[R0:R1, x0 + P:x0 + 3 * P] == 1; b = w[R0:R1, x0 + P:x0 + 3 * P].copy(); b[used] = np.nan; ok = np.isfinite(b)
def like(t, k):
    o = np.roll(marks(ringed(t, V, 4) > LIMIT)[FOOT - 6 - dy:FOOT + 3 - dy], k, 1); o = np.hstack([o, o]).astype(float); n = np.maximum(ok.sum(1, keepdims=True), 1); c = np.where(ok, o - (o * ok).sum(1, keepdims=True) / n, 0); y = np.where(ok, b, 0); d = np.where(ok, y - y.sum(1, keepdims=True) / n, 0); return float((c * d).sum() / np.sqrt((c * c).sum() * (d * d).sum()))
print('== HELD-OUT ROUNDS 2 AND 3:', int(np.nansum(b)), 'marks; phrase, nothing free: %.3f' % like(CAP, k0))
for h in 'AB': o = [(max(like(t, k) for k in range(P)), t) for q, t in others() if q[0] == h]; print('   %d of %s at their best place: highest %.3f %s' % ((len(o), h) + max(o)))
T0, S = harvest(); L = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2) > 25; B0 = L[284:304, 370:700].astype(float)
CUT = len('Art is a diverse ran'); G4 = 'ge o'
def field(t, p, s, blank=''):
    """Outline marks; the letters named by blank keep their width and are not drawn."""
    gg = np.zeros((28, 520)); u = 40
    for i, c in enumerate(t):
        if c != ' ' and not (blank and CUT <= i < CUT + 4): gg[:, u:u + 30] = np.minimum(255, gg[:, u:u + 30] + letter(c, p, s))
        u += step(c, p, s)
    return outline(np.pad(gg > LIMIT, 1))[1:-1, 1:-1].astype(float)
def part(o, a, b):
    """Best place of the drawing for the picture's columns a to b alone: likeness, rows, columns."""
    tt = unit(L[288:300, a:b].astype(float)); return max((float((unit(o[FOOT - 8 + y:FOOT + 4 + y, 48 + x + a - 378:48 + x + b - 378]) * tt).sum()), y, x) for y in range(-4, 5) for x in range(-8, 9))
print('== HARVEST, THE PARTS BEFORE AND AFTER THE GAP, placed singly (likeness, row, column)')
for n, s in (('Verdana', 5), ('DejaVu Sans', 5), ('Arial', 6)): o = field(S, FACES[n], s); print('  %-12s before (378-425) %s | after (437-699) %s | after, its first 100 columns %s' % (n, *[(round(a, 3), y, x) for a, y, x in (part(o, 378, 426), part(o, 437, 700), part(o, 437, 537))]))
one = {c: step(c, V, 5) for c in G4}; print('widths of the four letters in Verdana, 5 pixels:', one, 'sum', sum(one.values())); q, y, x = part(field(S, V, 5), 378, 700); u = 378 - 48 - x + 40 + 8 + sum(step(c, V, 5) for c in S[:CUT]); print('their own columns in the picture: %d to %d (letter widths without outline)' % (u, u + sum(one.values()) - 1))
full, never = field(S, V, 5), field(S, V, 5, 'x'); show = lambda o: o[FOOT - 8 + y:FOOT + 4 + y, 48 + x:48 + x + 322]; pic = L[288:300, 378:700]
print('== NEVER DRAWN OR PAINTED OVER: whole line %.3f as written; %.3f with four blank places' % ((unit(show(full)) * unit(pic.astype(float))).sum(), (unit(show(never)) * unit(pic.astype(float))).sum()))
a, z = 420 - 378, 442 - 378; box = show(full).copy(); r = []
for c0 in range(420, 432):
    for c1 in range(c0 + 4, 442): bx = show(full).copy(); bx[:, c0 - 378:c1 - 378] = 0; r.append((int((bx[:, a:z] != pic[:, a:z]).sum()), c0, c1 - 1))
print('places that differ in columns 420 to 441: letters never drawn', int((show(never)[:, a:z] != pic[:, a:z]).sum()), '| drawn, then a black box (differences, first, last column), five best:', sorted(r)[:5], '| no gap', int((show(full)[:, a:z] != pic[:, a:z]).sum()))
bx = show(full).copy(); bx[:, 425 - 378:436 - 378] = 0; print('whole line with the black box over columns 425 to 435: %.3f, places that differ %d; four letters never drawn: %d' % ((unit(bx) * unit(pic.astype(float))).sum(), (bx != pic).sum(), (show(never) != pic).sum()))
print('marks above and below the line (rows 2 to 285 and 301 to 321) in columns 425 to 435: %d; mean of all 11-column stretches from 378 on: %.1f' % (L[2:286, 425:436].sum() + L[301:322, 425:436].sum(), np.mean([L[2:286, c:c + 11].sum() + L[301:322, c:c + 11].sum() for c in range(378, 689)])))
for n, o in (('picture', pic), ('drawn, then a black box over columns 425 to 435', bx), ('four letters never drawn', show(never)), ('as written', show(full))): print('  ' + n); [print('    ' + ''.join('#' if k else '.' for k in row[a - 6:z + 6])) for row in o[2:10] > 0]
print('whole line, places that differ from the picture: %d of %d marks' % ((show(never) != pic).sum(), pic.sum()), 'by row', (show(never) != pic).sum(1).tolist())
print('== DOES ANY TYPEFACE, SIZE OR WAY LEAVE A GAP THERE? Marks in the 11 columns that belong to the four letters, fewest first'); R = []
for n, p in FACES.items():
    for s in range(4, 9):
        if wide(S, p, s) > 410: continue
        for way in ('frozen', 'fitted', 'exact widths'):
            at = {'frozen': lambda: sum(step(c, p, s) for c in S[:CUT]), 'fitted': lambda: width(S[:CUT], p, s), 'exact widths': lambda: int(places(S, p, s, False)[CUT])}[way]()
            if way == 'frozen': o = field(S, p, s)[:, 40:]
            elif way == 'fitted': o = outline(np.pad(grey(S, p, s, 0, None, 8, 28) > LIMIT, ((0, 0), (0, 40)))).astype(float)[:, 8:]
            else: gg, _ = draw(S, p, s, 'E2', False, 0, 0, 8); o = outline(gg > LIMIT).astype(float)[:, 8:]
            wd = {'frozen': sum(step(c, p, s) for c in G4), 'fitted': width(G4, p, s), 'exact widths': int(sum(s * adv(p, c, '', False) for c in G4))}[way]; R.append((int(o[:, at + 1:at + wd - 1].sum()), n, s, way))
    letter.cache_clear(); glyph.cache_clear(); big.cache_clear(); small.cache_clear()
R.sort(); print(len(R), 'drawings;', sum(r[0] <= 2 for r in R), 'leave at most 2 marks; fewest:', R[:5])
