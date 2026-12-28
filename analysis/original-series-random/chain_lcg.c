/* Second stage for lcg.cu hits.  stdin: "ORDER GEN MAP STEP START WINDOW".  Longest chain of a season's letters matched in order to the generator's
   videos (STEP draws a video, every phase), up to 5 lost videos between neighbours, from 3,000 videos before the window to 6,000 after. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
static u64 A,Cc,MOD; static char gen[16],mp[4];
static u32 step1(u32 s){return (u32)((A*s+Cc)%MOD);}
static int letter(u32 s){ if(!strcmp(gen,"msvc")||!strcmp(gen,"ansi")||!strcmp(gen,"borland")){u32 o=(s>>16)&0x7FFF;return mp[0]=='A'?o%37:o*37>>15;}
 if(!strcmp(gen,"delphi"))return mp[0]=='A'?(s>>16)%37:(int)(((u64)s*37)>>32);
 if(!strncmp(gen,"minstd",6))return mp[0]=='A'?s%37:(int)((u64)s*37/2147483647u);
 return mp[0]=='A'?s%37:(int)((s*37u)>>24);}
static u32 jump(u32 s,u64 n){u64 a=1,c=0,pa=A,pc=Cc;while(n){if(n&1){c=(pa*c+pc)%MOD;a=(pa*a)%MOD;}pc=(pa*pc+pc)%MOD;pa=(pa*pa)%MOD;n>>=1;}return (u32)((a*s+c)%MOD);}
int main(int c,char**v){static int se[70000],le0[70000],le[70000];int n=0,ti;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le0+n,&ti)==3)n++;
 int seasons[]={2,3,4,5,7,8,11,13,14,16};char order[64];int st;u64 start;int w;const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";
 while(scanf("%63s %15s %3s %d %llu %d",order,gen,mp,&st,(unsigned long long*)&start,&w)==6){
  for(int i=0;i<n;i++)le[i]=le0[i]<37?(int)(strchr(order,EL[le0[i]])-order):99;
  if(!strcmp(gen,"msvc")){A=214013;Cc=2531011;MOD=1ull<<32;}else if(!strcmp(gen,"ansi")){A=1103515245;Cc=12345;MOD=1ull<<32;}else if(!strcmp(gen,"borland")){A=22695477;Cc=1;MOD=1ull<<32;}
  else if(!strcmp(gen,"delphi")){A=134775813;Cc=1;MOD=1ull<<32;}else if(!strcmp(gen,"minstd")){A=16807;Cc=0;MOD=2147483647;}else if(!strcmp(gen,"minstd48271")){A=48271;Cc=0;MOD=2147483647;}else{A=0x43FD43FD;Cc=0xC39EC3;MOD=1ull<<24;}
  u32 x0=(!strncmp(gen,"minstd",6))?1:0; long d0=(long)start+(long)(w-1)*1024-3000L*st; if(d0<0)d0=0; int V=9000+2048/st;
  int best=0,bs=0; unsigned char*g=malloc(V);short*L0=calloc(V,2),*L1=calloc(V,2);
  for(int ph=0;ph<st;ph++){u32 s=jump(x0,d0+ph);  /* state before draw d0+ph; the draw steps first */
   for(int i=0;i<V;i++){s=step1(s);g[i]=letter(s);for(int k=1;k<st;k++)s=step1(s);}
   for(int si=0;si<10;si++){memset(L0,0,V*2);
    for(int j=0;j<n;j++){if(se[j]!=seasons[si])continue;if(le[j]>36){memset(L0,0,V*2);continue;}
     for(int x=0;x<V;x++){int l=0;if(g[x]==le[j]){l=1;for(int d=1;d<=6&&x-d>=0;d++)if(L0[x-d]+1>l)l=L0[x-d]+1;}L1[x]=l;if(l>best){best=l;bs=seasons[si];}}
     short*t=L0;L0=L1;L1=t;}}}
  printf("%s %s %s step %d start %llu window %d: longest chain %d (season %d)%s\n",order,gen,mp,st,(unsigned long long)start,w,best,bs,best>=25?"  CONFIRMED":"");fflush(stdout);free(g);free(L0);free(L1);}}
