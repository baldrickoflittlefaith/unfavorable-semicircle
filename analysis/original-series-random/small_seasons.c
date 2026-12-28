// every .NET seed: first D draws as titles (Next(1e6) exact, ±1 for Next(1,1e6); and Next()%1e6), counted per small season
#include "common.h"
#include <immintrin.h>
#include <omp.h>
#define D 128
typedef __m512i I; typedef u32 V __attribute__((vector_size(64))); typedef i32 VS __attribute__((vector_size(64)));
#define ALL(c) ((V){0}+(u32)(c))
static inline V hi(V x,u32 c){I a=(I)x,m=_mm512_set1_epi32(c);I e=_mm512_mul_epu32(a,m),o=_mm512_mul_epu32(_mm512_srli_epi64(a,32),m);return (V)_mm512_mask_blend_epi32(0xAAAA,_mm512_srli_epi64(e,32),o);}
static inline V mod1m(V x){V q=hi(x,1125899907u)>>18;return x-q*1000000u;}
static void gen(V seed,VS*o,int n){const VS MB=(VS)ALL(2147483647u);VS a[56];VS s=(VS)seed;VS mj=161803398-s,mk=(VS)ALL(1);a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;mk+=(mk<0)&MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];a[i]+=(a[i]<0)&MB;}
 int i=0,p=21;for(int t=0;t<n;t++){if(++i>=56)i=1;if(++p>=56)p=1;VS r=a[i]-a[p];r+=(VS)(r==MB);r+=(r<0)&MB;a[i]=r;o[t]=r;}}
static u32 W[1000001]; // bit s: title (±1) of season s
static int need[32]={0};
int main(int c,char**v){int s,l,t,n[32]={0};FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",&s,&l,&t)==3){if(s<18)continue;n[s]++;for(int d=-1;d<=1;d++)if(t+d>=0&&t+d<1000000)W[t+d]|=1u<<s;}
 for(s=18;s<26;s++){double p=n[s]*3e-6*D;int h=1;double q;do{h++;q=exp(lgamma(D+1)-lgamma(h+1)-lgamma(D-h+1)+h*log(n[s]*3e-6)+(D-h)*log1p(-n[s]*3e-6));}while(q*4.3e9>0.01);need[s]=h;fprintf(stderr,"season %d: %d titles, mark %d of %d draws (mean %.3f)\n",s,n[s],h,D,p);}
 u64 lo=strtoull(v[2],0,0),hi_=strtoull(v[3],0,0);int best[2][32]={{0}};
 #pragma omp parallel for schedule(dynamic,1024)
 for(u64 q=lo/16;q<hi_/16;q++){V sd;for(int i=0;i<16;i++)sd[i]=q*16+i;VS r[D];gen(sd,r,D);u32 cnt[2][16][26];memset(cnt,0,sizeof cnt);
  for(int i=0;i<D;i++){V a=hi((V)r[i]<<1,1000000),b=mod1m((V)r[i]);for(int z=0;z<16;z++){u32 x=W[a[z]],y=W[b[z]];if(x|y)for(s=18;s<26;s++){cnt[0][z][s]+=x>>s&1;cnt[1][z][s]+=y>>s&1;}}}
  for(int m=0;m<2;m++)for(int z=0;z<16;z++)for(s=18;s<26;s++){if((int)cnt[m][z][s]>best[m][s]){
   #pragma omp critical
   if((int)cnt[m][z][s]>best[m][s])best[m][s]=cnt[m][z][s];}
   if((int)cnt[m][z][s]>=need[s]&&n[s])
   #pragma omp critical
   {printf("HIT seed %u season %d %s: %u of %d titles in first %d draws\n",sd[z],s,m?"Next()%1e6":"Next(1e6)",cnt[m][z][s],n[s],D);fflush(stdout);}}}
 printf("# seeds %llu..%llu best per season (Next(1e6) / Next()%%1e6):",(unsigned long long)lo,(unsigned long long)hi_);for(s=18;s<26;s++)printf(" s%d %d/%d",s,best[0][s],best[1][s]);puts("");}
