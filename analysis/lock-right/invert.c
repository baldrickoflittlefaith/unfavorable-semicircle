/* GSM 06.10 frame decoder from rest, and a search for the frame that makes a given held pattern (H of CHECKS.txt).  gcc -O3 -march=native -ffast-math -shared -fPIC -o invert.so invert.c -lm */
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef int16_t w; typedef int32_t l;
static inline w sat(l x){return x>32767?32767:x<-32768?-32768:x;}
static inline w mr(w a,w b){return (a==-32768&&b==-32768)?32767:(w)(((l)a*b+16384)>>15);}
static const w FAC[8]={18431,20479,22527,24575,26623,28671,30719,32767},QLB[4]={3277,11469,21299,32767};
static const w LB[8]={0,0,2048,-2560,94,-1792,-341,-1144},MIC[8]={-32,-32,-16,-16,-8,-8,-4,-4},INVA[8]={13107,13107,13107,13107,19223,17476,31454,29708};
/* p: 8 LARc, then 4 times (Nc,bc,Mc,xmaxc,13 x xMc) = 76 numbers */
const int BITS[17]={7,2,2,6,3,3,3,3,3,3,3,3,3,3,3,3,3}; const int LBITS[8]={6,6,5,5,4,4,3,3};
void decode(const int*p,w*s){
  w LAR[8],dp[280]; memset(dp,0,sizeof dp); w v[9]={0},msr=0; l nrp=40;
  for(int i=0;i<8;i++){ w t=sat((l)p[i]+MIC[i]); t=(w)(t*1024); t=sat((l)t-(w)(LB[i]*2)); t=mr(INVA[i],t); LAR[i]=sat((l)t+t);}
  for(int j=0;j<4;j++){ const int*q=p+8+17*j; w e[40]={0}; l ex=0,ma=0; if(q[3]>15)ex=(q[3]>>3)-1; ma=q[3]-(ex<<3);
    if(ma==0){ex=-4;ma=7;}else{while(ma<=7){ma=ma<<1|1;ex--;}ma-=8;}
    w f=FAC[ma]; int sh=6-ex; l rnd=sh>0?(1<<(sh-1)):0;
    for(int i=0;i<13;i++){ w t=(w)((q[4+i]*2-7)*4096); t=mr(f,t); t=sat((l)t+rnd); t=sh>=0?t>>sh:sat((l)t<<-sh); e[q[2]+3*i]=t; }
    l N=q[0]<40||q[0]>120?nrp:q[0]; nrp=N; w b=QLB[q[1]]; w*d=dp+120+40*j; for(int k=0;k<40;k++) d[k]=sat((l)e[k]+mr(b,d[k-N])); }
  static const int st[5]={0,13,27,40,160};
  for(int z=0;z<4;z++){ w rp[8]; for(int i=0;i<8;i++){ l L=LAR[i],t= z==0?L>>2: z==1?L>>1: z==2?(L>>1)+(L>>2):L;
      l a=t<0?(t==-32768?32767:-t):t; a=a<11059?a<<1:a<20070?a+11059:sat((a>>2)+26112); rp[i]=t<0?-a:a; }
    for(int k=st[z];k<st[z+1];k++){ w sri=dp[120+k]; for(int i=8;i--;){ sri=sat((l)sri-mr(rp[i],v[i])); v[i+1]=sat((l)v[i]+mr(rp[i],sri)); } v[0]=sri;
      msr=sat((l)sri+mr(msr,28180)); s[k]=(w)(sat((l)msr+msr)&0xFFF8); } }
}
/* M: 160 x 2K, already holds the direction, the slow filter and the block's start; T: 2K numbers wanted */
static double err(const int*p,const float*M,const float*T,int K2){ w s[160]; decode(p,s); float a[256]; for(int j=0;j<K2;j++)a[j]=-T[j]; for(int i=0;i<160;i++){ float g=s[i]/32768.f; if(s[i]) for(int j=0;j<K2;j++)a[j]+=g*M[i*K2+j]; } double e=0; for(int j=0;j<K2;j++)e+=(double)a[j]*a[j]; return e; }
static uint64_t R; static inline uint32_t rn(){R^=R<<13;R^=R>>7;R^=R<<17;return R>>20;} static inline double ru(){return (rn()&0xFFFFFF)/16777216.0;}
double search(int*best,const float*M,const float*T,int K2,long n,double t0,double t1,uint64_t seed){
  R=seed*0x9E3779B97F4A7C15ull+1; int p[76],mx[76]; for(int i=0;i<76;i++){ mx[i]=1<<(i<8?LBITS[i]:BITS[(i-8)%17]); p[i]=rn()%mx[i]; }
  for(int j=0;j<4;j++) p[8+17*j+3]=rn()%40; double e=err(p,M,T,K2),be=e; memcpy(best,p,sizeof p);
  for(long k=0;k<n;k++){ double t=t0*pow(t1/t0,(double)k/n); int q[76]; memcpy(q,p,sizeof q); int m=1+(rn()%3==0)+(rn()%6==0);
    while(m--){ int i=rn()%4==0?rn()%8:rn()%5==0?8+17*(rn()%4)+rn()%4:8+rn()%68; if(rn()&1) q[i]=rn()%mx[i]; else { q[i]+=(rn()&1)?1:-1; if(q[i]<0)q[i]=0; if(q[i]>=mx[i])q[i]=mx[i]-1; } }
    double f=err(q,M,T,K2); if(f<e||ru()<exp((e-f)/t)){ e=f; memcpy(p,q,sizeof p); if(e<be){be=e;memcpy(best,p,sizeof p);} } }
  return be; }
