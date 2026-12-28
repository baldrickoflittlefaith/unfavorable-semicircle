/* One fixed stream, very deep: glibc rand() with seed 1 (no srand), C++ std::mt19937 with its default seed 5489.
   Letters (EL file order), best window of 2 x 1024 draws: steps 1-4 with one lost video allowed between neighbours, 5-8 without loss.
   usage: stream_test real.txt GEN MAP DRAWS [ORDER]    GEN glibc|mt   MAP mod (out % 37) | scale (glibc: out*37>>31; mt: out/116080197, as libstdc++'s uniform_int_distribution) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u32; typedef uint64_t u64;
static u32 *K5;
/* glibc random_r, TYPE_3 */
static int32_t gr[34+1]; static int gi;
static u32 gs[344+64]; static long gn;
static int32_t glibc_r[400000]; 
typedef struct{int32_t r[31];int f,b;}GL;
static void gl_seed(GL*g,u32 seed){if(seed==0)seed=1;int32_t r[31];r[0]=seed;for(int i=1;i<31;i++){long hi=r[i-1]/127773,lo=r[i-1]%127773;long w=16807*lo-2836*hi;if(w<0)w+=2147483647;r[i]=w;}
 memcpy(g->r,r,sizeof r);g->f=3;g->b=0;}
static u32 gl_next(GL*g){g->r[g->f]+=g->r[g->b];u32 res=((u32)g->r[g->f])>>1;if(++g->f>=31)g->f=0;if(++g->b>=31)g->b=0;return res;}
/* MT19937 */
typedef struct{u32 s[624];int i;}MT;
static void mt_seed(MT*m,u32 x){m->s[0]=x;for(int i=1;i<624;i++)m->s[i]=1812433253u*(m->s[i-1]^(m->s[i-1]>>30))+i;m->i=624;}
static u32 mt_next(MT*m){if(m->i>=624){for(int k=0;k<624;k++){u32 y=(m->s[k]&0x80000000u)|(m->s[(k+1)%624]&0x7fffffffu);m->s[k]=m->s[(k+397)%624]^(y>>1)^((y&1)?0x9908b0dfu:0);}m->i=0;}
 u32 y=m->s[m->i++];y^=y>>11;y^=(y<<7)&0x9d2c5680u;y^=(y<<15)&0xefc60000u;y^=y>>18;return y;}
int main(int c,char**v){static int se[70000],le[70000];int n=0,ti;FILE*f=fopen(v[1],"r");while(fscanf(f,"%d %d %d",se+n,le+n,&ti)==3)n++;
 if(c>5){const char*EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ";for(int i=0;i<n;i++)if(le[i]<37)le[i]=strchr(v[5],EL[le[i]])-v[5];}
 K5=calloc(69343957/32+2,4);
 for(int i=0;i+5<=n;i++){u32 k=0;int ok=1,big=0;for(int j=0;j<5;j++){if(le[i+j]>36||se[i+j]!=se[i]){ok=0;break;}k=k*37+le[i+j];big+=le[i+j]>9;}if(ok&&big)K5[k>>5]|=1u<<(k&31);}
 int glibc=!strcmp(v[2],"glibc"),scale=!strcmp(v[3],"scale");long D=atol(v[4]);
 GL g;MT m;gl_seed(&g,1);mt_seed(&m,5489);
 { GL t;gl_seed(&t,1);for(int i=0;i<310;i++)gl_next(&t);MT u;mt_seed(&u,5489);u32 a=gl_next(&t),b=mt_next(&u);
   if(a!=1804289383u||b!=3499211612u){fprintf(stderr,"reference values wrong: %u %u\n",a,b);return 1;} }
 if(glibc)for(int i=0;i<310;i++)gl_next(&g);
 unsigned char L[64];int cur[9]={0},prev[9]={0},best[9]={0};long bestat[9]={0};
 for(long t=0;t<D;t++){u32 o=glibc?gl_next(&g):mt_next(&m);u32 l=glibc?(scale?(u32)(((u64)o*37)>>31):o%37):(scale?o/116080197u:o%37);if(l>36)l=36;L[t&63]=l;
  if(t>=64){for(int st=1;st<=4;st++)for(int gp=0;gp<16;gp++){long p3=t-st*(1+(gp&1)),p2=p3-st*(1+((gp>>1)&1)),p1=p2-st*(1+((gp>>2)&1)),p0=p1-st*(1+((gp>>3)&1));
     u32 k=L[p0&63]*1874161u+L[p1&63]*50653u+L[p2&63]*1369u+L[p3&63]*37u+l;cur[st]+=(K5[k>>5]>>(k&31))&1;}
   for(int st=5;st<=8;st++){u32 k=L[(t-4*st)&63]*1874161u+L[(t-3*st)&63]*50653u+L[(t-2*st)&63]*1369u+L[(t-st)&63]*37u+l;cur[st]+=(K5[k>>5]>>(k&31))&1;}}
  if((t&1023)==1023)for(int s=1;s<=8;s++){int w=cur[s]+prev[s];if(w>best[s]){best[s]=w;bestat[s]=t;}prev[s]=cur[s];cur[s]=0;}}
 printf("%s %s, %ld draws:",v[2],v[3],D);for(int s=1;s<=8;s++)printf(" s%d %d@%ld",s,best[s],bestat[s]);puts("");}
