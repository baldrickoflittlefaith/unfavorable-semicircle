"""Both lines in the real typefaces, in the frozen drawing of golden-line (see CHECKS.txt). python -B analysis/tiny-typeface/real.py FOLDER_WITH_TTF"""
import sys, glob; sys.path.insert(0, 'analysis/golden-line'); DIR = sys.argv[1]
import verdana as old
from ways3 import *
from frozen import halves, targets, NAMES, marks, LIMIT
real = [p for p in sorted(glob.glob(DIR + '/**/*.[tT][tT][fF]', recursive=True)) if 'Italic' not in font(p, 20).getname()[1]]
def name(p): return ' '.join(font(p, 20).getname()).replace(' Regular', '').replace(' Book', '')
FACES = {name(p): p for p in real + [FONTS[0], FONTS[1], FONTS[6], FONTS[7]]}; V = FACES['Verdana']; CAP = "THERE IS ALWAYS MORE"
def wide(t, p, s): return sum(step(c, p, s) for c in t)
def ringed(t, p, s):
    """One round of 51 columns in grey, or None: with or without a space at its end, whichever is nearer to 51 columns (none missing or over: preferred)."""
    t = t.strip(); q = min((t, t + ' '), key=lambda u: abs(wide(u, p, s) - P)); w = wide(q, p, s)
    if abs(w - P) > 2: return None
    g, _ = line(q, p, s); g = np.pad(g, ((0, 0), (0, 8))); r = g[:, 8:8 + w].copy(); r[:, :8] = np.minimum(255, r[:, :8] + g[:, 8 + w:16 + w]); r[:, w - 8:] = np.minimum(255, r[:, w - 8:] + g[:, :8]); return r[:, :P] if w >= P else np.pad(r, ((0, 0), (0, P - w)))
def place(r, T):
    o = marks(r > LIMIT).astype(float); c = unit(np.array([o[FOOT - 6 - y:FOOT + 3 - y] for y in range(-4, 5)])); q = np.fft.fft(c, axis=2); out = []
    for tt in T: z = np.fft.ifft(np.conj(q * tt), axis=2).real.sum(1); i = np.unravel_index(z.argmax(), z.shape); out.append((float(z[i]), int(i[0]) - 4, int(i[1])))
    return out
def others(): return [l.split('\t')[:2] for l in open('analysis/golden-line/scores-verdana.tsv').read().split('\n')[2:] if l]
def harv(t, p, s, T0, limit=LIMIT):
    g, w = line(t, p, s, 40); o = outline(np.pad(g > limit, ((8, 8), (0, 60)))).astype(float); return max((float(unit(o[8 + FOOT - 8 + y:8 + FOOT + 4 + y, 40 + x:362 + x]).ravel() @ T0), y, x) for y in range(-4, 5) for x in range(-6, 7)), w, o
FORMS = lambda S: (('as on the page', S), ('semicolon', S.replace('artworks,', 'artworks;')), ('no comma', S.replace('artworks,', 'artworks')), ('hyphen', S.replace('–', '-')), ('long dash', S.replace('–', '—')), ('question mark for the dash', S.replace('–', '?')), ('brackets', S.replace('– artworks,', '(artworks),')))
if __name__ == '__main__':
    print('== VERDANA\'S WIDTHS, thousandths: from memory / in the file, where they differ'); d = {c: (w, round(1000 * adv(V, c, '', False), 1)) for c, w in old.VW.items()}; print({c: x for c, x in d.items() if abs(x[0] - x[1]) >= 1}, '| differ after rounding at 4 pixels:', [c for c in d if step(c, V, 4) != old.vstep(c, 4)], '| at 5 pixels:', [c for c in d if step(c, V, 5) != old.vstep(c, 5)])
    g, v, M = halves(); T = targets(M); O = others(); T0, S = harvest()
    print('== GOLDEN, 4 PIXELS: the phrase and', len(O), 'others'); f = open('analysis/tiny-typeface/scores-golden.tsv', 'w'); f.write('typeface\tgroup\tphrase\tfirst half\tsecond half\tboth halves\n')
    for n, p in FACES.items():
        r = ringed(CAP, p, 4)
        if r is None: print('%-22s phrase %d columns wide, with a space %d: cannot be laid round 51' % (n, wide(CAP, p, 4), wide(CAP + ' ', p, 4))); continue
        a = place(r, T); f.write('%s\tproposed\t%s\t%s\n' % (n, CAP, '\t'.join('%.4f' % x[0] for x in a))); R = {'A': [], 'B': [], 'C': []}; out = 0
        for k, t in O:
            q = ringed(t, p, 4)
            if q is None: out += 1; continue
            b = place(q, T); R[k[0]].append([x[0] for x in b] + [t]); f.write('%s\t%s\t%s\t%s\n' % (n, k[0], t, '\t'.join('%.4f' % x[0] for x in b)))
        z = [max(R[k], key=lambda x: x[2]) if R[k] else (0, 0, 0, '-') for k in 'ABC']; m = [max(x[j] for k in 'ABC' for x in R[k]) for j in range(3)]
        print('%-22s width %d | phrase %s | best other %s | best of A, B, C, both halves: %s | left out %d' % (n, wide(CAP, p, 4), ' '.join('%.3f' % x[0] for x in a), ' '.join('%.3f' % x for x in m), [(round(x[2], 3), x[3]) for x in z], out), a[2][1:], flush=True)
    print('== GOLDEN, THE PHRASE AT 3 TO 8 PIXELS'); print(sorted([(round(place(ringed(CAP, p, s), T)[2][0], 3), n, s, wide(CAP, p, s)) for n, p in FACES.items() for s in range(3, 9) if ringed(CAP, p, s) is not None], reverse=True))
    print('== HARVEST, 4 TO 8 PIXELS (likeness, typeface, size, width; marks drawn in the gap, columns 426 to 436 counted from 1)'); H = []
    for n, p in FACES.items():
        for s in range(4, 9):
            if 290 <= wide(S, p, s) <= 355: (q, y, x), w, o = harv(S, p, s, T0); H.append((round(q, 3), n, s, w, int(o[8 + FOOT - 8 + y:8 + FOOT + 4 + y, 40 + x + 47:40 + x + 58].sum())))
        letter.cache_clear()
    H.sort(reverse=True); print(*H, sep='\n'); print('widths of the rest at their nearest size:', {n: min(((s, wide(S, p, s)) for s in range(4, 9)), key=lambda z: abs(z[1] - 323)) for n, p in FACES.items() if n not in [h[1] for h in H]})
    print('== FORMS OF HARVEST\'S LINE'); [print(n, s, {k: (round(harv(t, FACES[n], s, T0)[0][0], 3), wide(t, FACES[n], s)) for k, t in FORMS(S)}) for _, n, s, *_ in H[:3]]
