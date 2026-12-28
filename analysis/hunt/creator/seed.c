// time-seeded generators. (1) one seed per run: outputs 0..399 of each second in +-3 days vs next titles; (2) new process per video: first..5th output of seed = t_i + d
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static uint32_t mt[624];
static void ig(uint32_t s){mt[0]=s;for(int i=1;i<624;i++)mt[i]=1812433253U*(mt[i-1]^(mt[i-1]>>30))+i;}
static void py(uint32_t s){static uint32_t base[624];static int in=0;if(!in){ig(19650218U);memcpy(base,mt,sizeof mt);in=1;}memcpy(mt,base,sizeof mt);int i=1;
 for(int k=624;k;k--){mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1664525U))+s;if(++i>=624){mt[0]=mt[623];i=1;}}
 for(int k=623;k;k--){mt[i]=(mt[i]^((mt[i-1]^(mt[i-1]>>30))*1566083941U))-i;if(++i>=624){mt[0]=mt[623];i=1;}}mt[0]=0x80000000U;}
static void gen(uint32_t*o,int n){uint32_t w[1100];memcpy(w,mt,sizeof mt);for(int k=0;k<n;k++){uint32_t y=(w[k]&0x80000000U)|(w[k+1]&0x7fffffffU);w[k+624]=w[k+397]^(y>>1)^((y&1)?0x9908b0dfU:0);y=w[k+624];y^=y>>11;y^=(y<<7)&0x9d2c5680U;y^=(y<<15)&0xefc60000U;y^=y>>18;o[k]=y;}}
#define NF 9
static const char*nm[NF]={"py2/numpy-py random()*1e6","py3 randbits20","mt %1e6","mt>>1 %1e6 (php)","mt/2^32*1e6","php scaled 0..999999","glibc %1e6","msvc 15bit pair","glibc scaled"};
#define Q 60
static int out[NF][Q];static int cnt[NF];
static void all(uint32_t s){uint32_t o[2*Q+2];memset(cnt,0,sizeof cnt);
 py(s);gen(o,2*Q);for(int i=0;i<Q;i++){double r=((o[2*i]>>5)*67108864.0+(o[2*i+1]>>6))/9007199254740992.0;out[0][cnt[0]++]=(int)(r*1000000);}
 for(int i=0;i<2*Q&&cnt[1]<Q;i++){int v=o[i]>>12;if(v<1000000)out[1][cnt[1]++]=v;}
 ig(s);gen(o,Q);for(int i=0;i<Q;i++){out[2][i]=o[i]%1000000;out[3][i]=(o[i]>>1)%1000000;out[4][i]=(int)(o[i]/4294967296.0*1000000);out[5][i]=(int)((o[i]>>1)/2147483648.0*1000000);}cnt[2]=cnt[3]=cnt[4]=cnt[5]=Q;
 int32_t r[34+310+Q];r[0]=s?s:1;for(int i=1;i<31;i++){r[i]=(16807LL*r[i-1])%2147483647;if(r[i]<0)r[i]+=2147483647;}for(int i=31;i<34;i++)r[i]=r[i-31];for(int i=34;i<344+Q;i++)r[i]=(uint32_t)r[i-31]+(uint32_t)r[i-3];
 for(int i=0;i<Q;i++){uint32_t v=(uint32_t)r[344+i]>>1;out[6][i]=v%1000000;out[8][i]=(int)(v/2147483648.0*1000000);}cnt[6]=cnt[8]=Q;
 uint32_t h=s;for(int i=0;i<Q;i++){h=h*214013+2531011;int a=(h>>16)&0x7fff;h=h*214013+2531011;int b=(h>>16)&0x7fff;out[7][i]=(a*32768+b)%1000000;}cnt[7]=Q;}
static long t[60000];static int T[60000],S[60000];
int main(int c,char**v){int n=0,ch;FILE*f=fopen("tt.txt","r");while(fscanf(f,"%ld %d %d %d",&t[n],&T[n],&ch,&S[n])==4)n++;
 // (1)
 static uint8_t nb[1000000];long runs=0;int best=0;
 for(int i=0;i<n;i++){if(i&&S[i]==S[i-1])continue;memset(nb,0,sizeof nb);int e=0;for(int j=i;j<n&&j<i+60&&S[j]==S[i];j++,e++)nb[T[j]]=1;if(e<5)continue;
  for(long d=-86400*2;d<=3600;d++){all((uint32_t)(t[i]+d));runs++;for(int q=0;q<NF;q++){int h=0;for(int k=0;k<cnt[q];k++)h+=nb[out[q][k]];if(h>best)best=h;if(h>=3)printf("RUN season %d d %ld %s hits %d\n",S[i],d,nm[q],h);}}}
 printf("run-seed tries %ld x %d, best hits %d of 60 (3 expected by chance ~%.2g times)\n",runs,NF,best,runs*NF*34220.*(60e-6*60e-6*60e-6));
 // (2) sample 2000 videos, offsets -7200..600
 int D=7801;static int H[NF][7801];for(int i=1500;i<n;i+=40){for(int d=0;d<D;d++){all((uint32_t)(t[i]-7200+d));for(int q=0;q<NF;q++)for(int k=0;k<3;k++)H[q][d]+=out[q][k]==T[i];}}
 for(int q=0;q<NF;q++){int m=0,a=0,tot=0;for(int d=0;d<D;d++){tot+=H[q][d];if(H[q][d]>m){m=H[q][d];a=d;}}printf("per-video %s max %d at %d, total %d expect %.1f\n",nm[q],m,a-7200,tot,1170.*D*3e-6);}
}
