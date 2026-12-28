/* blocks.c: log likelihood of the next W heights if the filter memory is empty at value i, for every i, and the same along the free path. gcc -O2 -shared -fPIC -o blocks.so blocks.c -lm
   Exact sum over the possible n (triangle noise, Lipshitz filter), with at most 40 paths; places whose first 6 heights already speak against an empty memory by 14 or more keep that lower bound. */
#include <math.h>
#include <string.h>
static const double C[5]={2.033,-2.165,1.959,-1.590,.6149};
static double cdf(double r){ return r<=-1?0:r>=1?1:r<0?.5*(1+r)*(1+r):1-.5*(1-r)*(1-r); }
typedef struct {double e[5],p;} S;
static double from(const double *e0,const float *lk,int NN,int N0,int W){ static S A[40],B[130]; int m=1; memcpy(A[0].e,e0,40); A[0].p=1; double L=0;
  for(int i=0;i<W;i++){ int q=0; double z=0; for(int a=0;a<m;a++){ double*e=A[a].e,f=C[0]*e[0]+C[1]*e[1]+C[2]*e[2]+C[3]*e[3]+C[4]*e[4]; int lo=(int)rint(f-1),hi=(int)rint(f+1);
      for(int n=lo;n<=hi&&q<130;n++){ int j=n-N0; double pr=(cdf(n-f+.5)-cdf(n-f-.5))*((j<0||j>=NN)?1e-6:exp(lk[i*NN+j]))*A[a].p; if(pr<=0) continue; B[q].p=pr; z+=pr; B[q].e[0]=f-n; memcpy(B[q].e+1,e,32); q++; } }
    if(z<=0) return L-60; L+=log(z); double th=1e-5; do{ m=0; for(int b=0;b<q;b++) if(B[b].p>th*z){ if(m<40){A[m]=B[b]; A[m].p/=z;} m++; } th*=4; } while(m>40); } return L; }
void scan(const float *lk,int NN,int N0,const double *f,const int *n,long T,int W,float *empty,float *going){ double z[5]={0}; for(long i=0;i<T;i++) empty[i]=going[i]=0;
  for(long i=5;i<T-W;i++){ double e[5]; for(int j=0;j<5;j++) e[j]=f[i-1-j]-n[i-1-j]; double u=from(z,lk+i*NN,NN,N0,6),v=from(e,lk+i*NN,NN,N0,6); if(u-v>-14){ u=from(z,lk+i*NN,NN,N0,W); v=from(e,lk+i*NN,NN,N0,W); } empty[i]=u; going[i]=v; } }
/* fold: for every period p from p0 to p1 the best mean of the clipped scores over the phases, and its phase */
#include <stdlib.h>
void fold(const float *o,long T,int p0,int p1,float *best,int *phase){
  #pragma omp parallel for schedule(dynamic,64)
  for(int p=p0;p<=p1;p++){ float *s=calloc(p,4); long c=T/p; for(long k=0;k<c;k++){ const float *q=o+k*p; for(int i=0;i<p;i++) s[i]+=q[i]; } int b=0; for(int i=1;i<p;i++) if(s[i]>s[b]) b=i; best[p-p0]=s[b]/c; phase[p-p0]=b; free(s); } }
