"""Description only, made after direct.txt was seen (no mark): where the drawing in DejaVu Sans, 5 pixels, agrees with the line.
python -B analysis/art-versions/direct_look.py HARVEST.npy"""
import sys
sys.argv = [sys.argv[0], sys.argv[1]]
import numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): 
    sys.path.insert(0, 'analysis/art-versions'); import direct as D
m, lit = D.m, D.lit; path = m.FONTS['DejaVuSans']
def pic(t, thr=60): o, top = D.draw(t, path, 5, False, thr); return o[top - 3:top + 9, 20:342]
r = lambda a, b: float((D.norm(a[None]) @ D.norm(b[None]).T)[0, 0])
f = D.ImageFont.truetype(path, 5, layout_engine=D.ImageFont.Layout.BASIC); T = m.FORMS['page']; e = lambda n: 379 + f.getlength(T[:n])
print('columns 379 on, by 40:', [round(r(pic(T)[:, j:j + 40], lit[:, j:j + 40]), 2) for j in range(0, 320, 40)])
print('letters starting at columns 424 to 437:', [(T[n], int(e(n))) for n in range(60) if 424 <= e(n) <= 437], '| last letter inside the line:', repr(T[:max(n for n in range(200 if len(T) > 200 else len(T)) if e(n + 1) <= 701) + 1][-20:]))
keep = np.r_[0:46, 58:322]; print('without columns 425 to 436:', {k: round(r(pic(m.FORMS[k])[:, keep], lit[:, keep]), 3) for k in ('page', 'semicolon', 'question mark', 'wrong encoding, a only', 'emdash, no comma', 'paren', 'emdash', 'hyphen')})
print('other thresholds, page:', {t: round(r(pic(T, t), lit), 3) for t in (20, 30, 40, 50, 60, 70, 80, 90)})
print('first 150 columns, other wordings:', sorted(((round(r(pic(t)[:, :150], lit[:, :150]), 3), k) for k, t in m.GAP.items()), reverse=True)[:5])
print('widths of – ? â — (:', [f.getlength(c) for c in '–?â—('])
a, b = 228, 262; print('columns 607 to 640: video | page | paren')
for x, y, z in zip(lit[1:10, a:b], pic(T)[1:10, a:b], pic(m.FORMS['paren'])[1:10, a:b]): print('  '.join(''.join('#' if q else '.' for q in v) for v in (x, y, z)))
