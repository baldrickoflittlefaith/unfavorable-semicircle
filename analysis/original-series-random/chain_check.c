// stage 2: for "seed step" lines on stdin, longest chain of posted letters (one season) matched in order to generator videos, at most LOST lost videos between neighbours; all phases
#include "common.h"
#include "gens.h"
#define V 12000
#define P 4000
#define LOST 5
int main(int c,char**v){static int se[70000],le[70000];int n=0,ti;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,&ti)==3)n++;
 int seasons[]={2,3,4,5,7,8,11,13,14,16};unsigned seed;int step;
 while(scanf("%u %d",&seed,&step)==2){int best=0,bs=0,bp=0;static unsigned char g[V];static short L0[V],L1[V];
  for(int ph=0;ph<step;ph++){NET r;net_seed(&r,(i32)seed);for(int i=0;i<ph;i++)net_next(&r);
   for(int i=0;i<V;i++){g[i]=(int)((double)net_next(&r)/2147483647.0*37);for(int k=1;k<step;k++)net_next(&r);}
   for(int si=0;si<10;si++){int a=0;while(a<n&&se[a]!=seasons[si])a++;int m=0;
    memset(L0,0,sizeof L0);
    for(int j=a;j<n&&se[j]==seasons[si]&&m<P;j++,m++){if(le[j]>36){memset(L0,0,sizeof L0);continue;}
     for(int x=0;x<V;x++){int l=0;if(g[x]==le[j]){l=1;for(int d=1;d<=LOST+1&&x-d>=0;d++)if(L0[x-d]+1>l)l=L0[x-d]+1;}L1[x]=l;if(l>best){best=l;bs=seasons[si];bp=ph;}}
     memcpy(L0,L1,sizeof L0);}}}
  printf("seed %u step %d: longest chain %d (season %d, phase %d)\n",seed,step,best,bs,bp);fflush(stdout);}}
