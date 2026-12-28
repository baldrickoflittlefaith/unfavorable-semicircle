// Backwards beam decoder for a JPEG DC scan, counted from its known end. Everything is time-reversed: y, h, bit order inside bytes, codes.
// gcc -O3 -march=native -shared -fPIC rdec.c -o rdec.so -lm
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define T 32
typedef struct{double r,s;uint64_t p;int np,i,n;uint8_t t[T];}H; // t[T-1]=latest byte; i=next code index (counts down)
typedef struct{int par;int i;int8_t k;}N;
static int cmp(const void*a,const void*b){double d=((H*)b)->r-((H*)a)->r;return d>0?1:d<0?-1:0;}
static double err(const double*y,const double*w,const double*h,int K,const double*V,const double*sb,int n,const H*g,int last,int j){
 // squared error at sample j given bytes up to 'last' decided
 if(j<0||j>=n)return 0;double e=y[j];
 for(int t=-K;t<=K;t++){int m=j-t;if(m<0||m>=n)continue;double v;if(m<=last){int a=last-m;v=a<T?V[g->t[T-1-a]]:0;}else v=sb[m];e-=h[t+K]*v;}
 return -e*e*w[j];}
// ns symbols: len cl[k], reversed bits cv[k] (first emitted = most significant), lp[i*ns+k] log prior
int decode(const double*y,const double*w,int n,const double*h,int K,const double*V,const double*sb,int ns,const int*cl,const int*cv,const double*lp,int ncode,int npad,int beam,int8_t*sym,double*score,int*nleft){
 int cap=beam*400,nn=0,nc=1<<22;H*a=malloc(sizeof(H)*cap),*b=malloc(sizeof(H)*beam),*st=malloc(sizeof(H)*8192);N*nd=malloc(sizeof(N)*nc);int nb=0;
 for(int p=0;p<npad;p++){memset(&b[nb],0,sizeof(H));b[nb].p=(1u<<p)-1;b[nb].np=p;b[nb].i=ncode-1;b[nb].n=-1;nb++;}
 for(int i=0;i<n;i++){int na=0;
  for(int q=0;q<nb;q++){int sp=0;st[sp++]=b[q];
   while(sp){H g=st[--sp];
    if(g.np>=8||g.i<0){uint8_t by;if(g.np>=8){by=(g.p>>(g.np-8))&255;g.np-=8;g.p&=(1ull<<g.np)-1;}else{by=(g.p<<(8-g.np))&255;g.np=0;g.p=0;}
     memmove(g.t,g.t+1,T-1);g.t[T-1]=by;
     g.s+=err(y,w,h,K,V,sb,n,&g,i,i-K);g.r=g.s;for(int j=i-K+1;j<=i+1;j++)g.r+=err(y,w,h,K,V,sb,n,&g,i,j);
     if(na<cap)a[na++]=g;continue;}
    for(int k=0;k<ns;k++){double l=lp[g.i*ns+k];if(l<-25||g.r+l<b[0].r-16)continue;H u=g;u.s+=l;u.r+=l;u.p=(u.p<<cl[k])|cv[k];u.np+=cl[k];
     if(nn==nc){nc*=2;nd=realloc(nd,sizeof(N)*nc);}nd[nn].par=g.n;nd[nn].i=g.i;nd[nn].k=k;u.n=nn++;u.i=g.i-1;if(sp<8190)st[sp++]=u;}
   }}
  qsort(a,na,sizeof(H),cmp);nb=0;
  for(int q=0;q<na&&nb<beam;q++){if(a[q].r<a[0].r-16)break;int dup=0;for(int r=nb-1;r>=0;r--)if(b[r].i==a[q].i&&b[r].np==a[q].np&&b[r].p==a[q].p&&!memcmp(b[r].t+T-6,a[q].t+T-6,6)){dup=1;break;}if(!dup)b[nb++]=a[q];}
 }
 for(int i=0;i<ncode;i++)sym[i]=-1;
 for(int m=b[0].n;m>=0;m=nd[m].par)sym[nd[m].i]=nd[m].k;
 *score=b[0].s;*nleft=b[0].i+1;free(a);free(b);free(st);free(nd);return nb;}
