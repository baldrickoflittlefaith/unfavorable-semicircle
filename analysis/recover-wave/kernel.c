/* kernel.c: compares the overtones in each window with a template. Built by search.py:  gcc -O3 -march=native -ffast-math -shared -fPIC
   X: windows x bins, complex float, phases counted from the middle of the window. One line of 9 floats for each window and direction (0 forwards, 1 backwards):
   W, sign, rate in bins, S, overtones standing out, overtones used, best S of any candidate, its rate, level of the strongest overtone */
#include <math.h>
#include <string.h>
#define K 18
#define G 96
static float C[G][K], D[G][K];
static float mag(const float *x, int b) { return sqrtf(x[2*b]*x[2*b] + x[2*b+1]*x[2*b+1]); }
void setup(void) { for (int g = 0; g < G; g++) for (int k = 0; k < K; k++) { double a = 2*M_PI*g*(k+1)/G; C[g][k] = cos(a); D[g][k] = sin(a); } }
static float place(const float *x, int b) {          /* true place of a Hann peak at bin b */
    float m = mag(x, b), l = mag(x, b-1), r = mag(x, b+1), a = (l > r ? l : r) / (m + 1e-30f), d = (2*a - 1) / (1 + a); if (d < -.5f) d = -.5f; if (d > .5f) d = .5f; return l > r ? b - d : b + d; }
void run(const float *X, int nw, int nb, int peaks, float fmin, float fmax, float ftop, const float *Tr, const float *Ti, float *out) {
    float tm[K]; for (int k = 0; k < K; k++) tm[k] = sqrtf(Tr[k]*Tr[k] + Ti[k]*Ti[k]);
    for (int w = 0; w < nw; w++) {
        const float *x = X + 2L*w*nb; float *o = out + 18L*w; memset(o, 0, 18*sizeof(float)); o[0] = o[9] = o[6] = o[15] = -1;
        float pm[32]; int pb[32], np = 0, last = (int)(3*fmax); if (last > nb-2) last = nb-2; float a = mag(x, 1), b = mag(x, 2);
        for (int i = 2; i < last; i++) { float c = mag(x, i+1);
            if (b > a && b >= c && (np < peaks || b > pm[np-1])) { int j = np < peaks ? np++ : np-1; while (j > 0 && pm[j-1] < b) { pm[j] = pm[j-1]; pb[j] = pb[j-1]; j--; } pm[j] = b; pb[j] = i; }
            a = b; b = c; }
        for (int p = 0; p < np; p++) { float f = place(x, pb[p]);
            for (int j = 1; j <= 3; j++) { float r = f / j; if (r < fmin || r > fmax) continue;
                if (j < 3) { int q = (int)(3*r + .5f), e = q; if (q+2 >= nb) continue; if (mag(x, q-1) > mag(x, e)) e = q-1; if (mag(x, q+1) > mag(x, e)) e = q+1; float v = place(x, e)/3; if (fabsf(v - r) < .35f) r = v; }
                int n = (int)(ftop / r); if (n > K) n = K; if (n < 10) continue;
                float m[K], vr[K], vi[K], lo = 0, big = 0; int st = 0;
                for (int k = 0; k < n; k++) { int q = (int)((k+1)*r + .5f); float l = mag(x, (int)((k+.5f)*r + .5f)), h = mag(x, (int)((k+1.5f)*r + .5f)); int e = q; float c = mag(x, q);
                    if (c > l + h) st++; float u = mag(x, q-1); if (u > c) { c = u; e = q-1; } u = mag(x, q+1); if (u > c) { c = u; e = q+1; } m[k] = c; vr[k] = x[2*e]; vi[k] = x[2*e+1]; if (c > big) big = c; }
                if (st < 8) continue;
                float tt = 0, mm = 0, tb = 0; for (int k = 0; k < n; k++) { tt += tm[k]; mm += m[k]; if (tm[k] > tb) tb = tm[k]; }
                float sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0; lo = -45;
                for (int k = 0; k < n; k++) { float A = 20*log10f(m[k]/big + 1e-9f), B = 20*log10f(tm[k]/tb + 1e-9f); if (A < lo) A = lo; if (B < lo) B = lo; sx += A; sy += B; sxx += A*A; syy += B*B; sxy += A*B; }
                float s = (sxy - sx*sy/n) / sqrtf((sxx - sx*sx/n) * (syy - sy*sy/n) + 1e-9f), z = 1 / sqrtf(tt*mm + 1e-30f);
                for (int d = 0; d < 2; d++) { float ar[K], ai[K], hi = 0, sg = 1;                                        /* v conj(t), or v t for backwards, each divided by the root of its strength */
                    for (int k = 0; k < n; k++) { float q = z / sqrtf(m[k]*tm[k] + 1e-30f), tr = Tr[k], ti = d ? -Ti[k] : Ti[k]; ar[k] = (vr[k]*tr + vi[k]*ti)*q; ai[k] = (vi[k]*tr - vr[k]*ti)*q; }
                    for (int g = 0; g < G; g++) { float c = 0; for (int k = 0; k < n; k++) c += ar[k]*C[g][k] + ai[k]*D[g][k]; if (c > hi) { hi = c; sg = 1; } if (-c > hi) { hi = -c; sg = -1; } }
                    float *y = o + 9*d; if (hi > y[0]) { y[0] = hi; y[1] = sg; y[2] = r; y[3] = s; y[4] = st; y[5] = n; y[8] = big; } if (s > y[6]) { y[6] = s; y[7] = r; } }
            } }
    }
}
