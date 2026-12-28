"""Does the loudness of WINGSET, LANYARD, UPRIGHT and BRING come and go at a steady rate?
Marks, written before the first run: loudness in 10 ms steps (dB, floor -60). Likeness of the loudness with itself d seconds later, d from 0.3 to 8 s.
 A beat = the highest peak is at 0.3 or more, and the same distance is within 2% of the best in each third of the sound, with at least 0.2 there.
 Its length is then measured again from the peak nearest to 10, 20 and 40 beats.
WINGSET only: where in the beat do the 42 changes of the square fall? R = length of the mean of 42 unit arrows; a link needs p = exp(-42 R^2) under 0.05.
Run in the project folder: nice python3 -B analysis/least-known/beat.py > analysis/least-known/beat.txt"""
import sys; sys.path.insert(0, 'analysis/least-known')
from measure import *
def loud(x): k = len(x) // 441; return np.maximum(10 * np.log10((x[:k * 441].reshape(k, 441) ** 2).mean(1) + 1e-12), -60)
def like(e, d): a, b = e[:-d], e[d:]; return float(np.corrcoef(a, b)[0, 1])
def best(e, lo, hi): v = [(like(e, d), d) for d in range(lo, min(hi, len(e) // 2))]; return max(v)
if __name__ == "__main__":
  for name, pat in (('WINGSET', 'WINGSET-*'), ('LANYARD', '*LANYARD-*'), ('UPRIGHT', '*UPRIGHT-*'), ('BRING', '*BRING-*webm')):
      f = glob.glob(O + pat)[0]; x = sound(f, channels(f))[:, 0]; e = loud(x); r, d = best(e, 30, 801)
      v = np.array([like(e, k) for k in range(30, min(801, len(e) // 2))]); top = [int(i) for i in np.argsort(-v) if 0 < i < len(v) - 1 and v[i] >= v[i - 1] and v[i] >= v[i + 1]][:6]
      print('==', name, '| highest', round(r, 3), 'at', d / 100, 's | highest peaks', [((i + 30) / 100, round(float(v[i]), 2)) for i in top])
      n = len(e) // 3; print('   thirds: best distance and likeness, likeness at the overall best', [(best(e[i * n:i * n + n], 30, 801)[1] / 100, round(best(e[i * n:i * n + n], 30, 801)[0], 2), round(like(e[i * n:i * n + n], d), 2)) for i in range(3)])
      if name in ('WINGSET', 'LANYARD'):
          P = d / 100
          for m in (2, 5, 10, 20, 40):
              c = int(round(m * P * 100)); w = max(3, int(P * 20))
              if c + w < len(e) - 500: q, k = best(np.r_[e], c - w, c + w) if c + w < len(e) // 2 else max((like(e, j), j) for j in range(c - w, c + w)); print('   ', m, 'times: peak at', k / 100, '=', round(k / 100 / m, 4), 'each, likeness', round(q, 3)); P = k / 100 / m
          if name == 'WINGSET':
              t = np.array([float(l.split('\t')[4]) for l in open('analysis/flash-timing/wingset-changes.tsv').read().split('\n')[2:] if l]); R = abs(np.exp(2j * np.pi * t / P).mean()); print('   changes of the square against a beat of', round(P, 4), 's: R', round(float(R), 3), 'p', round(float(np.exp(-len(t) * R * R)), 3), '|', len(t), 'changes')
