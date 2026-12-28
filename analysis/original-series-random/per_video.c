// all .NET seeds: how many letter 5-mers (any gap place) and how many titles appear in the first D draws
#include "common.h"
#include "gens.h"
#include <immintrin.h>
#include <omp.h>
typedef __m512i I;
typedef u32 V __attribute__((vector_size(64))); typedef i32 VS __attribute__((vector_size(64)));
#define ALL(c) ((V){0}+(u32)(c))
static inline V hi(V x,u32 c){I a=(I)x,m=_mm512_set1_epi32(c);I e=_mm512_mul_epu32(a,m),o=_mm512_mul_epu32(_mm512_srli_epi64(a,32),m);return (V)_mm512_mask_blend_epi32(0xAAAA,_mm512_srli_epi64(e,32),o);}
static void gen(V seed,VS*o,int n){const VS MB=(VS)ALL(2147483647u);VS a[56];VS s=(VS)seed;VS mj=161803398-s,mk=(VS)ALL(1);a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;mk+=(mk<0)&MB;mj=a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];a[i]+=(a[i]<0)&MB;}
 int i=0,p=21;for(int t=0;t<n;t++){if(++i>=56)i=1;if(++p>=56)p=1;VS r=a[i]-a[p];r+=(VS)(r==MB);r+=(r<0)&MB;a[i]=r;o[t]=r;}}

#define N 12
#define Q 3   /* set 0 as given, 1..5 letters, columns, rows shuffled between videos */
static int head_[1000000],nx[80000];static unsigned char at[80000][Q][3];
static u32 H[N][N][3][Q][50][50];
int main(int c,char**v){int n=0,t,a0,a1,a2;memset(head_,-1,sizeof head_);FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d %d",&t,&a0,&a1,&a2)==4){at[n][0][0]=a0;at[n][0][1]=a1;at[n][0][2]=a2;nx[n]=head_[t];head_[t]=n++;}
 srand48(9);for(int q=1;q<Q;q++){static int p[80000];for(int i=0;i<n;i++)p[i]=i;for(int i=n-1;i>0;i--){int j=drand48()*(i+1),x=p[i];p[i]=p[j];p[j]=x;}for(int i=0;i<n;i++)memcpy(at[i][q],at[p[i]][0],3);}
 double T0=now();int R[3]={37,50,50};
 #pragma omp parallel
 {u32 (*h)[N][3][Q][50][50]=calloc(N,sizeof *h);
 #pragma omp for schedule(static)
 for(long q=0;q<137438953/16;q++){V sd;for(int i=0;i<16;i++)sd[i]=(u32)((q*16+i)*125/8);VS r[N];gen(sd,r,N);V ti[N],w[2][N];for(int i=0;i<N;i++){V u=(V)r[i]<<1;ti[i]=hi(u,1000000);w[0][i]=hi(u,37);w[1][i]=hi(u,50);}
  for(int j=0;j<N;j++)for(int l=0;l<16;l++)for(int e=head_[ti[j][l]];e>=0;e=nx[e])for(int k=0;k<N;k++)for(int a=0;a<3;a++)if(1){int val=w[a>0][k][l];for(int s=0;s<Q;s++)if(at[e][s][a]<99)h[j][k][a][s][at[e][s][a]][val]++;}}
 #pragma omp critical
 for(long i=0;i<(long)(sizeof H/4);i++)((u32*)H)[i]+=((u32*)h)[i];}
 const char*nm[]={"letter","column","row"};static double z[N][N][3][Q];
 for(int j=0;j<N;j++)for(int k=0;k<N;k++)for(int a=0;a<3;a++){double X[Q],df=(R[a]-1)*(R[a]-1);for(int s=0;s<Q;s++){double rs[50]={0},cs[50]={0},T=0;X[s]=0;int d=R[a];
   for(int p=0;p<d;p++)for(int q=0;q<d;q++){double y=H[j][k][a][s][p][q];rs[p]+=y;cs[q]+=y;T+=y;}
   for(int p=0;p<d;p++)for(int q=0;q<d;q++){double e=rs[p]*cs[q]/T;if(e>0)X[s]+=(H[j][k][a][s][p][q]-e)*(H[j][k][a][s][p][q]-e)/e;}}
  for(int s=0;s<Q;s++){double m=0;int g=0;for(int o=1;o<Q;o++)if(o!=s){m+=X[o];g++;}m/=g;z[j][k][a][s]=(X[s]/m-1)*sqrt(df/2);}}
 for(int s=0;s<2;s++){printf(" %s\n",s?"one shuffled copy against the others":"as given against the shuffled copies");for(int i=0;i<4;i++){int J=0,K=0,A=0;for(int j=0;j<N;j++)for(int k=0;k<N;k++)for(int a=0;a<3;a++)if(z[j][k][a][s]>z[J][K][A][s]){J=j;K=k;A=a;}printf("   title draw %d, %s draw %d: %.1f\n",J+1,nm[A],K+1,z[J][K][A][s]);z[J][K][A][s]=-1e9;}}
 printf(" %d videos, %d orders, %.0f s\n",n,N*N*3,now()-T0);}
