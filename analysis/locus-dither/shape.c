/* shape.c: OUR simulation of error-feedback dither as in Audacity (ShapedDither), SoX (dither.h) and FFmpeg (noise shaping). Written new from the published formulae.
   gcc -O2 -shared -fPIC -o shape.so shape.c -lm
   out[i] = n of input 0 (the input of LOCUS is a whole number, so it cancels). kind: 0 no noise, 1 rectangle, 2 triangle (two draws added). reset: memory emptied every so many values (0 = never). ar: feedback on outputs (Gesemann), may be 0. */
#include <math.h>
#include <stdint.h>
#include <string.h>
void shape(const double *c, int nc, const double *ar, int na, int kind, long reset, uint64_t seed, int32_t *out, long n){
  double e[32], o[32]; memset(e,0,sizeof e); memset(o,0,sizeof o); uint64_t s=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;
  for(long i=0;i<n;i++){ if(reset && i%reset==0){memset(e,0,sizeof e); memset(o,0,sizeof o);}
    double r=0; for(int k=0;k<kind;k++){ s^=s<<13; s^=s>>7; s^=s<<17; r+=(double)(s>>11)/9007199254740992.0-.5; }
    double f=0; for(int j=0;j<nc;j++) f+=c[j]*e[j]; for(int j=0;j<na;j++) f+=ar[j]*o[j];
    double x=rint(f+r); memmove(e+1,e,31*sizeof(double)); memmove(o+1,o,31*sizeof(double)); e[0]=f-x; o[0]=f; out[i]=(int32_t)x; } }
