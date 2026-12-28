/* Exact GSM 06.10 frame decoder for 32 candidate frames at a time, and a staged annealing search over the 76 numbers of a frame.
   g++ -O3 -march=native -ffast-math -shared -fPIC -o solve.so solve.cpp      (needs AVX-512BW) */
#include <immintrin.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <vector>
#include <algorithm>
typedef int16_t w; typedef int32_t l; typedef __m512i V;
static inline w sat(l x){return x>32767?32767:x<-32768?-32768:x;}
static inline w mr(w a,w b){return (w)(((l)a*b+16384)>>15);}
static const w FAC[8]={18431,20479,22527,24575,26623,28671,30719,32767},QLB[4]={3277,11469,21299,32767};
static const w LB[8]={0,0,2048,-2560,94,-1792,-341,-1144},MIC[8]={-32,-32,-16,-16,-8,-8,-4,-4},INVA[8]={13107,13107,13107,13107,19223,17476,31454,29708};
static const int BITS[17]={7,2,2,6,3,3,3,3,3,3,3,3,3,3,3,3,3}, LBITS[8]={6,6,5,5,4,4,3,3};
static w LT[8][64], ET[64][8]; static int MX[76]; static bool ready=false;
static void init(){ if(ready)return; ready=true; for(int i=0;i<76;i++)MX[i]=1<<(i<8?LBITS[i]:BITS[(i-8)%17]);
  for(int i=0;i<8;i++)for(int c=0;c<MX[i];c++){ w t=sat((l)c+MIC[i]); t=(w)(t*1024); t=sat((l)t-(w)(LB[i]*2)); t=mr(INVA[i],t); LT[i][c]=sat((l)t+t);}
  for(int x=0;x<64;x++){ l ex=0,ma=0; if(x>15)ex=(x>>3)-1; ma=x-(ex<<3); if(ma==0){ex=-4;ma=7;}else{while(ma<=7){ma=ma<<1|1;ex--;}ma-=8;}
    w f=FAC[ma]; int sh=6-ex; l rnd=sh>0?(1<<(sh-1)):0; for(int m=0;m<8;m++){ w t=(w)((m*2-7)*4096); t=mr(f,t); t=sat((l)t+rnd); t=sh>=0?t>>sh:sat((l)t<<-sh); ET[x][m]=t; } } }
/* state of one decoder: 120 old excitation values, 8 old LARs, 8 filter memories, de-emphasis memory, old lag */
struct St{ w h[120], lar[8], v[9], msr, nrp; };
struct alignas(64) P32{ w p[76][32]; }; struct alignas(64) S32{ w h[120][32], lar[8][32], v[9][32], msr[32], nrp[32]; }; struct alignas(64) O32{ w s[160][32], m[160][32], d[160][32]; };
/* opt: 0 true decoder; 1 lag off; 2 no de-emphasis; 3 pulses on a grid of every 3rd place that starts one place late in blocks 2 and 4 (not GSM) */
static int opt=0;
static void dec(const P32&P,const S32&S,O32&O,int nsub,S32*E){
  alignas(64) static thread_local w d[280][32]; memcpy(d,S.h,sizeof S.h); alignas(64) w L[8][32]; w nr[32]; memcpy(nr,S.nrp,64);
  for(int i=0;i<8;i++)for(int c=0;c<32;c++)L[i][c]=LT[i][P.p[i][c]];
  for(int j=0;j<nsub;j++){ const w(*q)[32]=P.p+8+17*j; w(*D)[32]=d+120+40*j; memset(D,0,40*64); int g3=(opt==3&&(j&1));
    for(int i=0;i<13;i++)for(int c=0;c<32;c++){ int pos=q[2][c]+3*i; if(g3)pos=(pos*7+5)%40; D[pos][c]=ET[q[3][c]][q[4+i][c]]; }
    alignas(64) w b[32]; int N[32]; for(int c=0;c<32;c++){ int n=q[0][c]; N[c]=(n<40||n>120)?nr[c]:n; nr[c]=N[c]; b[c]=opt==1?0:QLB[q[1][c]]; } V B=_mm512_load_si512(b);
    for(int k=0;k<40;k++){ alignas(64) w t[32]; const w*base=&D[k][0]; for(int c=0;c<32;c++)t[c]=base[c-32*N[c]]; V x=_mm512_mulhrs_epi16(B,_mm512_load_si512(t)); _mm512_store_si512(D[k],_mm512_adds_epi16(x,_mm512_load_si512(D[k]))); } }
  static const int st[5]={0,13,27,40,160}; V v[9]; for(int i=0;i<9;i++)v[i]=_mm512_load_si512(S.v[i]); V m=_mm512_load_si512(S.msr); const V DE=_mm512_set1_epi16(opt==2?0:28180),MK=_mm512_set1_epi16((short)0xFFF8),z0=_mm512_setzero_si512();
  int end=40*nsub;
  for(int z=0;z<4;z++){ V r[8]; for(int i=0;i<8;i++){ V a=_mm512_load_si512(S.lar[i]),b=_mm512_load_si512(L[i]),t; 
      if(z==0)t=_mm512_adds_epi16(_mm512_adds_epi16(_mm512_srai_epi16(a,2),_mm512_srai_epi16(b,2)),_mm512_srai_epi16(a,1)); else if(z==1)t=_mm512_adds_epi16(_mm512_srai_epi16(a,1),_mm512_srai_epi16(b,1));
      else if(z==2)t=_mm512_adds_epi16(_mm512_adds_epi16(_mm512_srai_epi16(a,2),_mm512_srai_epi16(b,2)),_mm512_srai_epi16(b,1)); else t=b;
      __mmask32 neg=_mm512_cmplt_epi16_mask(t,z0); V u=_mm512_min_epu16(_mm512_abs_epi16(t),_mm512_set1_epi16(32767)); V y=_mm512_adds_epi16(_mm512_srai_epi16(u,2),_mm512_set1_epi16(26112));
      y=_mm512_mask_blend_epi16(_mm512_cmplt_epi16_mask(u,_mm512_set1_epi16(20070)),y,_mm512_adds_epi16(u,_mm512_set1_epi16(11059))); y=_mm512_mask_blend_epi16(_mm512_cmplt_epi16_mask(u,_mm512_set1_epi16(11059)),y,_mm512_slli_epi16(u,1)); r[i]=_mm512_mask_sub_epi16(y,neg,z0,y); }
    for(int k=st[z];k<st[z+1]&&k<end;k++){ V s=_mm512_load_si512(d[120+k]); for(int i=8;i--;){ s=_mm512_subs_epi16(s,_mm512_mulhrs_epi16(r[i],v[i])); v[i+1]=_mm512_adds_epi16(v[i],_mm512_mulhrs_epi16(r[i],s)); } v[0]=s;
      m=_mm512_adds_epi16(s,_mm512_mulhrs_epi16(m,DE)); _mm512_store_si512(O.m[k],m); _mm512_store_si512(O.s[k],_mm512_and_si512(_mm512_adds_epi16(m,m),MK)); } }
  memcpy(O.d,d+120,end*64);
  if(E){ memcpy(E->h,d+160,sizeof S.h); memcpy(E->lar,L,sizeof L); for(int i=0;i<9;i++)_mm512_store_si512(E->v[i],v[i]); _mm512_store_si512(E->msr,m); memcpy(E->nrp,nr,64); }
}
static thread_local uint64_t R=88172645463325252ull; static inline uint32_t rn(){R^=R<<13;R^=R>>7;R^=R<<17;return (uint32_t)(R>>20);} static inline double ru(){return (rn()&0xFFFFFF)/16777216.0;}
/* A: rows x n matrix (whitened), b: rows. energy = |A s - b|^2 */
static void energy(const O32&O,const float*A,const float*b,int rows,int n,float*e){ alignas(64) static thread_local float f[160][32]; const __m512 k=_mm512_set1_ps(1/32768.f);
  for(int t=0;t<n;t++){ V s=_mm512_load_si512(O.s[t]); _mm512_store_ps(f[t],_mm512_mul_ps(k,_mm512_cvtepi32_ps(_mm512_cvtepi16_epi32(_mm512_castsi512_si256(s))))); _mm512_store_ps(f[t]+16,_mm512_mul_ps(k,_mm512_cvtepi32_ps(_mm512_cvtepi16_epi32(_mm512_extracti64x4_epi64(s,1))))); }
  __m512 E0=_mm512_setzero_ps(),E1=E0; int r=0; for(;r<rows;r+=4){ __m512 a[8]; int q=std::min(4,rows-r); for(int i=0;i<q;i++)a[2*i]=a[2*i+1]=_mm512_set1_ps(-b[r+i]);
    if(q==4){ const float*A0=A+r*n; for(int t=0;t<n;t++){ __m512 x=_mm512_load_ps(f[t]),y=_mm512_load_ps(f[t]+16); for(int i=0;i<4;i++){ __m512 c=_mm512_set1_ps(A0[i*n+t]); a[2*i]=_mm512_fmadd_ps(c,x,a[2*i]); a[2*i+1]=_mm512_fmadd_ps(c,y,a[2*i+1]); } } }
    else for(int i=0;i<q;i++)for(int t=0;t<n;t++){ __m512 c=_mm512_set1_ps(A[(r+i)*n+t]); a[2*i]=_mm512_fmadd_ps(c,_mm512_load_ps(f[t]),a[2*i]); a[2*i+1]=_mm512_fmadd_ps(c,_mm512_load_ps(f[t]+16),a[2*i+1]); }
    for(int i=0;i<q;i++){ E0=_mm512_fmadd_ps(a[2*i],a[2*i],E0); E1=_mm512_fmadd_ps(a[2*i+1],a[2*i+1],E1); } }
  _mm512_storeu_ps(e,E0); _mm512_storeu_ps(e+16,E1); }
static inline int cl(int x,int m){return x<0?0:x>=m?m-1:x;}
/* one random change of candidate c in the first ns sub-blocks; sub-blocks are chosen mostly among the last (new) one while a stage runs */
static void move(P32&P,int c,int ns,double fresh){
  #define X(i) P.p[i][c]
  int j=ru()<fresh?ns-1:rn()%ns; int o=8+17*j; uint32_t k=rn()%100;
  if(k<18){ int i=rn()%8; X(i)=(rn()%4)?cl(X(i)+((rn()&1)?1:-1)*(1+(rn()%4==0)),MX[i]):rn()%MX[i]; }
  else if(k<26){ for(int q=0;q<2;q++){int i=rn()%8; X(i)=cl(X(i)+((rn()&1)?1:-1),MX[i]);} if(rn()&1){int i=rn()%13; X(o+4+i)=cl(X(o+4+i)+((rn()&1)?1:-1),8);} }
  else if(k<56){ int i=o+4+rn()%13; X(i)=(rn()%3)?cl(X(i)+((rn()&1)?1:-1),8):rn()%8; }
  else if(k<68){ int i=o+4+rn()%13,i2=o+4+rn()%13; X(i)=cl(X(i)+((rn()&1)?1:-1),8); X(i2)=cl(X(i2)+((rn()&1)?1:-1),8); }
  else if(k<76){ int a=X(o+3),b=(rn()%3)?cl(a+(int)(rn()%7)-3,64):rn()%64; X(o+3)=b; if(rn()%3){ double r=(double)ET[a][7]/std::max<int>(1,ET[b][7]); for(int i=0;i<13;i++)X(o+4+i)=cl((int)floor(((X(o+4+i)*2-7)*r+7)/2+ru()),8); } }
  else if(k<80){ int a=X(o+2),b=rn()&3; X(o+2)=b; if(a==0&&b==3){ for(int i=0;i<12;i++)X(o+4+i)=X(o+5+i); X(o+16)=rn()&7; } else if(a==3&&b==0){ for(int i=12;i>0;i--)X(o+4+i)=X(o+3+i); X(o+4)=rn()&7; } }
  else if(k<90){ if(rn()&1)X(o+1)=rn()&3; X(o)=(rn()%5==0)?0:(rn()%4)?40+rn()%81:cl(X(o)+((rn()&1)?1:-1),128); }
  else if(k<94) X(o+1)=rn()&3;
  else { int i=rn()%8; X(i)=cl(X(i)+((rn()&1)?1:-1),MX[i]); for(int q=0;q<2;q++){int i2=8+17*(rn()%ns)+4+rn()%13; X(i2)=cl(X(i2)+((rn()&1)?1:-1),8);} }
  #undef X
}
static void rpfl(const w*a,const w*b,int z,float*r){ for(int i=0;i<8;i++){ int t=z==0?(a[i]>>2)+(b[i]>>2)+(a[i]>>1):z==1?(a[i]>>1)+(b[i]>>1):z==2?(a[i]>>2)+(b[i]>>2)+(b[i]>>1):b[i]; int u=abs(t); u=u<11059?u<<1:u<20070?u+11059:std::min(32767,(u>>2)+26112); r[i]=(t<0?-u:u)/32768.f; } }
#include "lar.cpp"
#include "ls.cpp"
extern "C"{
void setopt(int o){opt=o;}
/* plain decoding of one frame: for the check against libsndfile */
void decode1(const int*p,St*s,w*out){ init(); static thread_local P32 P; static thread_local S32 S,E; static thread_local O32 O; for(int i=0;i<76;i++)for(int c=0;c<32;c++)P.p[i][c]=p[i];
  for(int c=0;c<32;c++){ for(int i=0;i<120;i++)S.h[i][c]=s->h[i]; for(int i=0;i<8;i++)S.lar[i][c]=s->lar[i]; for(int i=0;i<9;i++)S.v[i][c]=s->v[i]; S.msr[c]=s->msr; S.nrp[c]=s->nrp; }
  dec(P,S,O,4,&E); for(int i=0;i<160;i++)out[i]=O.s[i][5]; for(int i=0;i<120;i++)s->h[i]=E.h[i][5]; for(int i=0;i<8;i++)s->lar[i]=E.lar[i][5]; for(int i=0;i<9;i++)s->v[i]=E.v[i][5]; s->msr=E.msr[5]; s->nrp=E.nrp[5]; }
int stsize(){return sizeof(St);}
/* A[j], b[j]: whitened problem for the first 40(j+1) samples. chains: multiple of 32. st: chains states (particles from the frame before). steps[j]: sweeps per stage.
   out: chains x 76 ints, eo: energies, si: which state each chain came from, so: end states */
void solve(const float**A,const float**b,int chains,const St*st,const int*steps,double Thot,double Tmid,double Tend,uint64_t seed,const float*U,const float*mt,int ev,const int*l0,int nl0,const float*pm,const float*pc,const float*pw,int*out,double*eo,int*si,St*so){
  init(); R=seed*0x9E3779B97F4A7C15ull+12345; for(int i=0;i<9;i++)rn(); int B=chains/32; P32*P=(P32*)aligned_alloc(64,B*sizeof(P32)),*Q=(P32*)aligned_alloc(64,sizeof(P32)); S32*S=(S32*)aligned_alloc(64,B*sizeof(S32)); O32*O=(O32*)aligned_alloc(64,sizeof(O32)); std::vector<float> e(chains); std::vector<int> from(chains);
  auto put=[&](int c,int k){ S32&s=S[c/32]; int q=c%32; const St&t=st[k]; for(int i=0;i<120;i++)s.h[i][q]=t.h[i]; for(int i=0;i<8;i++)s.lar[i][q]=t.lar[i]; for(int i=0;i<9;i++)s.v[i][q]=t.v[i]; s.msr[q]=t.msr; s.nrp[q]=t.nrp; from[c]=k; };
  for(int c=0;c<chains;c++){ put(c,c); for(int i=0;i<76;i++)P[c/32].p[i][c%32]=rn()%MX[i]; for(int j=0;j<4;j++)P[c/32].p[8+17*j][c%32]=40+rn()%81; if(nl0<0)for(int i=0;i<76;i++)P[c/32].p[i][c%32]=l0[(c%-nl0)*76+i]; if(nl0>0)for(int i=0;i<8;i++)P[c/32].p[i][c%32]=l0[(c%nl0)*8+i]; }
  /* pen: how far the LAR numbers are from those lars() found likely */ double wp=0; auto pen=[&](const P32&q,float*f){ if(wp>0)for(int c=0;c<32;c++){ float x[8],z=0; for(int i=0;i<8;i++)x[i]=q.p[i][c]-pm[i]; for(int i=0;i<8;i++)for(int k=0;k<8;k++)z+=x[i]*x[k]*pc[i*8+k]; f[c]+=wp*z; } };
  float f[32];
  bool first=true,warm=nl0<0; for(int j=0;j<4;j++){ if(!steps[j])continue; int n=40*(j+1); double T0=first?Thot:Thot*.5,T1=j==3?Tend:Tmid; wp=nl0>0?pw[j]:0;
    for(int g=0;g<B;g++){ dec(P[g],S[g],*O,j+1,0); energy(*O,A[j],b[j],n,n,&e[g*32]); pen(P[g],&e[g*32]); }
    int K=steps[j]; /* cooling: K/10 changes a round; the next temperature is the lowest that still leaves 60% of the chains with real weight. At most 6 K changes; at the end one more round at the last temperature */
    double T=std::max(T0,T1); int every=std::max(1,K/10); bool lastround=T<=T1; for(int k=0;k<6*K;k++){
      for(int g=0;g<B;g++){ *Q=P[g]; if(ev&&k%ev==0&&!(warm&&k==0)){ if(k)dec(*Q,S[g],*O,j+1,0); for(int c=0;c<32;c++){ int j0=rn()%(j+1); bool wh=k&&rn()%4; if(k&&!wh){ j0=0; int q=1+rn()%2; while(q--){ int i=rn()%8; Q->p[i][c]=(rn()%6)?cl(Q->p[i][c]+((rn()&1)?1:-1)*(1+(int)(rn()%3)/2),MX[i]):rn()%MX[i]; } } else if(k==0)j0=first?0:j; else if(rn()%3==0){ int i=rn()%8; Q->p[i][c]=cl(Q->p[i][c]+((rn()&1)?1:-1),MX[i]); } float mc[160]; for(int t=0;t<160;t++){ mc[t]=mt[t]; if(fabsf(mt[t])>1.2f&&k){ float x=O->m[t][c]/16384.f; mc[t]=x*mt[t]>0&&fabsf(x)>=1?x:(mt[t]>0?1.21f:-1.21f); } } lsq(*Q,c,S[g],U,mc,j0,j+1,T,wh,k==0); } if(k==0){ P[g]=*Q; dec(P[g],S[g],*O,j+1,0); energy(*O,A[j],b[j],n,n,&e[g*32]); pen(P[g],&e[g*32]); continue; } }
        else for(int c=0;c<32;c++){ int m=1+(rn()%4==0); while(m--)move(*Q,c,j+1,T>2*T1?.7:.3); } dec(*Q,S[g],*O,j+1,0); energy(*O,A[j],b[j],n,n,f); pen(*Q,f);
        for(int c=0;c<32;c++) if(f[c]<e[g*32+c]||ru()<exp((e[g*32+c]-f[c])/(2*T))){ e[g*32+c]=f[c]; for(int i=0;i<76;i++)P[g].p[i][c]=Q->p[i][c]; } }
      first=false; if(k%every==every-1){ if(lastround)break; double Tn; { float mn0=*std::min_element(e.begin(),e.end()); double lo=T1,hi=T; auto ess=[&](double t){ double a=0,b=0,dw=(1/t-1/T)/2; for(int c=0;c<chains;c++){ double x=exp(-(e[c]-mn0)*dw); a+=x;b+=x*x; } return a*a/b/chains; };
          double left=(double)(6*K-k)/every; double must=T*pow(T1/T,1/std::max(1.0,left-2)); if(ess(T1)>=.6)Tn=T1; else { for(int i=0;i<30;i++){ double t=sqrt(lo*hi); if(ess(t)<.6)lo=t; else hi=t; } Tn=std::max(T1,std::min(hi,must)); } }
        double dw=(1/Tn-1/T)/2; T=Tn; if(T<=T1*1.0001){ lastround=true; } if(dw>0){ float mn=*std::min_element(e.begin(),e.end()); std::vector<double> W(chains); double z=0; for(int c=0;c<chains;c++)z+=W[c]=exp(-(e[c]-mn)*dw);
          double u=ru()/chains,cu=0; std::vector<int> cnt(chains,0); int i=0; for(int c=0;c<chains;c++){ while(i<chains-1&&cu+W[i]/z<u+(double)c/chains){cu+=W[i]/z;i++;} cnt[i]++; }
          int d=0; for(int c=0;c<chains;c++) while(cnt[c]>1){ while(cnt[d]>0)d++; cnt[c]--; cnt[d]=1; for(int i=0;i<76;i++)P[d/32].p[i][d%32]=P[c/32].p[i][c%32]; e[d]=e[c]; put(d,from[c]); } } } } }
  S32*E=(S32*)aligned_alloc(64,sizeof(S32)); for(int g=0;g<B;g++){ dec(P[g],S[g],*O,4,E); energy(*O,A[3],b[3],160,160,f); for(int c=0;c<32;c++){ int q=g*32+c; eo[q]=f[c]; si[q]=from[q]; for(int i=0;i<76;i++)out[q*76+i]=P[g].p[i][c]; St&t=so[q]; for(int i=0;i<120;i++)t.h[i]=E->h[i][c]; for(int i=0;i<8;i++)t.lar[i]=E->lar[i][c]; for(int i=0;i<9;i++)t.v[i]=E->v[i][c]; t.msr=E->msr[c]; t.nrp=E->nrp[c]; } }
  free(P);free(Q);free(S);free(O);free(E); }
}
