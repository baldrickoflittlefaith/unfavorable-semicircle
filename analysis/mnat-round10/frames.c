/* frames.c : for every frame of a video, how much it holds that its neighbours or a flat colour do not. Marks and terms: CHECKS.txt
   build: gcc -O3 -march=native -mprefer-vector-width=512 -o frames frames.c -lavformat -lavcodec -lavutil
   frames VIDEO OUT [seconds] : OUT gets one record a frame: double time, int32 key, int32 number, uint16 x 186.
   Order of the first 60: kind (within, one frame, two frames) x plane (light, colour) x ceiling (4, 16, 64) x window (8, 16, frame) = 54, then the change of the whole frame without removal of its middle value: plane x ceiling = 6.
   Then 72: strokes only (a pixel counts as the least of three in a line, the largest of four directions, to one side): kind (within, within less the mean of 7 x 7, one frame, two frames) x plane x ceiling x window.
   Then 54: lines only (as strokes, but each pixel is measured against those at both sides of the line): kind (within, one frame, two frames) x plane x ceiling x window. */
#include <libavformat/avformat.h>
#include <libavcodec/avcodec.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NS 186
typedef struct { uint8_t *p[3]; int m[3]; double t; int key, n; } F;
static int W, H, w2, h2, sh; static F R[4]; static FILE *o; static const int CE[3] = {4, 16, 64};
static int med(const uint8_t *p, int n){ int h[256] = {0}, c = 0, i; for (i = 0; i < n; i++) h[p[i]]++; for (i = 0; i < 256; i++) if ((c += h[i])*2 >= n) return i; return 255; }
static uint16_t cap(long v){ return v > 65535 ? 65535 : v; }
static void sums(const uint8_t *a, int w, int h, int cell, int c, uint16_t *out){   /* highest window of 2 x 2 cells, of 4 x 4 cells, whole */
    int cw = (w+cell-1)/cell, ch = (h+cell-1)/cell; static int G[80*80]; uint16_t col[560]; long all = 0, b1 = 0, b2 = 0;
    for (int y = 0; y < ch; y++){ memset(col, 0, sizeof col);
        for (int k = y*cell; k < (y+1)*cell && k < h; k++){ const uint8_t *q = a+k*w; for (int x = 0; x < w; x += 32) for (int i = 0; i < 32; i++) col[x+i] += q[x+i] < c ? q[x+i] : c; }
        memset(col+w, 0, 2*(sizeof col/2-w)); int *g = G+y*cw, s = 0; if (cell == 4) for (int x = 0; x < cw; x++) g[x] = col[4*x]+col[4*x+1]+col[4*x+2]+col[4*x+3]; else for (int x = 0; x < cw; x++) g[x] = col[2*x]+col[2*x+1]; for (int x = 0; x < cw; x++) s += g[x]; all += s; }
    static int P[80*80]; for (int y = 0; y+1 < ch; y++){ const int *g = G+y*cw, *k = g+cw; int *q = P+y*cw, m = 0; for (int x = 0; x < cw-1; x++){ int s = g[x]+g[x+1]+k[x]+k[x+1]; q[x] = s; m = s > m ? s : m; } if (m > b1) b1 = m; }
    for (int y = 0; y+3 < ch; y++){ const int *g = P+y*cw, *k = g+2*cw; int m = 0; for (int x = 0; x < cw-3; x++){ int s = g[x]+g[x+2]+k[x]+k[x+2]; m = s > m ? s : m; } if (m > b2) b2 = m; }
    out[0] = cap(b1); out[1] = cap(b2); out[2] = cap(all >> sh); }
static inline int one(int d, int e){ return d > 0 && e > 0 ? (d < e ? d : e) : d < 0 && e < 0 ? (d > e ? -d : -e) : 0; }
static void lay(const F *b, const F *x, const F *a, int pl, int mode, uint8_t *out){   /* mode 0 within, 1 against both neighbours, 2 the same without the middle values */
    int n = pl ? w2*h2 : W*H; const uint8_t *X = x->p[pl]; int mx = x->m[pl];
    if (!mode){ for (int i = 0; i < n; i++){ int d = X[i]-mx; out[i] = d < 0 ? -d : d; } return; }
    const uint8_t *B = b->p[pl], *A = a->p[pl]; int db = mode == 1 ? mx-b->m[pl] : 0, da = mode == 1 ? mx-a->m[pl] : 0;
    for (int i = 0; i < n; i++){ int16_t d = X[i]-B[i]-db, e = X[i]-A[i]-da, p = d < e ? d : e, q = d > e ? d : e; p = p > 0 ? p : 0; q = q < 0 ? -q : 0; int16_t v = p > q ? p : q; out[i] = v > 255 ? 255 : v; } }
static void sgn(const F *b, const F *x, const F *a, int pl, int mode, int16_t *r){   /* the same with its sign; mode 0 within, 1 against both neighbours */
    int n = pl ? w2*h2 : W*H; const uint8_t *X = x->p[pl], *B = b->p[pl], *A = a->p[pl]; int mx = x->m[pl], db = mx-b->m[pl], da = mx-a->m[pl];
    if (!mode){ for (int i = 0; i < n; i++) r[i] = X[i]-mx; return; }
    for (int i = 0; i < n; i++){ int16_t d = X[i]-B[i]-db, e = X[i]-A[i]-da, p = d < e ? d : e, q = d > e ? d : e; r[i] = (p > 0 ? p : 0)+(q < 0 ? q : 0); } }
static void soft(int16_t *r, int w, int h){   /* less the mean of 7 x 7, single pixels held at 24 */
    static int I[600*600]; int W1 = w+1; for (int x = 0; x <= w; x++) I[x] = 0;
    for (int y = 0; y < h; y++){ int s = 0; I[(y+1)*W1] = 0; for (int x = 0; x < w; x++){ int v = r[y*w+x]; s += v > 24 ? 24 : v < -24 ? -24 : v; I[(y+1)*W1+x+1] = I[y*W1+x+1]+s; } }
    for (int y = 0; y < h; y++){ int a = y > 3 ? y-3 : 0, b = y+4 < h ? y+4 : h; for (int x = 0; x < w; x++){ int c = x > 3 ? x-3 : 0, d = x+4 < w ? x+4 : w; float m = (float)(I[b*W1+d]-I[a*W1+d]-I[b*W1+c]+I[a*W1+c])/((b-a)*(d-c)); r[y*w+x] -= (int)(m < 0 ? m-.5f : m+.5f); } } }
/* the images are worked through in one row; masks take away what would cross an edge */
static uint8_t *mask(int w, int h, int dx, int dy, int ax, int ay){ static struct { int w, h, d, a; uint8_t *m; } K[32]; static int n = 0; int d = dx*4+dy, a = ax*8+ay; for (int i = 0; i < n; i++) if (K[i].w == w && K[i].h == h && K[i].d == d && K[i].a == a) return K[i].m;
    uint8_t *m = calloc(w*h+64, 1); for (int y = ay; y < h-ay; y++) for (int x = ax; x < w-ax; x++) m[y*w+x] = 255; K[n].w = w; K[n].h = h; K[n].d = d; K[n].a = a; K[n].m = m; n++; return m; }
static const int DR[4][2] = {{1, 0}, {0, 1}, {1, 1}, {-1, 1}};
static void along(const int16_t *restrict q, int w, int h, int dx, int dy, uint8_t *restrict z){
    int o = dy*w+dx, n = w*h; const uint8_t *restrict m = mask(w, h, dx, dy, dx ? 1 : 0, dy ? 1 : 0);
    for (int i = o; i < n-o; i++){ int16_t a = q[i-o], b = q[i+o], c = q[i], lo = a < b ? a : b, hi = a > b ? a : b; lo = lo < c ? lo : c; hi = hi > c ? hi : c; hi = -hi; lo = lo > hi ? lo : hi; lo = lo < 0 ? 0 : lo; lo = lo > 255 ? 255 : lo; uint8_t u = (uint8_t)lo & m[i]; z[i] = z[i] > u ? z[i] : u; } }
static void stroke(const int16_t *r, int w, int h, uint8_t *out){ memset(out, 0, w*h); for (int k = 0; k < 4; k++) along(r, w, h, DR[k][0], DR[k][1], out); }
static void side(const int16_t *restrict q, int w, int h, int nx, int ny, int k, int16_t *restrict t){
    int m = abs(ny*w+nx), n = w*h; const uint8_t *restrict M = mask(w, h, nx, ny, abs(nx), abs(ny)); memset(t, 0, 2*n);
    for (int i = m; i < n-m; i++){ int16_t a = q[i-m], b = q[i+m], c = q[i], lo = c-(a > b ? a : b), hi = c-(a < b ? a : b), v = lo > 0 ? lo : hi < 0 ? hi : 0; t[i] = M[i] ? v : 0; } }
static void ridge(const int16_t *r, int w, int h, int g, uint8_t *out){ static int16_t t[600*600]; memset(out, 0, w*h); for (int k = 0; k < 4; k++){ int dx = DR[k][0], dy = DR[k][1]; side(r, w, h, -dy*g, dx*g, k, t); along(t, w, h, dx, dy, out); } }
static int16_t *i1; static uint8_t *u1, *u2; static uint16_t S[NS];
static void planes(const F *b, const F *x, const F *a, int mode, int base){
    uint16_t t[3];
    lay(b, x, a, 0, mode, u1); for (int c = 0; c < 3; c++){ sums(u1, W, H, 4, CE[c], t); if (mode < 2) memcpy(S+base+c*3, t, 6); else S[base+c] = t[2]; }
    lay(b, x, a, 1, mode, u1); lay(b, x, a, 2, mode, u2); for (int i = 0; i < w2*h2; i++){ int s = u1[i]+u2[i]; u1[i] = s > 255 ? 255 : s; }
    for (int c = 0; c < 3; c++){ sums(u1, w2, h2, 2, CE[c], t); if (mode < 2) memcpy(S+base+9+c*3, t, 6); else S[base+3+c] = t[2]; } }
static void strokes(const F *b, const F *x, const F *a, int mode, int sf, int base){   /* sf 0 strokes, 1 strokes without soft parts, 2 lines */
    int g = W < 32 ? 1 : 2;
    for (int pl = 0; pl < 2; pl++){ int w = pl ? w2 : W, h = pl ? h2 : H;
        sgn(b, x, a, pl, mode, i1); if (sf == 1) soft(i1, w, h); if (sf < 2) stroke(i1, w, h, u1); else ridge(i1, w, h, pl ? 1 : g, u1);
        if (pl){ sgn(b, x, a, 2, mode, i1); if (sf == 1) soft(i1, w, h); if (sf < 2) stroke(i1, w, h, u2); else ridge(i1, w, h, 1, u2); for (int i = 0; i < w*h; i++){ int s = u1[i]+u2[i]; u1[i] = s > 255 ? 255 : s; } }
        for (int c = 0; c < 3; c++) sums(u1, w, h, pl ? 2 : 4, CE[c], S+base+pl*9+c*3); } }
static void give(const F *b, const F *x, const F *a, const F *a2){
    planes(b, x, a, 0, 0); planes(b, x, a, 1, 18); planes(b, x, a2, 1, 36); planes(b, x, a, 2, 54);
    strokes(b, x, a, 0, 0, 60); strokes(b, x, a, 0, 1, 78); strokes(b, x, a, 1, 0, 96); strokes(b, x, a2, 1, 0, 114);
    strokes(b, x, a, 0, 2, 132); strokes(b, x, a, 1, 2, 150); strokes(b, x, a2, 1, 2, 168);
    fwrite(&x->t, 8, 1, o); fwrite(&x->key, 4, 1, o); fwrite(&x->n, 4, 1, o); fwrite(S, 2, NS, o); }
static int video(const char *name, double end){
    AVFormatContext *f = NULL; if (avformat_open_input(&f, name, NULL, NULL)) return 1; if (avformat_find_stream_info(f, NULL) < 0){ avformat_close_input(&f); return 1; }
    const AVCodec *k; int s = av_find_best_stream(f, AVMEDIA_TYPE_VIDEO, -1, -1, &k, 0); if (s < 0){ avformat_close_input(&f); return 2; }
    if (f->streams[s]->codecpar->width > 480 || f->streams[s]->codecpar->height > 480){ avformat_close_input(&f); return 4; }   /* enlarged copies are left out */
    AVCodecContext *x = avcodec_alloc_context3(k); avcodec_parameters_to_context(x, f->streams[s]->codecpar); x->thread_count = 1; if (avcodec_open2(x, k, NULL)) return 3;
    double tb = av_q2d(f->streams[s]->time_base); W = x->width; H = x->height; w2 = (W+1)/2; h2 = (H+1)/2; for (sh = 0; (64L*W*H >> sh) > 65535; sh++);
    free(u1); free(u2); free(i1); u1 = calloc(W*H+256, 1); u2 = calloc(W*H+256, 1); i1 = calloc(2*W*H+256, 1); for (int i = 0; i < 4; i++) for (int j = 0; j < 3; j++){ free(R[i].p[j]); R[i].p[j] = calloc(W*H+256, 1); }
    AVPacket *p = av_packet_alloc(); AVFrame *g = av_frame_alloc(); int n = 0, done = 0, odd = 0;
    while (!done){ int r = av_read_frame(f, p); if (r < 0) done = 1; else if (p->stream_index != s){ av_packet_unref(p); continue; }
        avcodec_send_packet(x, done ? NULL : p); av_packet_unref(p);
        while (!avcodec_receive_frame(x, g)){ if (g->width != W || g->height != H || (g->format != AV_PIX_FMT_YUV420P && g->format != AV_PIX_FMT_YUVJ420P)){ odd++; av_frame_unref(g); continue; }
            F *z = &R[n%4]; for (int j = 0; j < 3; j++){ int ww = j ? w2 : W, hh = j ? h2 : H; for (int y = 0; y < hh; y++) memcpy(z->p[j]+y*ww, g->data[j]+y*g->linesize[j], ww); z->m[j] = med(z->p[j], ww*hh); }
            z->t = g->best_effort_timestamp == AV_NOPTS_VALUE ? -1 : g->best_effort_timestamp*tb; z->key = !!(g->flags & AV_FRAME_FLAG_KEY); z->n = n; av_frame_unref(g); n++;
            if (n == 3) give(&R[1], &R[0], &R[1], &R[2]);   /* the first frame has only a frame after it */
            if (n >= 4) give(&R[(n-4)%4], &R[(n-3)%4], &R[(n-2)%4], &R[(n-1)%4]);
            if (z->t > end){ done = 1; break; } } }
    if (n >= 3){ give(&R[(n-3)%4], &R[(n-2)%4], &R[(n-1)%4], &R[(n-1)%4]); give(&R[(n-2)%4], &R[(n-1)%4], &R[(n-2)%4], &R[(n-3)%4]); }   /* the last has only a frame before it */
    av_packet_free(&p); av_frame_free(&g); avcodec_free_context(&x); avformat_close_input(&f); fprintf(stderr, "%d %d %d %d\n", W, H, n, odd); return 0; }
int main(int c, char **v){   /* frames VIDEO OUT [seconds], or frames -l LIST OUT for many short videos (one line of numbers on stderr for each) */
    static char buf[1 << 20], l[4096]; int many = !strcmp(v[1], "-l"); o = fopen(v[2+many], "wb"); setvbuf(o, buf, _IOFBF, sizeof buf); int r = 0;
    if (many){ FILE *q = fopen(v[2], "r"); while (fgets(l, sizeof l, q)){ l[strcspn(l, "\n")] = 0; if (video(l, 1e18)) fprintf(stderr, "0 0 0 0\n"); } } else r = video(v[1], c > 3 ? atof(v[3]) : 1e18);
    fclose(o); return r; }
