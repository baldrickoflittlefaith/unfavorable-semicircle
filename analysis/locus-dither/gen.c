/* gen.c: random generators of the candidate programs, run in closed loop through the Lipshitz filter. gcc -O3 -march=native -fopenmp -shared -fPIC -o gen.so gen.c -lm
   kind 0: Microsoft rand (s=214013s+2531011, bits 16-30, RAND_MAX 32767), r = u1/32767 + u2/32767 - 1        (Audacity on Windows)
   kind 1: s=1664525s+1013904223, 32 bits; two signed halves added, as SoX    kind 2: the same generator, difference of two, as FFmpeg
   kind 3: x=16807x mod 2^31-1, RAND_MAX 2^31-1                                                                (Audacity with the older macOS rand) */
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static const double C[5]={2.033,-2.165,1.959,-1.590,.6149};
static inline double draw(int k,uint32_t*s){ uint32_t a,b;
  if(k==0){ *s=*s*214013u+2531011u; a=(*s>>16)&32767; *s=*s*214013u+2531011u; b=(*s>>16)&32767; return (a+b)*(1./32767)-1; }
  if(k==3){ a=(uint64_t)*s*16807%2147483647u; b=(uint64_t)a*16807%2147483647u; *s=b; return ((double)a+b)/2147483647.-1; }
  a=*s*1664525u+1013904223u; b=a*1664525u+1013904223u; *s=b; return k==1? ((int32_t)a>>16)/65536.+((int32_t)b>>16)/65536. : (double)a/4294967295.-(double)b/4294967295.; }
/* runs one state; returns how many values were followed before the log likelihood fell below cut; *ll = sum. n_out optional */
long run(int k,uint32_t s,const double *e0,const float *lk,int NN,int N0,long T,double cut,long reset,long phase,double *ll,int *n_out,uint32_t *end){
  double e[5]; memcpy(e,e0,sizeof e); double L=0; long i; for(i=0;i<T;i++){ if(reset&&(i-phase)%reset==0) memset(e,0,sizeof e);
    double f=C[0]*e[0]+C[1]*e[1]+C[2]*e[2]+C[3]*e[3]+C[4]*e[4], x=rint(f+draw(k,&s)); int j=(int)x-N0; L+=(j<0||j>=NN)?-12:lk[i*NN+j]; if(n_out) n_out[i]=(int)x; if(L<cut) break;
    e[4]=e[3];e[3]=e[2];e[2]=e[1];e[1]=e[0];e[0]=f-x; } *ll=L; if(end) *end=s; return i; }
/* all states: the two that are followed longest */
void search(int k,uint64_t states,const double *e0,const float *lk,int NN,int N0,long T,double cut,uint32_t *bs,long *bn,double *bl){
  bn[0]=bn[1]=-1;
  #pragma omp parallel
  { uint32_t s0=0,s1=0; long n0=-1,n1=-1; double l0=0,l1=0;
    #pragma omp for schedule(static)
    for(int64_t s=(k==3);s<(int64_t)states;s++){ double l; long n=run(k,(uint32_t)s,e0,lk,NN,N0,T,cut,0,0,&l,0,0);
      if(n>n0){ n1=n0;s1=s0;l1=l0; n0=n;s0=s;l0=l; } else if(n>n1){ n1=n;s1=s;l1=l; } }
    #pragma omp critical
    { long n[2]={n0,n1}; uint32_t q[2]={s0,s1}; double l[2]={l0,l1}; for(int u=0;u<2;u++){ if(n[u]>bn[0]){ bn[1]=bn[0];bs[1]=bs[0];bl[1]=bl[0]; bn[0]=n[u];bs[0]=q[u];bl[0]=l[u]; } else if(n[u]>bn[1]){ bn[1]=n[u];bs[1]=q[u];bl[1]=l[u]; } } } } }
/* number of draws from state a to state b of the Microsoft generator, modulo 2^31 (bit by bit) */
uint32_t draws(uint32_t a,uint32_t b){ uint32_t A=214013u,B=2531011u,n=0; for(int i=0;i<31;i++){ if((a^b)>>i&1){ a=a*A+B; n|=1u<<i; } B=B*(A+1); A=A*A; } return n; }
/* Audacity's arithmetic from a block's start: single precision, the sample itself inside the sum. wide=1: sums in double, stored as float (x87). smp[i] = (b-128)*256. n counts from the sample; clipping at -32768 is after the filter */
static inline float drawf(int k,uint32_t*s,int wide){ double u[2]; for(int i=0;i<2;i++){ if(k==0){ *s=*s*214013u+2531011u; int a=(*s>>16)&32767; u[i]=wide? a/32767.-.5 : (float)((float)a/32767.f)-.5f; } else { *s=(uint64_t)*s*16807%2147483647u; float R=2147483647.f; u[i]=wide? *s/(double)R-.5 : (float)((float)*s/R)-.5f; } } return wide? (float)(u[0]+u[1]) : (float)u[0]+(float)u[1]; }
long block(int k,uint32_t s,int wide,const float *smp,const float *lk,int NN,int N0,long T,double cut,double *ll,int *n_out,uint32_t *end){
  static const float c[5]={2.033f,-2.165f,1.959f,-1.590f,.6149f}; float e[5]={0,0,0,0,0}; double L=0; long i; for(i=0;i<T;i++){ float r=drawf(k,&s,wide),xe;
    if(wide) xe=(float)(smp[i]+(double)e[0]*c[0]+(double)e[1]*c[1]+(double)e[2]*c[2]+(double)e[3]*c[3]+(double)e[4]*c[4]);
    else { xe=smp[i]+e[0]*c[0]; xe=xe+e[1]*c[1]; xe=xe+e[2]*c[2]; xe=xe+e[3]*c[3]; xe=xe+e[4]*c[4]; }
    long x=lrintf(wide?(float)((double)xe+r):xe+r); int n=(int)(x-(long)smp[i]),j=n-N0; L+=(j<0||j>=NN)?-12:lk[i*NN+j]; if(n_out) n_out[i]=n; if(L<cut) break; e[4]=e[3];e[3]=e[2];e[2]=e[1];e[1]=e[0];e[0]=xe-(float)x; } *ll=L; if(end) *end=s; return i; }
void searchblock(int k,int wide,const float *smp,const float *lk,int NN,int N0,long T,double cut,uint32_t *bs,long *bn){ bn[0]=bn[1]=-1; int64_t S=k==3?2147483647ll:2147483648ll;
  #pragma omp parallel
  { uint32_t s0=0,s1=0; long n0=-1,n1=-1;
    #pragma omp for schedule(static)
    for(int64_t s=(k==3);s<S;s++){ double l; long n=block(k,(uint32_t)s,wide,smp,lk,NN,N0,T,cut,&l,0,0); if(n>n0){n1=n0;s1=s0;n0=n;s0=s;} else if(n>n1){n1=n;s1=s;} }
    #pragma omp critical
    { long n[2]={n0,n1}; uint32_t q[2]={s0,s1}; for(int u=0;u<2;u++){ if(n[u]>bn[0]){bn[1]=bn[0];bs[1]=bs[0];bn[0]=n[u];bs[0]=q[u];} else if(n[u]>bn[1]){bn[1]=n[u];bs[1]=q[u];} } } } }
