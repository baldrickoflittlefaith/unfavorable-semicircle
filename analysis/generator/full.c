// full small-seed-space search, AVX-512, 16 seeds per vector.
// usage: full titles.txt test | full titles.txt FAMILY SECONDS [START_SEED, multiple of 2^22]   (glibc dotnet mt mtarray phplegacy)
#include "common.h"
#include "gens.h"
#include <immintrin.h>
#include <omp.h>
#define K 64
typedef u32 V __attribute__((vector_size(64)));
typedef i32 VS __attribute__((vector_size(64)));
#define ALL(c) ((V){0}+(u32)(c))
static u32 bm[2][32768];static double P[2];
static inline V hi(V x,u32 c){__m512i a=(__m512i)x,m=_mm512_set1_epi32(c);__m512i e=_mm512_mul_epu32(a,m),o=_mm512_mul_epu32(_mm512_srli_epi64(a,32),m);return (V)_mm512_mask_blend_epi32(0xAAAA,_mm512_srli_epi64(e,32),o);}
static inline V mod1m(V x){V q=hi(x,1125899907u)>>18;return x-q*1000000u;} /* ceil(2^50/1e6); checked in test */
/* mappings */
static void g_glibc(V s,V o[][K]){V r[344+K];s=(V)_mm512_mask_blend_epi32(_mm512_cmpeq_epi32_mask((__m512i)s,_mm512_setzero_si512()),(__m512i)s,_mm512_set1_epi32(1));
 const V M=ALL(2147483647u);r[0]=s;V neg=s>=ALL(0x80000000u);V x=(neg&(s-2u))|(~neg&s);x-=(x>=M)&M;
 for(int i=1;i<31;i++){__m512i a=(__m512i)x,c=_mm512_set1_epi32(16807),lo=_mm512_set1_epi64(2147483647);
  __m512i e=_mm512_mul_epu32(a,c),od=_mm512_mul_epu32(_mm512_srli_epi64(a,32),c);
  e=_mm512_add_epi64(_mm512_and_si512(e,lo),_mm512_srli_epi64(e,31));od=_mm512_add_epi64(_mm512_and_si512(od,lo),_mm512_srli_epi64(od,31));
  x=(V)_mm512_mask_blend_epi32(0xAAAA,e,_mm512_slli_epi64(od,32));x-=(x>=M)&M;r[i]=x;}
 for(int i=31;i<34;i++)r[i]=r[i-31];for(int i=34;i<344+K;i++)r[i]=r[i-31]+r[i-3];
 for(int i=0;i<K;i++){V v=r[344+i]>>1;o[0][i]=mod1m(v);o[1][i]=hi(v<<1,1000000);}}
static void g_dotnet(V seed,V o[][K]){const VS MB=(VS)ALL(2147483647u);VS a[56];VS s=(VS)seed;VS sub=(s^(s>>31))-(s>>31);sub+=(sub<0);VS mj=161803398-sub,mk=(VS)ALL(1);a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;mk+=(mk<0)&MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];a[i]+=(a[i]<0)&MB;}
 int i=0,p=21;for(int n=0;n<K;n++){if(++i>=56)i=1;if(++p>=56)p=1;VS r=a[i]-a[p];r+=(VS)(r==MB);r+=(r<0)&MB;a[i]=r;o[0][n]=hi((V)r<<1,1000000);o[1][n]=mod1m((V)r);}}
static inline V temper(V y){y^=y>>11;y^=(y<<7)&0x9d2c5680u;y^=(y<<15)&0xefc60000u;y^=y>>18;return y;}
static inline V tw(V u,V v,V m,V bit){V y=(u&0x80000000u)|(v&0x7fffffffu);return m^(y>>1)^((-(bit&1u))&0x9908b0dfu);}
static void genr(V s,V*st,int n){st[0]=s;V x=s;for(int i=1;i<n;i++){x=(x^(x>>30))*1812433253u+(u32)i;st[i]=x;}}
static void g_mt(V s,V o[][K]){V st[398+K];genr(s,st,398+K);for(int i=0;i<K;i++){V y=temper(tw(st[i],st[i+1],st[i+397],st[i+1]));o[0][i]=mod1m(y);o[1][i]=mod1m(y>>1);o[2][i]=hi(y,1000000);o[3][i]=y&0xfffffu;}}
static void g_php(V s,V o[][K]){V st[398+K];genr(s,st,398+K);for(int i=0;i<K;i++){V y=temper(tw(st[i],st[i+1],st[i+397],st[i]))>>1;o[0][i]=hi(y<<1,1000000);o[1][i]=mod1m(y);}}
static u32 base[624];
static void g_mta(V key,V o[][K]){V s[624];for(int i=0;i<624;i++)s[i]=ALL(base[i]);
 V p=s[0];for(int i=1;i<624;i++){p=(s[i]^((p^(p>>30))*1664525u))+key;s[i]=p;}
 /* wrap: s[0]=s[623], redo i=1 */ s[0]=p;s[1]=(s[1]^((p^(p>>30))*1664525u))+key;p=s[1];
 for(int i=2;i<624;i++){p=(s[i]^((p^(p>>30))*1566083941u))-(u32)i;s[i]=p;}
 s[0]=p;s[1]=(s[1]^((p^(p>>30))*1566083941u))-1u;s[0]=ALL(0x80000000u);
 for(int i=0;i<K;i++){V y=temper(tw(s[i],s[i+1],s[i+397],s[i+1]));o[0][i]=y>>12;o[1][i]=y&0xfffffu;o[2][i]=hi(y,1000000);}}
typedef void (*Gen)(V,V[][K]);
static struct{const char*n;Gen g;int nm;const char*m[4];u64 space;int rej[4];} G[]={
 {"glibc",g_glibc,2,{"rand%1e6","rand scaled"},1ull<<32},
 {"dotnet",g_dotnet,2,{"Next(1000000)","Next()%1e6"},1ull<<31},
 {"mt",g_mt,4,{"%1e6",">>1 %1e6","scaled32","masked20"},1ull<<32,{0,0,0,1}},
 {"mtarray",g_mta,3,{"py randint","ruby masked","scaled32"},1ull<<32,{1,1,0}},
 {"phplegacy",g_php,2,{"mt_rand scaled","mt_rand %1e6"},1ull<<32}};
static void test(void){
 for(int t=0;t<3000;t++){u32 s0=t<8?(u32[]){0,1,2147483646u,2147483647u,2147483648u,2147483649u,4294967295u,4294967294u}[t]:(u32)t*2654435761u;V s;for(int i=0;i<16;i++)s[i]=s0+i*(t<8?0:1000003u);
  static V o[4][K];
  g_glibc(s,o);for(int l=0;l<16;l++){u32 r[K];gl_fill(s[l],r,K);for(int i=0;i<K;i++)if(o[0][i][l]!=r[i]%1000000||o[1][i][l]!=(u32)(((u64)r[i]*1000000)>>31)){printf("glibc FAIL %u\n",s[l]);exit(1);}}
  g_dotnet(s,o);for(int l=0;l<16;l++){NET g;net_seed(&g,(i32)s[l]);for(int i=0;i<K;i++){i32 r=net_next(&g);if(o[1][i][l]!=(u32)r%1000000){printf("net FAIL %u\n",s[l]);exit(1);}}}
  g_mt(s,o);for(int l=0;l<16;l++){MT m;mt_genrand(&m,s[l]);for(int i=0;i<K;i++){u32 y=mt_next(&m);if(o[0][i][l]!=y%1000000||o[1][i][l]!=(y>>1)%1000000){printf("mt FAIL %u\n",s[l]);exit(1);}}}
  g_php(s,o);for(int l=0;l<16;l++){MT m;mt_genrand(&m,s[l]);m.php=1;for(int i=0;i<K;i++){u32 y=mt_next(&m)>>1;if(o[1][i][l]!=y%1000000){printf("php FAIL %u\n",s[l]);exit(1);}}}
  g_mta(s,o);for(int l=0;l<16;l++){MT m;u32 k=s[l];mt_array(&m,&k,1);for(int i=0;i<K;i++){u32 y=mt_next(&m);if(o[0][i][l]!=y>>12){printf("mta FAIL %u\n",k);exit(1);}}}
 }
 for(u64 x=0;x<(1ull<<32);x+=1000000){for(long d=-1;d<2;d++){u32 y=x+d;if(mod1m(ALL(y))[0]!=y%1000000){printf("mod FAIL %u\n",y);exit(1);}}}
 puts("vector = scalar for all five families (48000 seeds)");}
int main(int argc_,char**av){load(av[1]);
 int u=0,u16=0;for(int v=0;v<1000000;v++){if(mask[v]){bm[0][v>>5]|=1u<<(v&31);u++;}if(mask[v]>>16&1){bm[1][v>>5]|=1u<<(v&31);u16++;}}P[0]=u/1e6;P[1]=u16/1e6;
 {MT b;mt_genrand(&b,19650218u);memcpy(base,b.s,sizeof base);}
 if(!strcmp(av[2],"test")){test();return 0;}
 int f=-1;for(int i=0;i<5;i++)if(!strcmp(G[i].n,av[2]))f=i;double lim=atof(av[3]),T=now();
 int M=G[f].nm;static u64 H[4][2][K+1];static int bh[4][2];static u32 bs[4][2];u64 start=argc_>4?strtoull(av[4],0,10):0,done=start,CH=1<<22;
 while(done<G[f].space&&now()-T<lim){
  #pragma omp parallel
  {static __thread V o[4][K];u64 h[4][2][K+1];int lb[4][2]={0};u32 ls[4][2];memset(h,0,sizeof h);
   #pragma omp for schedule(dynamic,256)
   for(u64 b=0;b<CH/16;b++){V s;for(int i=0;i<16;i++)s[i]=(u32)(done+b*16+i);G[f].g(s,o);
    for(int j=0;j<M;j++){__m512i c0=_mm512_setzero_si512(),c1=c0,one=_mm512_set1_epi32(1);
     for(int i=0;i<K;i++){__m512i v=(__m512i)o[j][i],w=_mm512_srli_epi32(v,5),sh=_mm512_and_si512(v,_mm512_set1_epi32(31));
      c0=_mm512_add_epi32(c0,_mm512_and_si512(_mm512_srlv_epi32(_mm512_i32gather_epi32(w,bm[0],4),sh),one));
      c1=_mm512_add_epi32(c1,_mm512_and_si512(_mm512_srlv_epi32(_mm512_i32gather_epi32(w,bm[1],4),sh),one));}
     V a=(V)c0,d=(V)c1;for(int l=0;l<16;l++){int x=a[l],y=d[l];h[j][0][x]++;h[j][1][y]++;if(x>lb[j][0]){lb[j][0]=x;ls[j][0]=s[l];}if(y>lb[j][1]){lb[j][1]=y;ls[j][1]=s[l];}}}}
   #pragma omp critical
   for(int j=0;j<M;j++)for(int t=0;t<2;t++){for(int x=0;x<=K;x++)H[j][t][x]+=h[j][t][x];if(lb[j][t]>bh[j][t]){bh[j][t]=lb[j][t];bs[j][t]=ls[j][t];}}}
  done+=CH;}
 printf("# %s seeds %llu..%llu of %llu (%.1f%%) in %.0f s, K=%d\n",G[f].n,(unsigned long long)start,(unsigned long long)done-1,(unsigned long long)G[f].space,100.*(done-start)/G[f].space,now()-T,K);
 for(int j=0;j<M;j++)for(int t=0;t<2;t++){double p=P[t];if(G[f].rej[j])p=p*1e6/1048576;int h=bh[j][t];
  printf("%s | %s | vs %s | best %d/%d (mean %.2f) seed %u | expected >=best: %.3g | seeds >=best-2: %llu vs %.3g expected\n",G[f].n,G[f].m[j],t?"season16":"all titles",h,K,K*p,bs[j][t],(done-start)*tail(h,K,p),
   (unsigned long long)(H[j][t][h]+H[j][t][h-1]+H[j][t][h-2]),(done-start)*tail(h-2,K,p));}}
