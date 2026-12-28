/* decode.c : the K integer texts nearest to a center in a quadratic form (used by control.py). gcc -O2 -shared -fPIC */
#include <math.h>
#define MAXK 64
static int n, K, have, ab[128], na; static double L[8][8], c[8], best[MAXK]; static int out[MAXK][8], cur[8]; static long seen, limit;
static void put(double d) { int i; if (have == K && d >= best[K - 1]) return; if (have < K) have++; for (i = have - 1; i > 0 && best[i - 1] > d; i--) { best[i] = best[i - 1]; for (int j = 0; j < n; j++) out[i][j] = out[i - 1][j]; } best[i] = d; for (int j = 0; j < n; j++) out[i][j] = cur[j]; }
static void go(int k, double d) {
  if (++seen > limit) return; double s = 0; for (int j = k + 1; j < n; j++) s += L[k][j] * (cur[j] - c[j]); double m = c[k] - s / L[k][k]; int hi = 0; while (hi < na && ab[hi] < m) hi++; int lo = hi - 1;
  while (lo >= 0 || hi < na) { int v; if (hi >= na || (lo >= 0 && m - ab[lo] <= ab[hi] - m)) v = ab[lo--]; else v = ab[hi++]; double e = L[k][k] * (v - m), q = d + e * e; double r = have == K ? best[K - 1] : best[MAXK - 1]; if (q >= r) return; cur[k] = v; if (k == 0) put(q); else go(k - 1, q); }
}
/* U: upper triangular, U'U = form; radius: only texts with a squared distance under it. returns how many were found, negative if the search was cut short */
int decode(int n_, const double *U, const double *cen, double radius, int K_, const int *alpha, int na_, long limit_, double *bo, int *oo) {
  n = n_; K = K_; have = 0; na = na_; seen = 0; limit = limit_; for (int i = 0; i < na; i++) ab[i] = alpha[i]; for (int i = 0; i < n; i++) { c[i] = cen[i]; for (int j = 0; j < n; j++) L[i][j] = U[i * n + j]; } best[MAXK - 1] = radius; go(n - 1, 0);
  for (int i = 0; i < have; i++) { bo[i] = best[i]; for (int j = 0; j < n; j++) oo[i * n + j] = out[i][j]; } return seen > limit ? -have - 1 : have; }
