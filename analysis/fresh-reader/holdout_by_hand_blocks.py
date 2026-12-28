"""HOLDOUT read from the first second to the last with only the words of its page: letters, blocks, their order, the copy.
FOLDER holds holdout11025.s16, holdout44100.s16 and reset44100.s16 (ffmpeg -nostdin -i FILE -map 0:a -ar RATE -f s16le); PAGE is holdout.md, read only for the poem and the uncorrected text; POEM is poem.md, which has the commas and full stops that PAGE lacks.
python -B holdout_by_hand_blocks.py FOLDER PAGE POEM"""
import re, resource, sys
import numpy as np
D = sys.argv[1] + '/'; page = open(sys.argv[2], encoding='utf8').read(); R = 11025; P = 44106.129 / 4; M = int(.05 * R), int(.95 * R)
s = np.memmap(D + 'holdout11025.s16', '<i2', 'r')       # stays on disk; 240 pieces (four minutes) are in memory at a time
lo = hi = None
for k in range(0, len(s), 60 * R):
    q = np.flatnonzero(abs(s[k:k + 60 * R].astype(np.int32)) > .2 * 32768)
    if len(q): lo = k + q[0] if lo is None else lo; hi = k + q[-1]
print('sound above 0.2 of full height from %.4f to %.3f s = %.2f pieces' % (lo / R, hi / R, (hi - lo) / P))
N = 5495; print('piece 734 begins at %.1f s' % (733 * P / R))
def unit(x): x = x.astype(np.float32); x -= x.mean(-1, keepdims=True); return x / np.sqrt((x * x).sum(-1, keepdims=True))
def piece(i, k=0): b = int(round(i * P)) + k; g = np.arange(b + M[0], b + M[1]); return s[np.maximum(g, 0)]
first, shifts, L = [], [], np.zeros((N, 60), np.float32)      # a new noise when nothing reaches 0.8
for start in range(0, N, 240):
    n = range(start, min(N, start + 240)); X = unit(np.array([piece(i) for i in n]))
    for j, E in enumerate(shifts): L[n[0]:n[-1] + 1, j] = (X @ E.T).max(1)
    for i in n:
        if not first or L[i, :len(first)].max() < .8:
            E = unit(np.array([piece(i, k) for k in range(-20, 21)])); L[n[0]:n[-1] + 1, len(first)] = (X @ E.T).max(1); first.append(i); shifts.append(E)
# a piece read before a noise was first met has not been compared with it: do so now
for start in range(0, first[-1], 240):
    n = range(start, min(N, start + 240)); X = unit(np.array([piece(i) for i in n]))
    for j, E in enumerate(shifts):
        if first[j] >= n[0]: L[n[0]:n[-1] + 1, j] = (X @ E.T).max(1)
L = L[:, :len(first)]; kind = L.argmax(1); own = np.sort(L, 1); print('noises', len(first), '| lowest likeness to its own %.3f, highest to another %.3f' % (own[:, -1].min(), own[:, -2].max()))
key100 = 'By the swing of the square manthe tide of the seawaterseeps beneath the hidden rockIn the murkiness '; key = {}
print('key of', len(key100), 'characters, contradictions', sum(key.setdefault(kind[i], c) != c for i, c in enumerate(key100)), '| noises named', len(key), '| pieces read', sum(k in key for k in kind))
for p, c in zip((116, 128, 130, 194, 234, 289, 317, 351, 458, 808), 'lvVATzWSHF'): assert kind[p - 1] not in key and first[kind[p - 1]] == p - 1; key[kind[p - 1]] = c
text = ''.join(key[k] for k in kind); block = page.split('```')[1]; shown = re.sub(r'(?m)^\d:\d\d(:\d\d)?  ', '', block.strip('\n')); shown = re.sub(r'\[.\]| >> |\n', '', shown)
rng = np.random.default_rng(1); a, b = np.array(list(text)), np.array(list(shown)); print('characters', len(a), 'on the page', len(b), '| agree', (a == b).sum() if len(a) == len(b) else 'LENGTH DIFFERS', '| page text in 1,000 random orders agrees in at most %.1f%%' % max(100 * (a == rng.permutation(b)).mean() for _ in range(1000)))
table = dict(re.findall(r'(?m)^\| (\S+)(?: \(capital\))? \| (\d+) \|$', page.split('| Character | Times |')[1].split('</details>')[0])); print('counts that differ from the page table:', [c for c, n in table.items() if text.count(c if c != 'space' else ' ') != int(n)])
# blocks: the noises alone give the turn (repeat distance), then every break
eq = [(kind[k:] == kind[:-k]).mean() for k in range(1, 1500)]; print('noises alone: distances with the best agreement', sorted((int(k + 1) for k in np.argsort(eq)[-6:])), '| share at 705 %.2f, at 708 %.2f, middle distance %.2f' % (eq[704], eq[707], np.median(eq)))
poem = [re.sub(r'<br>|\*', '', x[2:]).strip() for x in page.split('</span>\n\n')[1].split('\n\n')[0].split('\n') if x.startswith('> ')]; poem = poem or [re.sub(r'<br>|\*', '', x[2:]).strip() for x in page.split('\n') if x.startswith('> ')][:19]
turn = ''.join(poem[:18]) + ' ' + poem[18]; print('lines', len(poem), '| characters in a turn', len(turn)); T = turn * 3
i, blocks = 0, []                                    # follow the poem as far as it agrees, then look for the place that agrees longest
while i < N:
    run = lambda o: next((k for k in range(N - i) if text[i + k] != turn[(o + k) % 708]), N - i)
    o = max(range(708), key=run); n = run(o); blocks.append([i, o, n]); i += n
print('blocks', len(blocks), 'of', min(b[2] for b in blocks[:-1]), 'to', max(b[2] for b in blocks), 'pieces | last block', blocks[-1])
nxt = {j: [k for k, c in enumerate(blocks) if (blocks[j][1] + blocks[j][2] + 1) % 708 == c[1]] for j in range(len(blocks))}; print('successors that lack exactly one character, for each block:', [len(v) for v in nxt.values()])
j = 0; chain = [0]
while nxt[j] and len(chain) < 30: j = nxt[j][0]; chain.append(j)
number = {b: k for k, b in enumerate(chain)}; played = [number[j] for j in range(len(blocks))] if len(chain) == len(blocks) else None; print('played order', played, '| names 0 to 22 sorted as text', played == sorted(range(23), key=str))
place = np.cumsum([0] + [blocks[b][2] + 1 for b in chain])[:-1]; print('begin of block k less 240 k:', [int(p - 240 * k) for k, p in enumerate(place)])
join = lambda q: sum(nxt[a] == [b] for a, b in zip(q, q[1:])); order = lambda q: join([blocks_by[k] for k in q]); blocks_by = {k: b for b, k in number.items()}
names1 = sorted(range(1, 24), key=str); lay = lambda names: [x for _, x in sorted(zip(names, range(23)))]            # the played blocks put in the order of their supposed numbers
print('joins that fit of 22: numbers from 0 %d | as played %d | numbers from 1 %d | best of 100,000 random orders %d' % (join(lay(sorted(range(23), key=str))), join(list(range(23))), join(lay(names1)), max(join(rng.permutation(23)) for _ in range(100000))))
# example and three whole blocks at 44,100 samples a second
print('three whole blocks:'); q = 0
for j in (0, 11, 14): st, o, n = blocks[j]; print('  block %d, from piece %d (%.0f s), %d pieces, agree with the page %d:\n   %s' % (number[j], st + 1, st * P / R, n, (a[st:st + n] == b[st:st + n]).sum(), text[st:st + n]))
# figures of the page that follow from the reading
print('o of the first orange is number', text.index('orange') + 1, '| spaces side by side', text.count('  '), '| mean length of the groups between spaces %.2f' % np.mean([len(w) for w in text.split(' ') if w]), '| the same with line ends as gaps %.2f' % np.mean([len(w) for l in poem for w in l.split()]))
at = np.concatenate([(np.arange(n) + o) % 708 for _, o, n in blocks]); print('times each of the 708 places is heard: %d to %d' % (np.bincount(at).min(), np.bincount(at).max()), '| places with more than one noise', sum(len(set(kind[at == p])) > 1 for p in range(708)))
new = np.zeros(708, bool)
for w in (' bureaucracy belated', ' at a cost and'): new[turn.index(w):turn.index(w) + len(w)] = True
new[turn.index('penmanship Ink') + 10] = True; k100 = {kind[i] for i in range(100)}; rest = [p for p in range(100, 708) if not new[p]]; n24 = [p for p in rest if kind[np.flatnonzero(at == p)[0]] in k100]
print('places new %d, rest of the known poem %d, of these with one of the 24 noises %d, other %d' % (new.sum(), len(rest), len(n24), len(rest) - len(n24)))
f = lambda i, j: float((unit(np.array([piece(i - 1)])) @ unit(np.array([piece(j - 1, k) for k in range(-20, 21)])).T).max())
print('letter e, pieces 6, 19, 26: %.3f %.3f %.3f' % (f(6, 19), f(6, 26), f(19, 26)), '| piece 6 and the other 27 of the first 30: at most %.3f' % max(f(6, j) for j in range(1, 31) if j not in (6, 19, 26)), '| pieces 734 to 744:', text[733:744], '%.3f to %.3f, next best at most %.3f' % (own[733:744, -1].min(), own[733:744, -1].max(), own[733:744, -2].max()))
# files of 250 stored characters: line ends and the marks of poem.md are stored but not heard, the last of each file is lost
lines = [re.sub(r'<br>|[*]', '', x[2:]).strip() for x in open(sys.argv[3], encoding='utf8').read().split('\n') if x.startswith('> ')][:19]; print('marks in poem.md', sum(x.count(',') + x.count('.') for x in lines))
def heard(lines, size=250):
    full = ''.join(x + '\n' for x in lines); full = (full * 9)[:23 * size]; f = [full[k * size:(k + 1) * size - 1] for k in range(23)]; return ''.join(''.join(c for c in f[k] if c not in '\n,.') for k in sorted(range(23), key=str))
bare = lambda x: re.sub('[,.]', '', x); z = list(lines); z[14] += ' bureaucracy belated'; z[15] = z[15].replace('comes ', 'comes at a cost and '); z[17] += ' '; print('wording equals the page:', [bare(x).strip() for x in z] == poem)
for name, q in (('250 stored, marks counted', z), ('250 stored, marks not counted', [bare(x) for x in z])): h = heard(q); print('  text calculated,', name + ':', len(h), 'characters,', sum(x == y for x, y in zip(h, text)), 'agree with the sound')
# the copy
A, B = (np.memmap(D + f, '<i2', 'r') for f in ('holdout44100.s16', 'reset44100.s16'))
for t in (10, 1000, 2500, 5450):               # 20 seconds at a time
    x = np.asarray(A[t * 44100:(t + 20) * 44100], np.float64); best = max(((lambda y: (float(np.corrcoef(x, y)[0, 1]), k, float((x * y).sum() / (y * y).sum())))(np.asarray(B[t * 44100 + k:(t + 20) * 44100 + k], np.float64)) for k in range(3180, 3225)))
    print('copy at %d s: likeness %.3f, later by %d samples = %.1f ms, factor %.2f, power left over %.3f, height left over %.3f' % (t, best[0], best[1], best[1] / 44.1, best[2], 1 - best[0] ** 2, (1 - best[0] ** 2) ** .5))
print('highest memory in use %.2f GB' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
