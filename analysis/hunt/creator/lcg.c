// Is title_i = output of a 48-bit LCG (Java Random / Math.random / drand48)? argv: titles file, start index
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define M ((1ULL<<48)-1)
#define A 0x5DEECE66DULL
static uint8_t nb[1000000];
static inline uint64_t st(uint64_t s){return (s*A+0xB)&M;}
static inline int out(int fam,uint64_t s){ // title from state after the (first) call
 switch(fam){case 0:return (int)((s>>17)%1000000);           // nextInt(1000000)
  case 1:return (int)(((unsigned __int128)s*1000000)>>48);     // Math.random()*1e6, drand48()*1e6, nextFloat (top bits)
  default:return 0;} }
int main(int c,char**v){int n=0;static int T[60000];FILE*f=fopen(v[1],"r");while(fscanf(f,"%d",&T[n])==1)n++;
 int i0=atoi(v[2]);int W=10,K=60;for(int j=1;j<=W;j++)nb[T[i0+j]]=1;
 long tested=0,h2=0,h3=0;
 for(int fam=0;fam<2;fam++){uint64_t lo,hi;long cnt=fam==0?2148:1;
  for(long q=0;q<cnt;q++){ if(fam==0){uint64_t r=(uint64_t)q*1000000+T[i0];if(r>>31)break;lo=r<<17;hi=lo+(1<<17);}else{lo=(((unsigned __int128)T[i0]<<48)+999999)/1000000;hi=(((unsigned __int128)(T[i0]+1)<<48)+999999)/1000000;}
   for(uint64_t s=lo;s<hi;s++){tested++;uint64_t x=s;for(int k=1;k<=K;k++){x=st(x);if(nb[out(fam,x)]){ // same stride again
      uint64_t y=x;int o=1;for(int m=0;m<2&&o;m++){for(int j=0;j<k;j++)y=st(y);if(nb[out(fam,y)])o++;else break;}
      if(o>=2)h2++;if(o>=3){h3++;printf("HIT fam%d stride%d state%llx\n",fam,k,(unsigned long long)s);}}}}}}
 printf("start %d tested %ld double %ld triple %ld expect triple %.2g\n",i0,tested,h2,h3,tested*(double)K*1e-5*1e-5*1e-5);}
