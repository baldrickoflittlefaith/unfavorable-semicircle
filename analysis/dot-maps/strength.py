# Sets how hard the made H.264 copies are pressed: for each series the lowest crf from 26 to 40 at which the made copy shows at most 1.1 times
# as many dots a frame as YouTube's own MP4 in the same 3,000 frames. Bytes and dots of both formats are printed. Use: python3 -B strength.py WORK SERIES,...
import glob, os, subprocess, sys
import numpy as np
from count import count
from make import make
P = os.path.dirname(os.path.abspath(__file__)) + '/../../'
def files(S, n):                      # the YouTube MP4 and WebM of one video
    a = [f for f in glob.glob(S + '/mp4/*') if os.path.basename(f)[:-4].replace('♐', '').strip().split('-')[0] == n]
    b = [f for f in glob.glob(P + 'archive-org/*/youtube2/*.webm') + glob.glob(P + 'one-offs/*/*.webm') + glob.glob(P + 'brine/*.webm') if os.path.basename(f).replace('♐', '').strip().split('-')[0] == n]
    return a[0], b[0]
def packets(g, A, N):
    z = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-read_intervals', '%+800', '-show_entries', 'packet=size', '-of', 'csv=p=0', g], capture_output=True, text=True).stdout.split()
    return np.mean([int(x.strip(',')) for x in z][A:A + N])
if __name__ == '__main__':
    S = sys.argv[1]; A, N = 5000, 3000
    for n in sys.argv[2].split(','):
        o = []
        for g in files(S, n):
            H, c, k, m = count(g, A + N); o += [packets(g, A, N), c[A:].mean(), k[A:].sum() / max(1, c[A:].sum())]
        for crf in range(26, 41, 2):
            T, a = make(S, files(S, n)[0], A, N, 'none', 0, 1, crf, '14k', 'st' + n.replace(' ', ''))
            if a[1] <= 1.1 * o[1]: break
        print('%s\t%d\t' % (n, crf) + '\t'.join('%.2f' % x for x in o + a), flush=True)
