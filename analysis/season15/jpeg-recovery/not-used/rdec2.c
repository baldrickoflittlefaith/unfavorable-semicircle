// Backwards beam decoder for a JPEG DC scan with a two-way smoothness prior. Time-reversed: y, h, bit order inside bytes, codes.
// gcc -Ofast -march=native -shared -fPIC rdec2.c -o rdec2.so -lm
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define T 32
#define W 128
typedef struct{double r,s;uint64_t p;int np,i,n,cur,rc;uint8_t t[T];int8_t u[W];}H;
typedef struct{int par;int i;int8_t k,r;}N;
static int cmp(const void*a,const void*b){double d=(*(H**)b)->r-(*(H**)a)->r;return d>0?1:d<0?-1:0;}
static inline double err(const double*y,const double*w,const double*h,int K,const double*V,const double*sb,int n,const uint8_t*tb,int last,int j){
 if(j<0||j>=n)return 0;double e=y[j];
 for(int t=-K;t<=K;t++){int m=j-t;if(m<0||m>=n)continue;double v;if(m<=last){int a=last-m;v=a<T?V[tb[T-1-a]]:0;}else v=sb[m];e-=h[t+K]*v;}
 return -e*e*w[j];}
static const double PH[6]={0,-2,-6,-9,-12,-14};static double phi(int d){d=abs(d);return d>5?-15-d:PH[d];}
// R[N*W] refinement bits; bias[N*W*?] optional extra log prior on level of block p: want[p]!=99 -> level must equal want (else -pen)
int decode(const double*y,const double*w,int n,const double*h,int K,const double*V,const double*sb,int ns,const int*sv,const int*cl,const int*cv,const uint8_t*R,int nblk,const double*fl,int npad,int beam,double keep,double pch,int8_t*sym,uint8_t*Rout,double*score,int*nleft){
 int cap=beam*200,nn=0,nc=1<<20;H*a=malloc(sizeof(H)*cap),*b=malloc(sizeof(H)*beam),*st=malloc(sizeof(H)*4096),**o=malloc(sizeof(H*)*cap);N*nd=malloc(sizeof(N)*nc);int nb=0;
 int ncode=nblk*3;double bestp=0;
 for(int p=0;p<npad;p++){memset(&b[nb],0,sizeof(H));b[nb].p=(1u<<p)-1;b[nb].np=p;b[nb].i=ncode-1;b[nb].n=-1;b[nb].rc=R[nblk-1];b[nb].u[W-1]=R[nblk-1];nb++;}
 for(int i=0;i<n;i++){int na=0;
  for(int q=0;q<nb;q++){int sp=0;st[sp++]=b[q];
   while(sp){H g=st[--sp];
    if(g.np>=8||g.i<0){uint8_t by;if(g.np>=8){by=(g.p>>(g.np-8))&255;g.np-=8;g.p&=(1ull<<g.np)-1;}else{by=(g.p<<(8-g.np))&255;g.np=0;g.p=0;}
     memmove(g.t,g.t+1,T-1);g.t[T-1]=by;
     g.s+=err(y,w,h,K,V,sb,n,g.t,i,i-K);g.r=g.s;for(int j=i-K+1;j<=i+1;j++)g.r+=err(y,w,h,K,V,sb,n,g.t,i,j);
     if(na<cap)a[na++]=g;continue;}
    int c=g.i%3,p=g.i/3;
    for(int k=0;k<ns;k++)for(int f=0;f<(c||p==0?1:2);f++){double l;int nu=g.cur,rn=g.rc,Y=0;
     if(c){if(k>2)break;l=k?pch:0;}
     else{nu=g.cur-sv[k];l=k>2?-2:0;if(p>0){rn=R[p-1]^f;if(f)l-=fl[p-1];Y=2*nu+rn;if(p%W)l+=phi(Y-2*g.cur-g.rc);if(p-1+W<nblk)l+=phi(Y-g.u[(p-1)%W]);}}
     if(g.r+l<b[0].r-keep)continue;H u=g;u.s+=l;u.r+=l;u.p=(u.p<<cl[k])|cv[k];u.np+=cl[k];u.cur=nu;u.rc=rn;if(!c&&p>0)u.u[(p-1)%W]=Y;
     if(nn==nc){nc*=2;nd=realloc(nd,sizeof(N)*nc);}nd[nn].par=g.n;nd[nn].i=g.i;nd[nn].k=k;nd[nn].r=c?-1:rn;u.n=nn++;u.i=g.i-1;if(sp<4090)st[sp++]=u;}
   }}
  for(int q=0;q<na;q++)o[q]=&a[q];qsort(o,na,sizeof(H*),cmp);nb=0;
  for(int q=0;q<na&&nb<beam;q++){if(o[q]->r<o[0]->r-keep)break;int dup=0;for(int r=nb-1;r>=0;r--)if(b[r].i==o[q]->i&&b[r].np==o[q]->np&&b[r].p==o[q]->p&&!memcmp(b[r].t+T-6,o[q]->t+T-6,6)&&b[r].cur==o[q]->cur&&b[r].rc==o[q]->rc&&!memcmp(b[r].u,o[q]->u,W)){dup=1;break;}if(!dup)b[nb++]=*o[q];}
 }
 for(int i=0;i<ncode;i++)sym[i]=-1;
 for(int p=0;p<nblk;p++)Rout[p]=R[p];
 for(int m=b[0].n;m>=0;m=nd[m].par){sym[nd[m].i]=nd[m].k;if(nd[m].r>=0&&nd[m].i>=3)Rout[nd[m].i/3-1]=nd[m].r;}
 *score=b[0].s;*nleft=b[0].i+1;free(a);free(b);free(st);free(nd);free(o);return nb;}
