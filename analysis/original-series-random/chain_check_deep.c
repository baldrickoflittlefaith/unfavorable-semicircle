// stdin: "seed step window" (window w = draws (w-1)*1045 .. (w+1)*1045).  Longest chain of a season's letters (all of it) matched in order to
// generator videos from 3,000 videos before the window to 6,000 after, up to 5 lost between neighbours, every phase.  argv[2]: file order (optional)
#include "common.h"
#include "gens.h"
#define LOST 5
int main(int c,char**v){static int se[70000],le[70000];int n=0,ti;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,&ti)==3)n++;
 if(c>2){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";for(int i=0;i<n;i++)if(le[i]<37)le[i]=strchr(v[2],EL[le[i]])-v[2];}
 int seasons[]={2,3,4,5,7,8,11,13,14,16};unsigned seed;int step,w;
 while(scanf("%u %d %d",&seed,&step,&w)==3){int best=0,bs=0;
  int v0=(w-1)*1045/step-3000; if(v0<0)v0=0; int V=9000+2090/step;
  short*L0=calloc(V,2),*L1=calloc(V,2);unsigned char*g=malloc(V);
  for(int ph=0;ph<step;ph++){NET r;net_seed(&r,(i32)seed);for(long i=0;i<(long)v0*step+ph;i++)net_next(&r);
   for(int i=0;i<V;i++){g[i]=(int)((double)net_next(&r)/2147483647.0*37);for(int k=1;k<step;k++)net_next(&r);}
   for(int si=0;si<10;si++){memset(L0,0,V*2);
    for(int j=0;j<n;j++){if(se[j]!=seasons[si])continue;if(le[j]>36){memset(L0,0,V*2);continue;}
     for(int x=0;x<V;x++){int l=0;if(g[x]==le[j]){l=1;for(int d=1;d<=LOST+1&&x-d>=0;d++)if(L0[x-d]+1>l)l=L0[x-d]+1;}L1[x]=l;if(l>best){best=l;bs=seasons[si];}}
     short*t=L0;L0=L1;L1=t;}}}
  printf("seed %u step %d window %d: longest chain %d (season %d)%s\n",seed,step,w,best,bs,best>=25?"  CONFIRMED":"");fflush(stdout);free(L0);free(L1);free(g);}}
