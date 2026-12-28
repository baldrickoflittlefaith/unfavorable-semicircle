// beam decoder: bits written by JPEG entropy coding -> bytes -> sample levels -> codec filter, compared with the clip
// gcc -O2 -shared -fPIC jdec.c -o jdec.so -lm
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define T 24
typedef struct{double r,s; /* r = s plus a provisional score for the last bytes, used only for ranking */uint32_t p;int np;uint8_t t[T];int c,x,n;}H;
typedef struct{int par;short c,k;}N;
static int cmp(const void*a,const void*b){double d=((H*)b)->r-((H*)a)->r;return d>0?1:d<0?-1:0;}
// codes: nc entries per (comp,ctx): len, val, logp, nextctx. tab index comp*NX+ctx, up to MC codes
int decode(const double*y,int n0,int n1,const double*h,int L,int lag,const double*V,const double*sb,int ns,double sig,int beam,
 int NX,int MC,const int*cl,const int*cv,const double*cp,const int*cx,int startmask,int*outc,int*outk,double*score,int*endc){
 int cap=beam*600,nn=0,nc=1<<20;H*a=malloc(sizeof(H)*cap),*b=malloc(sizeof(H)*beam),*st=malloc(sizeof(H)*4096);N*nd=malloc(sizeof(N)*nc);int nb=0;
 for(int c=0;c<3;c++)if(startmask>>c&1){memset(&b[nb],0,sizeof(H));b[nb].c=c;b[nb].n=-1;nb++;}
 for(int i=n0;i<n1;i++){int na=0;int j=i-lag;
  double base=0;
  for(int q=0;q<nb;q++){int sp=0;st[sp++]=b[q];
   while(sp){H g=st[--sp];
    if(g.np>=8){uint8_t by=(g.p>>(g.np-8))&255;g.np-=8;g.p&=(1u<<g.np)-1;memmove(g.t,g.t+1,T-1);g.t[T-1]=by;
     if(j>=n0){double e=y[j];for(int t=-L;t<=L;t++){int m=j-t;if(m<0||m>=ns)continue;double v;if(m<=i&&i-m<T&&m>=n0)v=V[g.t[T-1-(i-m)]];else v=sb[m];e-=h[t+L]*v;}g.s-=e*e/(2*sig*sig);}
     g.r=g.s;for(int t=0;t<lag;t++)if(i-t>=n0&&i-t<ns){double e=V[g.t[T-1-t]]-sb[i-t];g.r-=e*e/(2*36*sig*sig);}
     if(na<cap)a[na++]=g;continue;}
    int o=(g.c*NX+g.x)*MC;
    for(int k=0;k<MC&&cl[o+k];k++){H w=g;w.s+=cp[o+k];if(w.s<b[q].s-11.5)continue;w.p=(w.p<<cl[o+k])|cv[o+k];w.np+=cl[o+k];w.c=(g.c+1)%3;w.x=cx[o+k];
     if(nn==nc){nc*=2;nd=realloc(nd,sizeof(N)*nc);}nd[nn].par=g.n;nd[nn].c=g.c;nd[nn].k=k;w.n=nn++;if(sp<4090)st[sp++]=w;}
   }}
  qsort(a,na,sizeof(H),cmp);nb=0;
  for(int q=0;q<na&&nb<beam;q++){int dup=0;for(int r=0;r<nb;r++)if(b[r].p==a[q].p&&b[r].np==a[q].np&&b[r].c==a[q].c&&b[r].x==a[q].x&&!memcmp(b[r].t+T-4,a[q].t+T-4,4)){dup=1;break;}if(!dup)b[nb++]=a[q];}
 }
 int m=0;for(int n=b[0].n;n>=0;n=nd[n].par){outc[m]=nd[n].c;outk[m]=nd[n].k;m++;}
 *score=b[0].s;*endc=b[0].c;free(a);free(b);free(st);free(nd);return m;}
