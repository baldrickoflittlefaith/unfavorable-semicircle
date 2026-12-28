/* Processor copy of gpu_search.cu's count, for planted tests without the graphics card.  For each seed: best window (2 x 1045 draws,
   counted from draw 55) of letters with one lost video allowed (steps 1-4), letters without loss (5-8), titles +-1, season 17's digits
   (steps 1-8); then, as clock_steps.c / all_seeds.c, exact EL-order 5-runs, titles and digits in the first 2048 draws.
   usage: cpu_score FILE FIRST COUNT D tick|raw [ORDER]   (file lines: season letter title)
   build: gcc -O3 -march=native -fopenmp cpu_score.c -o cpu_score -lm */
#include "common.h"
#include "gens.h"
#define NM 17
static int se[70000],le[70000],ti[70000],n;
static u32 *K5,*TW,*DG;
static inline int bit(const u32*b,u32 k){return b[k>>5]>>(k&31)&1;}
int main(int c,char**v){
 FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,ti+n)==3)n++;fclose(f);
 if(c>6){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";for(int i=0;i<n;i++)if(le[i]<37)le[i]=strchr(v[6],EL[le[i]])-v[6];}
 K5=calloc(69343957/32+2,4);TW=calloc(1000000/32+2,4);DG=calloc(10000000/32+2,4);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}if(ok&&big)K5[k>>5]|=1u<<(k&31);}
 for(int i=0;i<n;i++)for(int d=-1;d<=1;d++){int x=ti[i]+d;if(x>=0&&x<1000000)TW[x>>5]|=1u<<(x&31);}
 for(int i=0;i+7<=n;i++){u32 k=0;int ok=1;for(int j=0;j<7;j++){if(se[i+j]!=17||le[i+j]>9){ok=0;break;}k=k*10+le[i+j];}if(ok)DG[k>>5]|=1u<<(k&31);}
 u64 first=strtoull(v[2],0,0),cnt=strtoull(v[3],0,0);int D=atoi(v[4]),tick=!strcmp(v[5],"tick");
 #pragma omp parallel for schedule(dynamic,1) ordered
 for(u64 q=0;q<cnt;q++){u32 seed=tick?(u32)((first+q)*125/8):(u32)(first+q);NET g;net_seed(&g,(i32)seed);
  unsigned char*L=malloc(D),*G=malloc(D);int*T=malloc(D*sizeof(int));
  for(int t=0;t<D;t++){i32 r=net_next(&g);L[t]=((u64)r*37)>>31;G[t]=((u64)r*10)>>31;T[t]=((u64)r*1000000)>>31;}
  int cur[NM]={0},prev[NM]={0},bst[NM]={0},bw[NM]={0};
  for(int t=55;t<D;t++){
   for(int st=1;st<=4;st++)for(int g3=1;g3<=2;g3++)for(int g2=1;g2<=2;g2++)for(int g1=1;g1<=2;g1++)for(int g0=1;g0<=2;g0++){
    int p3=t-st*g3,p2=p3-st*g2,p1=p2-st*g1,p0=p1-st*g0;
    u32 k=L[t]+L[p3]*37u+L[p2]*1369u+L[p1]*50653u+L[p0]*1874161u; cur[st-1]+=bit(K5,k);}
   for(int st=5;st<=8;st++){u32 k=L[t]+L[t-st]*37u+L[t-2*st]*1369u+L[t-3*st]*50653u+L[t-4*st]*1874161u;cur[st-1]+=bit(K5,k);}
   cur[8]+=bit(TW,T[t]);
   for(int st=1;st<=8;st++){u32 k=0,p=1;for(int d=0;d<=6;d++){k+=G[t-d*st]*p;p*=10;}cur[8+st]+=bit(DG,k);}
   if(t%55==54&&(t/55)%19==18){int W=t/55/19;for(int m=0;m<NM;m++){int w=cur[m]+prev[m];if(w>bst[m]){bst[m]=w;bw[m]=W;}prev[m]=cur[m];cur[m]=0;}}}
  int e[9]={0},et=0,eg=0,F=D<2048?D:2048;           /* first 2048 draws, no loss, as clock_steps.c (EL order only) */
  for(int st=1;st<=8;st++)for(int i=0;i+4*st<F;i++){u32 k=0;for(int j=0;j<5;j++)k=k*37+L[i+j*st];e[st]+=bit(K5,k);}
  for(int i=0;i<F;i++)et+=bit(TW,T[i]);
  for(int st=1;st<=8;st++){int x=0;for(int i=0;i+6*st<F;i++){u32 k=0;for(int j=0;j<7;j++)k=k*10+G[i+j*st];x+=bit(DG,k);}if(x>eg)eg=x;}
  #pragma omp ordered
  {printf("%u",seed);for(int m=0;m<NM;m++)printf(" %d",bst[m]);printf(" | win %d %d %d %d %d %d %d %d | first2048",bw[0],bw[1],bw[2],bw[3],bw[4],bw[5],bw[6],bw[7]);
   for(int st=1;st<=8;st++)printf(" %d",e[st]);printf(" t %d d %d\n",et,eg);}
  free(L);free(G);free(T);}
}
