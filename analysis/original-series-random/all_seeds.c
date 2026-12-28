// all .NET seeds: how many letter 5-mers (any gap place) and how many titles appear in the first D draws
#include "common.h"
#include "gens.h"
#include <immintrin.h>
#include <omp.h>
#define D 2048
#define S 8
typedef __m512i I;
typedef u32 V __attribute__((vector_size(64))); typedef i32 VS __attribute__((vector_size(64)));
#define ALL(c) ((V){0}+(u32)(c))
static inline V hi(V x,u32 c){I a=(I)x,m=_mm512_set1_epi32(c);I e=_mm512_mul_epu32(a,m),o=_mm512_mul_epu32(_mm512_srli_epi64(a,32),m);return (V)_mm512_mask_blend_epi32(0xAAAA,_mm512_srli_epi64(e,32),o);}
static u32 HE[32768];static u32 *K5,*K5e,*T,*Tw,*Dg; 
#define SET(b,x) ((b)[(x)>>5]|=1u<<((x)&31))
static void gen(V seed,VS*o,int n){const VS MB=(VS)ALL(2147483647u);VS a[56];VS s=(VS)seed;VS mj=161803398-s,mk=(VS)ALL(1);a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;mk+=(mk<0)&MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];a[i]+=(a[i]<0)&MB;}
 int i=0,p=21;for(int t=0;t<n;t++){if(++i>=56)i=1;if(++p>=56)p=1;VS r=a[i]-a[p];r+=(VS)(r==MB);r+=(r<0)&MB;a[i]=r;o[t]=r;}}
static inline I hit(u32*b,I v){I w=_mm512_srli_epi32(v,5);return _mm512_and_si512(_mm512_srlv_epi32(_mm512_i32gather_epi32(w,b,4),_mm512_and_si512(v,_mm512_set1_epi32(31))),_mm512_set1_epi32(1));}
#define F 1024
static int pass(V sd,int fT){VS r[F];gen(sd,r,F);I W[5][F],ct=_mm512_setzero_si512();const I o1=_mm512_set1_epi32(1),lo=_mm512_set1_epi32(0xFFFFF),t31=_mm512_set1_epi32(31);
 for(int i=0;i<F;i++){V u=(V)r[i]<<1;V x=hi(u,37);W[4][i]=(I)x;W[3][i]=(I)(x*37);W[2][i]=(I)(x*1369);W[1][i]=(I)(x*50653);W[0][i]=(I)(x*1874161);ct=_mm512_add_epi32(ct,hit(Tw,(I)hi(u,1000000)));}
 if(_mm512_cmpge_epi32_mask(ct,_mm512_set1_epi32(fT)))return 1;
 for(int s=1;s<=S;s++){I ce=_mm512_setzero_si512();for(int i=0;i+4*s<F;i++){I k=_mm512_add_epi32(_mm512_add_epi32(_mm512_add_epi32(W[0][i],W[1][i+s]),_mm512_add_epi32(W[2][i+2*s],W[3][i+3*s])),W[4][i+4*s]);
   I h=hit(HE,_mm512_and_si512(k,lo));__mmask16 m=_mm512_test_epi32_mask(h,h);
   if(__builtin_expect(m,0)){I w=_mm512_mask_i32gather_epi32(_mm512_setzero_si512(),m,_mm512_srli_epi32(k,5),K5e,4);ce=_mm512_add_epi32(ce,_mm512_and_si512(_mm512_srlv_epi32(w,_mm512_and_si512(k,t31)),o1));}}
  if(_mm512_cmpge_epi32_mask(ce,_mm512_set1_epi32(6)))return 1;}
 return 0;}
int main(int c,char**v){ int tick=c>4; // file from to [tick]
 const int P5=37*37*37*37*37; K5=aligned_alloc(64,P5/8+128);K5e=aligned_alloc(64,P5/8+128);memset(K5,0,P5/8+128);memset(K5e,0,P5/8+128);
 T=calloc(40000,4);Tw=calloc(40000,4);Dg=calloc(10000000/32+8,4);
 static int se[70000],le[70000],ti[70000];int n=0;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,ti+n)==3)n++;
 for(int i=0;i<n;i++){SET(T,ti[i]);for(int d=-1;d<2;d++)if(ti[i]+d>=0&&ti[i]+d<1000000)SET(Tw,ti[i]+d);}
 // orders: digits first / letters first, extra file at any of 37 places
 for(int first=0;first<2;first++)for(int at=0;at<37;at++){int m[37];for(int x=0;x<37;x++){if(x==26){m[x]=at;continue;}int y=x>26?x-1:x; if(first)y=y<10?y+26:y-10; m[x]=y+(y>=at);}
  for(int i=0;i+5<=n;i++){int k=0,ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+m[le[i+j]];big+=le[i+j]>9;}if(ok&&big){SET(K5,k);if(!first&&at==26){SET(K5e,k);u32 z=(u32)k&0xFFFFF;SET(HE,z);}}}}
 for(int i=0;i+7<=n;i++){int k=0,ok=1;for(int j=0;j<7;j++){if(se[i+j]!=17||le[i+j]>9){ok=0;break;}k=k*10+le[i+j];}if(ok)SET(Dg,k);}
 long a=0,b=0,e=0;for(int i=0;i<P5/32+1;i++){a+=__builtin_popcount(K5[i]);e+=__builtin_popcount(K5e[i]);}for(int i=0;i<31250;i++)b+=__builtin_popcount(Tw[i]);
 fprintf(stderr,"%d videos; 5-runs %ld (EL order %ld) of %d; titles+-1 %.3f\n",n,a,e,P5,b/1e6);
 u64 lo=strtoull(v[2],0,0)/16*16,hi_=strtoull(v[3],0,0);
 double pL=(double)a/P5,pE=(double)e/P5,pT=b/1e6; // per-test thresholds at p<1e-13
 int thL[S+1],thE[S+1],thT,thG;for(int s=1;s<=S;s++){int m=(D-4*s),h=0;while(tail(h,m,pL/s)>1e-12&&0)h++; h=0;while(tail(h,m,pL)>1e-12)h++;thL[s]=h;h=0;while(tail(h,m,pE)>1e-12)h++;thE[s]=h;}
 thT=0;while(tail(thT,D,pT)>1e-12)thT++;thG=0;while(tail(thG,D,5400./1e7)>1e-12)thG++;
 // letters: all D-4s starts at step s (covers each phase); 
 fprintf(stderr,"marks: letters");for(int s=1;s<=S;s++)fprintf(stderr," s%d:%d/%d",s,thL[s],thE[s]);fprintf(stderr," titles %d digits %d\n",thT,thG);
 int bL[S+1]={0},bE[S+1]={0},bT=0,bG=0;double t0_=now();long full=0;int fT=0;while(tail(fT,F,pT)>1e-4)fT++;
 #pragma omp parallel for schedule(dynamic,4096) reduction(max:bL[:S+1],bE[:S+1],bT,bG)
 for(u64 q=lo/16;q<(hi_+15)/16;q++){VS r[D];V sd;for(int i=0;i<16;i++)sd[i]=tick?(u32)((q*16+i)*125/8):(u32)(q*16+i);
  if(!pass(sd,fT))continue;
  #pragma omp atomic
  full++;
  gen(sd,r,D);
  I L[D],ct=_mm512_setzero_si512(),cg=ct;
  I G[D];
  for(int i=0;i<D;i++){V u=(V)r[i]<<1;L[i]=(I)hi(u,37);G[i]=(I)hi(u,10);ct=_mm512_add_epi32(ct,hit(Tw,(I)hi(u,1000000)));}
  V x=(V)ct;for(int l=0;l<16;l++){if((int)x[l]>bT)bT=x[l];if((int)x[l]>=thT)
   #pragma omp critical
   {printf("TITLES seed %u: %u\n",sd[l],x[l]);fflush(stdout);}}
  const I c37=_mm512_set1_epi32(37),c10=_mm512_set1_epi32(10);
  for(int s=1;s<=S;s++){I cl=_mm512_setzero_si512(),ce=cl;for(int i=0;i+4*s<D;i++){I k=L[i];for(int j=1;j<5;j++)k=_mm512_add_epi32(_mm512_mullo_epi32(k,c37),L[i+j*s]);cl=_mm512_add_epi32(cl,hit(K5,k));ce=_mm512_add_epi32(ce,hit(K5e,k));}
   {V y=(V)ce;for(int l=0;l<16;l++){if((int)y[l]>bE[s])bE[s]=y[l];if((int)y[l]>=thE[s])
    #pragma omp critical
    {printf("LETTERS(EL order) seed %u step %d: %u\n",sd[l],s,y[l]);fflush(stdout);}}}
   x=(V)cl;for(int l=0;l<16;l++){if((int)x[l]>bL[s])bL[s]=x[l];if((int)x[l]>=thL[s])
    #pragma omp critical
    {printf("LETTERS seed %u step %d: %u\n",sd[l],s,x[l]);fflush(stdout);}}}
  for(int s=1;s<=S;s++){I cl=_mm512_setzero_si512();for(int i=0;i+6*s<D;i++){I k=G[i];for(int j=1;j<7;j++)k=_mm512_add_epi32(_mm512_mullo_epi32(k,c10),G[i+j*s]);cl=_mm512_add_epi32(cl,hit(Dg,k));}
   x=(V)cl;for(int l=0;l<16;l++){if((int)x[l]>bG)bG=x[l];if((int)x[l]>=thG)
    #pragma omp critical
    {printf("DIGITS seed %u step %d: %u\n",sd[l],s,x[l]);fflush(stdout);}}}
 }
 printf("# seeds %llu..%llu, %.0f s. highest: titles %d; digits %d; letters",(unsigned long long)lo,(unsigned long long)hi_,now()-t0_,bT,bG);for(int s=1;s<=S;s++)printf(" s%d:%d",s,bL[s]);printf("; EL order");for(int s=1;s<=S;s++)printf(" s%d:%d",s,bE[s]);printf("; %.2f%% to stage 2\n",1600.*full/(hi_-lo+1));}
