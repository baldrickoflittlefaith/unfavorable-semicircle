/* Confirms BRILL candidates "seed k p ...": share of the transcribed clips among BRILL 0-299 whose letter is draw n*k+p.  usage: brill_confirm brill_letters.txt [ORDER] < candidates */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int32_t i32;
int main(int c,char**v){int NN=getenv("NFILES")?atoi(getenv("NFILES")):37;static int let[30000];for(int i=0;i<30000;i++)let[i]=-1;FILE*f=fopen(v[1],"r");int n,l;const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";
 while(fscanf(f,"%d %d",&n,&l)==2)let[n]=c>2?strchr(v[2],EL[l])-v[2]:l;
 char line[256];unsigned s;int k,p;while(fgets(line,256,stdin)){if(line[0]=='#'||sscanf(line,"%u %d %d",&s,&k,&p)!=3)continue;
  const i32 MB=2147483647;i32 a[56];i32 seed=(i32)s;i32 sub=seed==INT32_MIN?MB:abs(seed);i32 mj=161803398-sub,mk=1;a[55]=mj;
  for(int i=1;i<55;i++){int ii=(21*i)%55;a[ii]=mk;mk=mj-mk;if(mk<0)mk+=MB;mj=a[ii];}
  for(int q=1;q<5;q++)for(int i=1;i<56;i++){a[i]-=a[1+(i+30)%55];if(a[i]<0)a[i]+=MB;}
  int ix=0,ip=21,hit=0,tot=0;for(long j=0;j<300L*k;j++){if(++ix>=56)ix=1;if(++ip>=56)ip=1;i32 r=a[ix]-a[ip];if(r==MB)r--;if(r<0)r+=MB;a[ix]=r;
   if(j%k==p&&let[j/k]>=0){tot++;hit+=(int)(((int64_t)r*NN)/MB)==let[j/k];}}
  printf("seed %u k %d p %d: %d of %d%s\n",s,k,p,hit,tot,hit>tot/3?"  CONFIRMED":"");}}
