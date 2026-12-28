// clock-step (or all) .NET seeds: posted 5-runs of letters (EL file order) against generator videos with up to G lost videos between neighbours; step s = draws per video
#include "common.h"
#include <immintrin.h>
#include <omp.h>
#define F 3072
#define G 1
typedef __m512i I; typedef u32 V __attribute__((vector_size(64))); typedef i32 VS __attribute__((vector_size(64)));
#define ALL(c) ((V){0}+(u32)(c))
static inline V hi(V x,u32 c){I a=(I)x,m=_mm512_set1_epi32(c);I e=_mm512_mul_epu32(a,m),o=_mm512_mul_epu32(_mm512_srli_epi64(a,32),m);return (V)_mm512_mask_blend_epi32(0xAAAA,_mm512_srli_epi64(e,32),o);}
static void gen(V seed,VS*o,int n){const VS MB=(VS)ALL(2147483647u);VS a[56];VS s=(VS)seed;VS mj=161803398-s,mk=(VS)ALL(1);a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;mk+=(mk<0)&MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];a[i]+=(a[i]<0)&MB;}
 int i=0,p=21;for(int t=0;t<n;t++){if(++i>=56)i=1;if(++p>=56)p=1;VS r=a[i]-a[p];r+=(VS)(r==MB);r+=(r<0)&MB;a[i]=r;o[t]=r;}}
static u32 HE[32768],*K;
static inline I hit(u32*b,I v){return _mm512_and_si512(_mm512_srlv_epi32(_mm512_i32gather_epi32(_mm512_srli_epi32(v,5),b,4),_mm512_and_si512(v,_mm512_set1_epi32(31))),_mm512_set1_epi32(1));}
int main(int c,char**v){int tick=c>4&&!strcmp(v[4],"tick"),smin=2,smax=c>5?atoi(v[5]):4,mark=c>6?atoi(v[6]):1000;
 static int se[70000],le[70000],ti;int n=0;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,&ti)==3)n++;
 K=calloc(69343957/32+8,4);long cnt=0;
 for(int i=0;i+5<=n;i++){int k=0,ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}
  if(ok&&big){if(!(K[k>>5]>>(k&31)&1))cnt++;K[k>>5]|=1u<<(k&31);HE[(k&0xFFFFF)>>5]|=1u<<(k&31);}}
 int np=1;for(int j=0;j<4;j++)np*=G+1;
 fprintf(stderr,"%ld runs; patterns %d; noise per position and step %.4f\n",cnt,np,(double)cnt/69343957*np);
 u64 lo=strtoull(v[2],0,0)/16*16,hi_=strtoull(v[3],0,0);int best[9]={0};double sum[9]={0};long nn=0;
 #pragma omp parallel for schedule(dynamic,2048) reduction(max:best[:9]) reduction(+:sum[:9],nn)
 for(u64 q=lo/16;q<(hi_+15)/16;q++){V sd;for(int i=0;i<16;i++)sd[i]=tick?(u32)((q*16+i)*125/8):(u32)(q*16+i);VS r[F];gen(sd,r,F);I W[5][F];
  for(int i=0;i<F;i++){V x=hi((V)r[i]<<1,37);W[4][i]=(I)x;W[3][i]=(I)(x*37);W[2][i]=(I)(x*1369);W[1][i]=(I)(x*50653);W[0][i]=(I)(x*1874161);}
  nn+=16;
  for(int s=smin;s<=smax;s++){I ct=_mm512_setzero_si512();int span=s*(4+4*G);
   for(int i=0;i+span<F;i++)for(int g=0;g<np;g++){int p1=i+s*(1+g%2),p2=p1+s*(1+g/2%2),p3=p2+s*(1+g/4%2),p4=p3+s*(1+g/8%2);
     I k=_mm512_add_epi32(_mm512_add_epi32(_mm512_add_epi32(W[0][i],W[1][p1]),_mm512_add_epi32(W[2][p2],W[3][p3])),W[4][p4]);
     I h=hit(HE,_mm512_and_si512(k,_mm512_set1_epi32(0xFFFFF)));__mmask16 m=_mm512_test_epi32_mask(h,h);
     if(__builtin_expect(m,0)){I w=_mm512_mask_i32gather_epi32(_mm512_setzero_si512(),m,_mm512_srli_epi32(k,5),K,4);ct=_mm512_add_epi32(ct,_mm512_and_si512(_mm512_srlv_epi32(w,_mm512_and_si512(k,_mm512_set1_epi32(31))),_mm512_set1_epi32(1)));}}
   V x=(V)ct;for(int l=0;l<16;l++){sum[s]+=x[l];if((int)x[l]>best[s])best[s]=x[l];if((int)x[l]>=mark)
    #pragma omp critical
    {printf("HIT seed %u step %d: %u\n",sd[l],s,x[l]);fflush(stdout);}}}}
 printf("# seeds %llu..%llu%s:",(unsigned long long)lo,(unsigned long long)hi_,tick?" (clock steps)":"");for(int s=1;s<=smax;s++)printf(" s%d best %d mean %.1f;",s,best[s],sum[s]/nn);puts("");}
