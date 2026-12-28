/* C13.  cc -O3 -o select select.c; ./select KEEP   KEEP: file of 386 characters 0/1, 1 = corner kept */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define M 0x5DEECE66DULL
#define A 0xBULL
#define K ((1ULL<<48)-1)
static char k[400]; static int n;
static int run(uint64_t X,int side,uint32_t*lo,uint32_t*hi){ uint32_t a=0,b=0xffffffffu; /* side 1: kept below the limit */
  for(int i=0;i<n;i++){ X=(M*X+A)&K; uint32_t r=(uint32_t)(X>>17); if((k[i]=='1')==side){ if(r>a)a=r; } else if(r<b)b=r; if(a>=b) return i; } *lo=a;*hi=b; return n; }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); fgets(k,400,f); n=strcspn(k,"\n"); int best=0; uint32_t lo,hi; long hits=0;
  for(int s=0;s<2;s++){ for(uint64_t q=0;q<(1ULL<<32);q++){ int d=run((q<<16)|0x330E,s,&lo,&hi); if(d>best)best=d; if(d==n){hits++;printf("HIT start %llu side %d limit %.4f-%.4f\n",(unsigned long long)q,s,lo/2147483648.,hi/2147483648.);} }
    uint64_t X=0; for(long t=0;t<1000000000L;t++){ if(run(X,s,&lo,&hi)==n){hits++;printf("HIT unseeded after %ld side %d\n",t,s);} X=(M*X+A)&K; }
    for(uint64_t q=0;q<4096;q++){ X=(q<<16)|0x330E; for(long t=0;t<1000000L;t++){ if(run(X,s,&lo,&hi)==n){hits++;printf("HIT start %llu after %ld side %d\n",(unsigned long long)q,t,s);} X=(M*X+A)&K; } } fflush(stdout); }
  printf("corners %d, hits %ld, longest run before the first contradiction %d\n",n,hits,best); }
