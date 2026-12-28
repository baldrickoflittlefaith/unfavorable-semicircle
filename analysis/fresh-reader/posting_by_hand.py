"""How the machine posted, with only the words of its page: the times in the tweet numbers, the pauses, the generator, the starting numbers, DEPTH's short clips.
Run in the project folder: python -B posting_by_hand.py          (reads analysis/tweets/depth.json and nil.html, transcripts/nil.txt, point.txt and twitter/*.csv; the page did not name them)"""
import collections, csv, json, re, time
import numpy as np
ms = lambda i: int(i) // 4194304 + 1288834974657
day = lambda t: time.strftime('%d %b %H:%M:%S', time.gmtime(t // 1000)) + '.%03d' % (t % 1000)
J = json.load(open('analysis/tweets/depth.json')); D = sorted((ms(x['id']), int(re.search(r'(\d+)\s+http', x['text'])[1]), ms(x['extended_entities']['media'][0]['id']), x['extended_entities']['media'][0]['video_info']['duration_millis']) for x in J); H = open('analysis/tweets/nil.html', encoding='utf-8').read()
N = sorted((ms(t), int(n), ms(v), 0) for v, n, t in re.findall(r"ext_tw_video/(\d+)/[^<]*<div.*?</td><td>(\d+)</td>.*?status/(\d+)'", H))
print('== TIMES'); [print('  NIL', n, 'upload', day(v), 'posted', day(t)) for t, n, v, _ in N if 215 <= n <= 221]
for name, R in (('DEPTH', D), ('NIL', N)):
    t, n, v = (np.array([r[k] for r in R]) for k in range(3)); gap, skip, idle = np.diff(t) / 1000, np.diff(n) - 1, (v[1:] - t[:-1]) / 1000; near = np.array([np.median(gap[max(0, i - 15):i + 16]) for i in range(len(gap))]); q = gap / near
    print('== %s: %d tweets, %s to %s, numbers %d to %d, missing %d, in falling order %d' % (name, len(R), day(t[0]), day(t[-1]), n[0], n[-1], n[-1] - n[0] + 1 - len(R), (np.diff(n) < 1).sum()), '| uploads before the last post', int((idle < 0).sum()), '| hours with posts', len(set(t // 3600000 % 24)))
    c = collections.Counter(np.round(idle[(skip == 0) & (idle < 120)]).astype(int).tolist()); print('  seconds from a post to the next upload, and how often:', c.most_common(12)); o = idle[(skip == 0) & (idle < 300)]; print('  whole numbers of numbers missing in one place:', dict(collections.Counter(skip[skip > 0].tolist())))
    print('  pause over the middle of the 31 around it: one missing: 1.7 to 2.3 times %d, longer %d, shorter %d | none missing, 1.7 to 2.3 times: %d' % (((skip == 1) & (q > 1.7) & (q < 2.3)).sum(), ((skip == 1) & (q >= 2.3)).sum(), ((skip == 1) & (q <= 1.7)).sum(), ((skip == 0) & (q > 1.7) & (q < 2.3)).sum())); print('  one missing, longer:', [(int(n[i]) + 1, round(q[i], 2)) for i in np.flatnonzero((skip == 1) & (q >= 2.3))], '| several missing:', [(int(n[i]) + 1, int(skip[i]), round(q[i], 2)) for i in np.flatnonzero(skip > 1)]); print('  pauses over 5 minutes', int((gap > 300).sum()), 'longest %.1f days' % (gap.max() / 86400), '| of them with no number missing', int(((gap > 300) & (skip == 0)).sum()))
print('== GENERATOR'); M = 2 ** 31 - 1
def row(seed, count):
    "the 55 numbers are not worked out on the page; this is Knuth's method as Microsoft published it for Random"
    a = [0] * 56; j = (161803398 - seed) % M; a[55] = j; k = 1
    for i in range(1, 55): a[21 * i % 55] = k; k, j = (j - k) % M, k
    for _ in range(4):
        for i in range(1, 56): a[i] = (a[i] - a[1 + (i + 30) % 55]) % M
    y = a[1:]
    while len(y) < 55 + count: y.append((y[-55] - y[-34]) % M)
    return np.array(y[55:], dtype=np.int64)
def row32(seed, count):
    "the same with whole numbers of 32 bits that run over, as in .NET; added after LEE had agreed at only 897 of 7,653 clips with row()"
    w = lambda x: (x + 2 ** 31) % 2 ** 32 - 2 ** 31; fix = lambda x: w(x + M) if x < 0 else x; a = [0] * 56; j = w(161803398 - seed); a[55] = j; k = 1
    for i in range(1, 55): a[21 * i % 55] = k; k, j = fix(w(j - k)), k
    for _ in range(4):
        for i in range(1, 56): a[i] = fix(w(a[i] - a[1 + (i + 30) % 55]))
    y = a[1:]
    while len(y) < 55 + count: r = w(y[-55] - y[-34]); y.append(fix(M - 1 if r == M else r))
    return np.array(y[55:], dtype=np.int64)
print('  the published first three numbers of Random(1) 534011718 237820880 1002897798:', row(1, 3).tolist()); A = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'; B = A[:26] + '?' + A[26:]; T = {'NIL': open('transcripts/nil.txt').read().strip(), 'POINT': open('transcripts/point.txt').read().strip()}; K = {k: {i: c for i, c in enumerate(s) if c in A} for k, s in T.items()}
for k in ('lee', 'el', 'ria'): K[k.upper()] = {int(r['number']): r['transcript'] for r in csv.DictReader(open('transcripts/twitter/%s.csv' % k)) if len(r['transcript']) == 1}
nil = K['NIL']; f = {i: A.index(c) for i, c in nil.items()}; three = [i for i in f if i >= 55 and i - 55 in f and i - 34 in f]; print('  NIL: places where all three are known %d, rule holds at %d; by a random order of the characters' % (len(three), sum((f[i - 55] - f[i - 34] - f[i]) % 36 in (0, 1) for i in three)), end=' ')
g = dict(zip(f, np.random.default_rng(1).permutation(list(f.values())).tolist())); print('%.1f%%' % (100 * np.mean([(g[i - 55] - g[i - 34] - g[i]) % 36 in (0, 1) for i in three])))
def search(known, files):
    "every starting number: each number of the row moves by a fixed step, modulo M, when the starting number grows by one"
    p = sorted(known)[1:15] if files == 37 else sorted(known)[:14]; r0, r1 = row(0, p[-1] + 1), row(1, p[-1] + 1); step = (r1 - r0) % M; out = []
    for a in range(0, 2 ** 31, 2 ** 24):
        s = np.arange(a, min(a + 2 ** 24, M), dtype=np.int64)
        for i in p: s = s[((r0[i] + (s % 65536) * step[i] % M + (s >> 16) * (step[i] * 65536 % M)) % M * files // M) == known[i]]
        out += s.tolist()
    return out
start = {}
for k, files in (('NIL', 36), ('POINT', 36), ('LEE', 36), ('EL', 37), ('RIA', 37)):
    al = A if files == 36 else B; known = {i: al.index(c) for i, c in K[k].items()}; b = search(known, files); s = b[0]; start[k] = s; plain = row(s, max(known) + 2) * files // M; r = row32(s, max(known) + 2) * files // M
    print('  %s: starting numbers that give 14 known characters: %s | agree %d of %d (without running over %d), one place off %d | hours %.1f | whole step of 15.625 ms %s | not:' % (k, b, sum(r[i] == c for i, c in known.items()), len(known), sum(plain[i] == c for i, c in known.items()), sum(r[i + 1] == c for i, c in known.items()), s / 3.6e6, int(np.ceil(s / 15.625) * 15.625) == s), [(i, al[c], al[r[i]]) for i, c in known.items() if r[i] != c], '| extra file', '%d times' % (r[:max(known) + 1] == 26).sum() if files == 37 else '-', flush=True)
for k, s in (('cab', 223081250), ('mul', 306479546)):
    R = {int(x['number']): x['sound'] for x in csv.DictReader(open('transcripts/twitter/%s-values.csv' % k)) if x['sound']}; r = row32(s, max(R) + 2) * 19 // M
    for off in (0, 1): c = collections.defaultdict(collections.Counter); [c[int(r[i + off])].update([x]) for i, x in R.items()]; print('  %s, starting number of the page, moved by %d: clips whose file number goes with one sound %d of %d' % (k.upper(), off, sum(q.most_common(1)[0][1] for q in c.values()), len(R)))
print('== DEPTH, LENGTHS'); r = row32(27353390, 14000) * 101 // M; L = {n: d for _, n, _, d in D}; print('  lengths', dict(collections.Counter(L.values())))
for name, lo, hi in (('up to 6709', 0, 6709), ('after 6709', 6710, 13975)): k = [n for n in L if lo <= n <= hi]; a, b = {n for n in k if L[n] == 2000}, {n for n in k if r[n] == 11}; print('  %s: clips %d, short %d, file 11 %d, both %d' % (name, len(k), len(a), len(b), len(a & b)))
print('  share of whole numbers that are steps of 15.625 ms %.1f%%' % (100 * np.mean([int(np.ceil(s / 15.625) * 15.625) == s for s in range(1000)])), '| CAB to MUL %.1f hours' % ((306479546 - 223081250) / 3.6e6), '| count zero at 18:28 on 8 April, NIL count reached %s' % time.strftime('%d %b %H:%M', time.gmtime(1460140080 + start['NIL'] / 1000)))
