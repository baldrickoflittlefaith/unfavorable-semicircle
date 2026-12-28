// annealed bit flips for a scan of raw bits: 3 bits a block (Y Cb Cr), 128 blocks a row. gcc -O3 -march=native -shared -fPIC
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s=88172645463325252ull;static double U(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
// r=residual x-h*V[b] (length n), byte i sits at sample i; P[N][W][3]
void anneal(double*r,int n,const double*h,int K,const double*V,uint8_t*P,int W,int N,int nc,double sig,double bh,double bv,double cc,double bch,int sweeps,double T0,double T1,uint8_t*lock,double*lo){
 int nb=W*N*nc/8;uint8_t*b=calloc(nb,1);for(int i=0;i<nb*8;i++)b[i>>3]|=P[i]<<(7-(i&7));
 int ne=2*K+1;double w=1/(2*sig*sig);
 for(int sw=0;sw<=sweeps;sw++){double T=sw==sweeps?0:T0*pow(T1/T0,(double)sw/sweeps);
  for(int q=0;q<N*W*nc;q++){int c=q%nc,p=q/nc,R=p/W,C=p%W;int len=sw==sweeps?1:1+(int)(U()*4*(U()<.5));if(C+len>W)len=W-C;
   if(c&&len>1&&U()<.5)len=1;
   // flip len blocks of comp c starting here
   double d=0;double pr=c?bch:1;
   for(int k=0;k<len;k++){int i=((p+k)*nc+c),v=P[i];
    if(c)d+=v?-cc:cc;
    if(R>0)d+=pr*bv*(v==P[i-W*nc]?1:-1);if(R<N-1)d+=pr*bv*(v==P[i+W*nc]?1:-1);}
   {int i=p*nc+c;if(C>0)d+=pr*bh*(P[i]==P[i-nc]?1:-1);int e=(p+len-1)*nc+c;if(C+len<W)d+=pr*bh*(P[e]==P[e+nc]?1:-1);}
   int b0=(p*nc+c)>>3,b1=((p+len-1)*nc+c)>>3;double dv[8];int m=b1-b0+1;
   for(int j=0;j<m;j++)dv[j]=0;
   uint8_t nbv[8];for(int j=0;j<m;j++)nbv[j]=b[b0+j];
   for(int k=0;k<len;k++){int i=(p+k)*nc+c;nbv[(i>>3)-b0]^=1<<(7-(i&7));}
   for(int j=0;j<m;j++)dv[j]=V[nbv[j]]-V[b[b0+j]];
   int lo_=b0-K,hi=b1+K;if(lo_<0)lo_=0;if(hi>=n)hi=n-1;double e=0;double del[64];
   for(int t=lo_;t<=hi;t++){double a=0;for(int j=0;j<m;j++){int o=t-b0-j;if(o>=-K&&o<=K)a+=h[o+K]*dv[j];}del[t-lo_]=a;e+=a*(a-2*r[t]);}
   d+=w*e;
   if(sw==sweeps){lo[q]=d;}
   if(d<=0||(T>0&&U()<exp(-d/T))){for(int t=lo_;t<=hi;t++)r[t]-=del[t-lo_];for(int j=0;j<m;j++)b[b0+j]=nbv[j];for(int k=0;k<len;k++)P[(p+k)*nc+c]^=1;}
  }}
 free(b);}
