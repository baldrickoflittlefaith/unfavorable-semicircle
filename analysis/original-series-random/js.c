// seedless: from one title, every state consistent with it; step through k*j draws (j = 1..4 videos, lost ones between), keep states that give the next title; a chain = consecutive videos explained
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint32_t u32;typedef uint64_t u64;
static int se[70000],ti[70000],n;
#define MAXJ 4
static inline u32 a_step(u32 s){return 18030*(s&0xFFFF)+(s>>16);}
static inline int a_title(u32 s0){return -1;}
/* family A/B: track r0 only. title known -> top bits of x constrain r0. check: does r0 after m steps fit title t? */
static int fitsA(u32 r0,int t){u64 lo=((u64)t<<32)/1000000,hi=(((u64)(t+1)<<32)-1)/1000000;u32 v=r0&0xFFFF;return v>=(lo>>16)&&v<=(hi>>16);}
static int fitsB(u32 r0,int t){u64 lo=((u64)t<<32)/1000000,hi=(((u64)(t+1)<<32)-1)/1000000;u32 v=(r0>>4)&0x3FFF,a=lo>>18,b=hi>>18;return (v>=a&&v<=b)||(((v+1)&0x3FFF)>=a&&((v+1)&0x3FFF)<=b);}
static int fitsM(u32 s,int t){return (int)((u64)s*1000000/2147483647)==t;}
static int chain(int fam,u32 s,int i,int k,int depth){ // s = state at video i's title draw; longest run of further videos explained
 if(depth>=40)return 0;int best=0;
 for(int j=1;j<=MAXJ&&i+j<n&&se[i+j]==se[i];j++){u32 x=s;for(int m=0;m<k*j;m++)x=fam==2?(u32)((u64)x*16807%2147483647):fam==3?(u32)((u64)x*48271%2147483647):a_step(x);
  int ok=fam==0?fitsA(x,ti[i+1]):fam==1?fitsB(x,ti[i+1]):fitsM(x,ti[i+1]);
  if(ok){int c=1+chain(fam,x,i+1,k,depth+1);if(c>best)best=c;}
  /* lost videos: j>1 means the posted next video i+1 is j videos later in the generator */ }
 return best;}
int main(int c,char**v){int fam=atoi(v[2]),every=atoi(v[3]),s,l;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",&s,&l,&ti[n])==3){se[n]=s;n++;}
 const char*nm[]={"MWC1616 <<16","MWC1616 <<14","minstd 16807","minstd 48271"};
 for(int k=1;k<=8;k++){int best=0,bi=0;long hist[42]={0};
  #pragma omp parallel for schedule(dynamic,4) reduction(+:hist[:42])
  for(int i=0;i<n-1;i+=every){int t=ti[i],b=0;u64 lo=((u64)t<<32)/1000000,hi=(((u64)(t+1)<<32)-1)/1000000;
   if(fam==0){for(u32 L=lo>>16;L<=hi>>16;L++)for(u32 H=0;H<18030;H++){int cc=chain(0,(H<<16)|L,i,k,0);if(cc>b)b=cc;}}
   else if(fam==1){for(u32 V=(lo>>18)-1;V<=(hi>>18);V++)for(u32 H=0;H<4508;H++)for(u32 B=0;B<16;B++){u32 r0=(H<<18)|((V&0x3FFF)<<4)|B;if(!fitsB(r0,t))continue;int cc=chain(1,r0,i,k,0);if(cc>b)b=cc;}}
   else{u64 a=((u64)t*2147483647+999999)/1000000,z=((u64)(t+1)*2147483647+999999)/1000000;for(u64 x=a;x<z;x++){int cc=chain(fam,(u32)x,i,k,0);if(cc>b)b=cc;}}
   hist[b>41?41:b]++;
   if(b>best){
    #pragma omp critical
    if(b>best){best=b;bi=i;}}}
  printf("%s, %d draws per video: longest chain %d (video %d); chains of 3+: %ld, of 5+: %ld\n",nm[fam],k,best,bi,hist[3]+hist[4]+hist[5]+hist[6],hist[5]+hist[6]+hist[7]+hist[8]);fflush(stdout);}}
