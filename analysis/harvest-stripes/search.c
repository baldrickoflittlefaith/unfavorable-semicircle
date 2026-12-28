/* The two heavy steps of the search; see CHECKS.txt. Built by stripes.py. */
#include <math.h>
#include <string.h>
#define B 1024
/* step 1. g: averages, one per 48 frames; lists l0..l1 on that grid; T targets x 10, mean 0, length 1; row: 10 row numbers from the middle row.
   Keeps the best 16 places for each target and row step. */
void sieve(const float *g, int nl, const long *l0, const long *l1, int T, const float *m, const float *row, int nd, const int *Ds, const float *Fs, float half, float floor_sd, float *val, long *pos){
  static float x2[B], x1[B], sd[B], q[B], mix[10][B];
  for (int i = 0; i < nd; i++) {
    long o[10], o2[10]; float f = Fs[i]; for (int k = 0; k < 10; k++) o[k] = lroundf(row[k] * Ds[i] / 48.f), o2[k] = lroundf((row[k] + 1) * Ds[i] / 48.f);
    long edge = (long)ceilf((half + 1) * fabsf((float)Ds[i]) / 48.f) + 1;
    float *V = val + (long)i * T * 16; long *P = pos + (long)i * T * 16; for (int j = 0; j < T * 16; j++) V[j] = -2, P[j] = -1;
    for (int l = 0; l < nl; l++) for (long a = l0[l] + edge; a < l1[l] - edge; a += B) {
      int n = l1[l] - edge - a < B ? l1[l] - edge - a : B;
      memset(x1, 0, sizeof x1); memset(x2, 0, sizeof x2);
      for (int k = 0; k < 10; k++) { const float *u = g + a + o[k], *v = g + a + o2[k]; float *p = mix[k]; for (int j = 0; j < n; j++) p[j] = (1 - f) * u[j] + f * v[j]; for (int j = 0; j < n; j++) x1[j] += p[j], x2[j] += p[j] * p[j]; }
      for (int j = 0; j < n; j++) { float v = x2[j] - x1[j] * x1[j] / 10; sd[j] = v > 10 * floor_sd * floor_sd ? 1 / sqrtf(v) : 0; }
      for (int t = 0; t < T; t++) {
        const float *w = m + t * 10; const float *p[10]; for (int k = 0; k < 10; k++) p[k] = mix[k];
        float top = -2;
        for (int j = 0; j < n; j++) { q[j] = (w[0]*p[0][j] + w[1]*p[1][j] + w[2]*p[2][j] + w[3]*p[3][j] + w[4]*p[4][j] + w[5]*p[5][j] + w[6]*p[6][j] + w[7]*p[7][j] + w[8]*p[8][j] + w[9]*p[9][j]) * sd[j]; }
        for (int j = 0; j < n; j++) top = q[j] > top ? q[j] : top;
        float *v = V + t * 16; long *u = P + t * 16;
        if (top > v[15]) for (int j = 0; j < n; j++) if (q[j] > v[15]) { int z = 15; while (z && v[z - 1] < q[j]) v[z] = v[z - 1], u[z] = u[z - 1], z--; v[z] = q[j]; u[z] = a + j; }
      }
    }
  }
}
/* step 4. y: detail of the target in R rows x C columns, row averages off, length 1; the best of t +-160, D +-3, s -4..4 for one place. */
float detail(const unsigned char *x, long n0, long n1, long t, int D, int R, int C, const float *rowf, const float *y, long *bt, int *bD, int *bs, float *bf){
  float best = -2; static float line[4096];
  for (int d = D - 3; d <= D + 3; d++) for (int s = -4; s <= 4; s++) if (s) for (int q = 0; q < 4; q++) {
    float f = q / 4.f; static float xy[321], xx[321]; memset(xy, 0, sizeof xy); memset(xx, 0, sizeof xx); int bad = 0;
    for (int r = 0; r < R && !bad; r++) {
      long c0 = t + lroundf(rowf[r] * d) - lroundf((C - 1) / 2.f * s); long lo = c0 - 160 + (s < 0 ? s * (C - 1) : 0), hi = c0 + 160 + (s > 0 ? s * (C - 1) : 0);
      if (lo < n0 || hi >= n1 || (q && (lo + d < n0 || hi + d >= n1))) { bad = 1; break; }
      static float sx[321], sq[321], sy[321]; memset(sx, 0, sizeof sx); memset(sq, 0, sizeof sq); memset(sy, 0, sizeof sy);
      for (int i = 0; i <= hi - lo; i++) line[i] = q ? (1 - f) * x[lo + i] + f * x[lo + d + i] : x[lo + i];
      for (int c = 0; c < C; c++) { const float *p = line + (c0 - 160 + s * c - lo); float w = y[r * C + c]; for (int j = 0; j < 321; j++) sx[j] += p[j], sq[j] += p[j] * p[j], sy[j] += w * p[j]; }
      for (int j = 0; j < 321; j++) xy[j] += sy[j], xx[j] += sq[j] - sx[j] * sx[j] / C;
    }
    if (bad) continue;
    for (int j = 0; j < 321; j++) { float v = xy[j] / sqrtf(xx[j] + 1.f * R); if (v > best) best = v, *bt = t + j - 160, *bD = d, *bs = s, *bf = f; }
  }
  return best;
}
