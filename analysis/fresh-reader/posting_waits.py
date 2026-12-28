"""The waits of the posting script: from the end of one post to the beginning of the next upload, in the saved DEPTH and NIL tweets.
1. Where does the wait change by over 2 seconds, and does a stop stand there?   2. How much time did the turn of a missing number take beyond the waits?
Control for 2: ordinary clips are left out by chance, as many as there are missing ones, and measured in the same way. Not planned: noticed while the page was repeated, 25 December 2026.
Run in the project folder: python -B analysis/fresh-reader/posting_waits.py"""
import json, re
import numpy as np
ms = lambda i: (int(i) >> 22) + 1288834974657
J = json.load(open('analysis/tweets/depth.json')); D = sorted((ms(x['id']), int(re.search(r'(\d+)\s+http', x['text'])[1]), ms(x['extended_entities']['media'][0]['id'])) for x in J)
N = sorted((ms(t), int(n), ms(v)) for v, n, t in re.findall(r"ext_tw_video/(\d+)/[^<]*<div.*?</td><td>(\d+)</td>.*?status/(\d+)'", open('analysis/tweets/nil.html', encoding='utf-8').read()))
mid = np.median; show = lambda v: 'middle %.2f s, half %.2f to %.2f, nine in ten %.2f to %.2f' % (mid(v), *np.percentile(v, [25, 75, 5, 95]))
for name, R in (('DEPTH', D), ('NIL', N)):
    t, n, v = (np.array([r[k] for r in R]) for k in range(3)); k = np.diff(n); wait, up = (v[1:] - t[:-1]) / 1000, (t - v) / 1000; plain = np.flatnonzero((k == 1) & (wait < 250)); w = wait[plain]; cut = [0]
    for i in range(1, len(w) - 5):
        if i - cut[-1] >= 5 and abs(mid(w[i:i + 5]) - mid(w[max(cut[-1], i - 30):i])) > 2 and abs(w[i] - mid(w[i:i + 5])) < 1.5: cut.append(i)
    print('== %s, waits' % name); stops = np.flatnonzero(wait > 250)
    for a, b in zip(cut, cut[1:] + [len(w)]):
        x = plain[a]; before = [j for j in stops if 0 <= n[x] - n[j + 1] <= 3 and j < x]; print('  from %5d on: %.1f s, nine in ten %.1f to %.1f, %d waits' % (n[x] if a else n[0], mid(w[a:b]), *np.percentile(w[a:b], [5, 95]), b - a), '| stop just before:', '%.1f minutes, after %d' % (wait[before[-1]] / 60, n[before[-1]]) if before else 'none')
    print('  stops of over 250 s: %d' % len(stops), [(int(n[j]), round(wait[j] / 60, 1), int(k[j]) - 1) for j in stops], '(after number, minutes, numbers missing)')
    near = lambda j: mid(np.where(k == 1, wait, np.nan)[max(0, j - 10):j + 11][(k == 1)[max(0, j - 10):j + 11]]); one = np.flatnonzero((k == 2) & (wait < 250)); extra = np.array([wait[j] - 2 * near(j) for j in one]); print('== %s, one number missing, %d places. Time beyond two waits:' % (name, len(one)), show(extra), '| shortest %.2f, longest %.2f' % (extra.min(), extra.max()), '| two in a row and more:', [(int(n[j]) + 1, int(k[j]) - 1, round(float((wait[j] - k[j] * near(j)) / (k[j] - 1)), 2)) for j in np.flatnonzero((k > 2) & (wait < 3000))], '(first number, how many, seconds each)')
    ok = np.array([j for j in range(11, len(k) - 12) if k[j] == k[j + 1] == 1 and wait[j] < 120 and wait[j + 1] < 120 and abs(wait[j] - wait[j + 1]) < 2]); alone = np.array([t2 - 2 * near(j) for j, t2 in ((j, (v[j + 2] - t[j]) / 1000) for j in ok)]); g = np.random.default_rng(1); m = [mid(g.choice(alone, len(one), False)) for _ in range(2000)]
    print('  control, a posted clip left out:', show(alone), '| middle of %d taken by chance: %.2f to %.2f in 2,000 draws' % (len(one), min(m), max(m)), '| missing ones under 0.5 s: %d of %d' % ((extra < .5).sum(), len(one)))
