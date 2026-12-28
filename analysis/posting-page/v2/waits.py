"""waits.png: the wait between the end of a post and the next upload, by number of the clip, in DEPTH and NIL; and the time that a missing number took.
python3 -B analysis/posting-page/v2/waits.py     run in the project folder. The figures are in analysis/fresh-reader/posting_waits.txt"""
import json, re, sys; sys.path.insert(0, 'analysis/shorter-pages')
import numpy as np
from kit import *
ms = lambda i: (int(i) >> 22) + 1288834974657; TX = '#c3c2b7'
D = sorted((ms(x['id']), int(re.search(r'(\d+)\s+http', x['text'])[1]), ms(x['extended_entities']['media'][0]['id'])) for x in json.load(open('analysis/tweets/depth.json')))
N = sorted((ms(t), int(n), ms(v)) for v, n, t in re.findall(r"ext_tw_video/(\d+)/[^<]*<div.*?</td><td>(\d+)</td>.*?status/(\d+)'", open('analysis/tweets/nil.html', encoding='utf-8').read()))
im, d = sheet(1010); y0 = 20
for name, R, top, step, labels in (('DEPTH', D, 14000, 4000, [(1190, 108, '108.7'), (5560, 43, '43.7'), (9220, 50, '50.5'), (9800, 110, '108.6'), (10560, 60, '60.6'), (12600, 43, '43.8')]), ('NIL', N, 6500, 2000, [(1270, 37, '37.7'), (2790, 60, '60.7'), (4140, 40, '40.7'), (5900, 37, '37.7')])):
    t, n, v = (np.array([r[k] for r in R]) for k in range(3)); w = (v[1:] - t[:-1]) / 1000; k = (np.diff(n) == 1) & (w < 125); X = lambda q: 90 + q / top * 880; Y = lambda s: y0 + 420 - s * 2.75
    words(d, 20, y0 + 36, name + ': seconds of waiting before each clip', INK, 36)
    for s in (0, 50, 100): d.line([90, Y(s), 970, Y(s)], fill='#3a3a3a', width=2); d.text((78, Y(s)), str(s), font=font(34), fill=TX, anchor='rm')
    for q in range(0, top, step): d.text((X(q), y0 + 450), f'{q:,}', font=font(34), fill=TX, anchor='mm')
    for q, s in zip(n[1:][k], w[k]): d.ellipse([X(q) - 3, Y(s) - 3, X(q) + 3, Y(s) + 3], fill='#3987e5')
    for q, s, c in labels: d.text((X(q), Y(s) - 34), c, font=font(34), fill=INK, anchor='mm')
    y0 += 500
im.save('analysis/posting-page/v2/waits.png', optimize=True)
