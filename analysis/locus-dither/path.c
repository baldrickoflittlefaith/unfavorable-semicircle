/* path.c: follows an error-feedback filter through the heights read from the sound. gcc -O2 -shared -fPIC -o path.so path.c -lm
   lk[i*NN+j] = log likelihood of n = j+N0 at value i (from both bytes). K paths are kept. Memory at the start: zero, forgotten after some hundred values.
   out[i] = n of the best path; f[i] = filter output before the noise; agree[i] = 1 if all paths kept LAG values later still agree on n[i]. noise 2 = triangle, 1 = rectangle. returns the log likelihood of the best path (heights and noise). */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define K 128
#define LAG 64
typedef struct { double e[24], l; int h[LAG+1]; double fh[LAG+1]; } Pth;
static double cdf(double r,int kind){ if(kind==1) return r<=-.5?0:r>=.5?1:r+.5; return r<=-1?0:r>=1?1:r<0?.5*(1+r)*(1+r):1-.5*(1-r)*(1-r); }
typedef struct { double l,f; int p,n; } Cd;
static int cmp(const void*a,const void*b){ double x=((Cd*)a)->l,y=((Cd*)b)->l; return x<y?1:x>y?-1:0; }
double path(const double *c,int nc,int kind,const float *lk,int NN,int N0,long T,int *out,double *f,unsigned char *agree){
  Pth *A=calloc(K,sizeof(Pth)),*B=calloc(K,sizeof(Pth)); int m=1; double tot=0; Cd *C=malloc(sizeof(Cd)*K*6);
  for(long i=0;i<T;i++){ int q=0;
    for(int p=0;p<m;p++){ double g=0; for(int j=0;j<nc;j++) g+=c[j]*A[p].e[j]; int a=(int)rint(g-1),b=(int)rint(g+1);
      for(int n=a;n<=b;n++){ double pr=cdf(n-g+.5,kind)-cdf(n-g-.5,kind); if(pr<=0) continue; int j=n-N0; double L=(j<0||j>=NN)?-60:lk[i*NN+j]; C[q++]=(Cd){A[p].l+log(pr)+L,g,p,n}; } }
    qsort(C,q,sizeof(Cd),cmp); int k=0; double top=C[0].l; int s=i%(LAG+1);
    for(int u=0;u<q&&k<K&&C[u].l>top-25;u++){ double e0=C[u].f-C[u].n; int dup=0; /* equal memory = same path from now on */
      for(int w=0;w<k&&!dup;w++) if(fabs(B[w].e[0]-e0)<1e-4){ dup=1; for(int j=1;j<nc;j++) if(fabs(B[w].e[j]-A[C[u].p].e[j-1])>1e-4){dup=0;break;} } if(dup) continue;
      B[k]=A[C[u].p]; memmove(B[k].e+1,B[k].e,23*sizeof(double)); B[k].e[0]=e0; B[k].l=C[u].l-top; B[k].h[s]=C[u].n; B[k].fh[s]=C[u].f; k++; }
    tot+=top; Pth*t=A;A=B;B=t; m=k;
    if(i>=LAG){ int o=(i-LAG)%(LAG+1); out[i-LAG]=A[0].h[o]; f[i-LAG]=A[0].fh[o]; int g=1; for(int p=1;p<m;p++) if(A[p].h[o]!=A[0].h[o]) g=0; agree[i-LAG]=g; } }
  for(long i=T-LAG;i<T;i++){ out[i]=A[0].h[i%(LAG+1)]; f[i]=A[0].fh[i%(LAG+1)]; agree[i]=0; }
  free(A);free(B);free(C); return tot; }
