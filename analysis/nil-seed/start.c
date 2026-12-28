/* start.c: every starting number of .NET's Random against the first letters of a series.  start LETTERS NFILES GAP FROM TO ; GAP = place of an unheard file or 99 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define M 2147483647
static int A[56]; static int ip, iq;
static void seed(int s){ int a = s == (int)0x80000000 ? M : abs(s), mj = 161803398 - a, mk = 1; A[55] = mj; for (int i = 1; i < 55; i++){ int j = 21 * i % 55; A[j] = mk; mk = mj - mk; if (mk < 0) mk += M; mj = A[j]; }
  for (int k = 1; k < 5; k++) for (int i = 1; i < 56; i++){ A[i] = (int)((unsigned)A[i] - (unsigned)A[1 + (i + 30) % 55]); if (A[i] < 0) A[i] += M; } ip = 0; iq = 21; }
static int next(void){ if (++ip >= 56) ip = 1; if (++iq >= 56) iq = 1; int r = A[ip] - A[iq]; if (r == M) r--; if (r < 0) r += M; A[ip] = r; return r; }
int main(int c, char **v){ static signed char w[70000]; int n = strlen(v[1]), N = atoi(v[2]), g = atoi(v[3]); long lo = atol(v[4]), hi = atol(v[5]); if (c > 6) { seed(atoi(v[6])); printf("draws of %s: %d", v[6], next()); printf(" %d\n", next()); return 0; }
  for (int i = 0; i < n; i++){ char x = v[1][i]; int q = x == '-' ? -1 : x <= '9' ? x - '0' : x - 'A' + 10; if (q >= g) q++; w[i] = q; }
  int T = 14, d[64]; 
  for (long s = lo; s < hi; s++){ seed((int)s); for (int i = 0; i < 41 + T; i++) d[i] = (int)((double)next() * (1.0 / M) * N);
    for (int k = 0; k <= 40; k++){ int ok = 1, m = 0; for (int i = 0; i < T; i++) if (w[i] >= 0){ if (w[i] != d[k + i]) { ok = 0; break; } m++; } if (ok && m >= 8) { seed((int)s); for (int i = 0; i < k; i++) next(); int h = 0, z = 0; for (int i = 0; i < n; i++){ int q = (int)((double)next() * (1.0 / M) * N); if (w[i] >= 0){ z++; h += q == w[i]; } } printf("start %ld, offset %d: %d first letters, whole series %d of %d\n", s, k, m, h, z); fflush(stdout); } } }
  return 0; }
