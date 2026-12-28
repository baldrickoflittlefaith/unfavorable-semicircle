# Counts the dots of the real videos, both of YouTube's copies: the MP4s of the 2023 archive (unpacked for the count, then deleted) and the WebMs held here.
# Prints only frames, dots a frame, darkness and brightness, no map. Use: python3 -B real.py WORK PART PARTS
import glob, os, subprocess, sys
import numpy as np
from count import count
P = os.path.dirname(os.path.abspath(__file__)) + '/../../'
RAR = P + 'archive-org/unfavorable-semicircle-archive/Unfavorable Semicircle Archive.rar'
SERIES = {'LOCUS': 4, 'MOTH': 0, 'STEM': 0, 'BREADTH': 2, 'BROAD': 10, 'CLEAN': 8, 'DIAGONAL': 0, 'DUAL': 9, 'FEND': 20, 'FOND': 8, 'GOLDEN': 0, 'HARVEST': 0, 'JALVINSACH': 0,
          'RAPID': 0, 'RELOCK': 0, 'SLIM': 4, 'BROTHER': 32, 'BRINE': 16, 'N_ BRILL': 0}
def names():
    a = [('%s %d' % (s, i) if n else s) for s, n in SERIES.items() for i in range(max(1, n))]
    return ['MOTH 0', 'MOTH 30', 'MOTH 33'] + [x for x in a if x != 'MOTH'] + ['DUAL 9'] + '113450 160096 254167 260265 347862 537539 544105 629096 673624 953125'.split()
if __name__ == '__main__':
    S, i, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(S + '/real', exist_ok=True)
    listing = [l[53:].strip() for l in subprocess.run(['7z', 'l', RAR], capture_output=True, text=True).stdout.splitlines() if 'Second YouTube' in l and l.endswith('.mp4')]
    key = lambda f: os.path.basename(f).rsplit('.', 1)[0].replace('♐', '').strip().split('-')[0]
    webm = {}
    for f in glob.glob(P + 'archive-org/*/youtube2/*.webm') + glob.glob(P + 'one-offs/second-channel/*.webm') + glob.glob(P + 'brine/*.webm'): webm.setdefault(key(f), f)
    here = {'DUAL 9': P + 'archive-org/unfavorablesemicircle_201912/youtube2/♐DUAL 9-LRdFLCk-_d0.mp4'}
    for n in names()[i::k]:
        for x in ('mp4', 'webm'):
            o = '%s/real/%s-%s.npz' % (S, n, x)
            if os.path.exists(o): continue
            if x == 'webm': f = webm.get(n)
            elif n in here: f = here[n]
            else:
                g = [l for l in listing if key(l) == n]; f = S + '/mp4/' + os.path.basename(g[0]) if g else None
                if f and not os.path.exists(f): subprocess.run(['nice', '-n', '10', '7z', 'e', '-y', RAR, '-o' + S + '/mp4', g[0]], stdout=subprocess.DEVNULL, check=True)
            if not f: print(n, x, 'NOT HELD', flush=True); continue
            H, c, d, m = count(f, 1100000); np.savez_compressed(o, H=H, n=c.astype(np.uint16), med=m.astype(np.uint8))
            print('%s\t%s\t%d\t%.2f\t%.2f\t%d' % (n, x, len(c), c.mean(), d.sum() / max(1, c.sum()), np.median(m)), flush=True)
            if x == 'mp4' and n not in here and n not in ('LOCUS 0', 'MOTH 0', 'STEM', 'BREADTH 0', 'BROAD 0', 'CLEAN 0', 'DIAGONAL', 'DUAL 0', 'FEND 0', 'FOND 0', 'GOLDEN', 'HARVEST', 'JALVINSACH', 'RAPID', 'RELOCK', 'SLIM 0', 'BROTHER 5'): os.remove(f)
