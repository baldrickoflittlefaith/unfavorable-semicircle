# Makes the videos of a plan, one after another. Each line of the plan: name, real video, first frame, frames, drawing or none, share, seed.
# Use: python3 -B run.py WORK PLAN PART PARTS   (makes every PARTS-th line from PART on; lines already made are passed over)
import os, sys
from make import make
from strength import files
S, plan, i, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
crf = {l.split('\t')[0]: l.split('\t')[1] for l in open('strength.txt')}
for l in [x.rstrip('\n').split('\t') for x in open(plan) if x.strip()][i::k]:
    n, v, a, N, d, q, s = l
    if os.path.exists('%s/%s-webm.npz' % (S, n)): continue
    T, r = make(S, files(S, v)[0], int(a), int(N), d, float(q), int(s), crf[v], '14k', n)
    print('%s\tmade from %s\t%d frames\t%s\t%s\tMP4 %.0f bytes %.2f dots\tWebM %.0f bytes %.2f dots' % (n, v, T, d, q, r[0], r[1], r[3], r[4]), flush=True)
