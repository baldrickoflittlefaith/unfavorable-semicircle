// time-seeded search. usage: timeseed titles.txt test            (prints reference outputs)
//                            timeseed titles.txt sec|ms GROUP...
#include "common.h"
#include "gens.h"
#include <omp.h>
static int K=1000;
#define NMAP 32
static const char*mname[NMAP];static int nm;
typedef struct{int n[NMAP];int v[NMAP][1000];} Out;
#define EMIT(j,x) do{u32 x_=(x);if(x_<1000000&&o->n[j]<K)o->v[j][o->n[j]++]=x_;}while(0)
#define SC(x,b) ((u32)(((u64)(x)*1000000)>>(b)))
typedef void (*Fill)(u64,Out*);
static void f_glibc(u64 s,Out*o){u32 r[K+1];gl_fill((u32)s,r,K+1);for(int i=0;i<K;i++){EMIT(0,r[i]%1000000);EMIT(1,SC(r[i],31));EMIT(2,(r[i]%1000)*1000+r[i+1]%1000);}}
static void f_msvc(u64 s,Out*o){u32 r[K+1];msvc_fill((u32)s,r,K+1);for(int i=0;i<K;i++){u32 a=r[i],b=r[i+1];u32 ab=a<<15|b,ba=b<<15|a;EMIT(0,ab%1000000);EMIT(1,ba%1000000);EMIT(2,SC(ab,30));EMIT(3,SC(ba,30));EMIT(4,(a*b)%1000000);EMIT(5,(a%1000)*1000+b%1000);EMIT(6,(b%1000)*1000+a%1000);}}
static void f_mt(u64 s,Out*o){MT m;mt_genrand(&m,(u32)s);u32 p=0;for(int i=0;i<K;i++){u32 y=mt_next(&m);EMIT(0,y%1000000);EMIT(1,(y>>1)%1000000);EMIT(2,SC(y,32));EMIT(3,y&0xfffff);
   if(i&1)EMIT(4,(u32)((((p>>5)*67108864.0+(y>>6))/9007199254740992.0)*1000000));p=y;}}
static void f_phplegacy(u64 s,Out*o){MT m;mt_genrand(&m,(u32)s);m.php=1;for(int i=0;i<K;i++){u32 y=mt_next(&m)>>1;EMIT(0,SC(y,31));EMIT(1,y%1000000);}}
static void f_py(u64 s,Out*o){u32 key[2]={(u32)s,(u32)(s>>32)};MT m;mt_array(&m,key,key[1]?2:1);u32 p=0;for(int i=0;i<K;i++){u32 y=mt_next(&m);EMIT(0,y>>12);EMIT(1,y&0xfffff);
   if(i&1)EMIT(2,(u32)((((p>>5)*67108864.0+(y>>6))/9007199254740992.0)*1000000));p=y;}}
static void f_net(u64 s,Out*o){NET g;net_seed(&g,(i32)(u32)s);for(int i=0;i<K;i++){i32 r=net_next(&g);EMIT(0,(u32)(r*(1.0/2147483647)*1000000));EMIT(1,r%1000000);}}
static void f_java(u64 s,Out*o){u64 a=(s^0x5DEECE66DULL)&M48,b=a;for(int i=0;i<K;i++){u32 r=l48(&a)>>17;if(r<2147000000u)EMIT(0,r%1000000);}
   for(int i=0;i<K/2;i++){u64 x=l48(&b)>>22,y=l48(&b)>>21;EMIT(1,(u32)(((x<<27)+y)/9007199254740992.0*1000000));}}
static void f_drand(u64 s,Out*o){u64 a=((s&0xffffffffULL)<<16)|0x330E;for(int i=0;i<K;i++){u64 x=l48(&a);EMIT(0,(u32)(((unsigned __int128)x*1000000)>>48));EMIT(1,(u32)(x>>17)%1000000);}}
static struct{const char*n;Fill f;int nm;const char*m[8];} G[]={
 {"glibc",f_glibc,3,{"rand%1e6","rand scaled (=php rand)","%1000 pair"}},
 {"msvc",f_msvc,7,{"ab%1e6","ba%1e6","ab scaled","ba scaled","a*b%1e6","a,b %1000","b,a %1000"}},
 {"mt",f_mt,5,{"%1e6 (php7 mt_rand)",">>1 %1e6","scaled32","masked20 (numpy randint)","53bit (numpy random)"}},
 {"phplegacy",f_phplegacy,2,{"mt_rand scaled","mt_rand %1e6"}},
 {"python",f_py,3,{"randint (bits20)","masked low20 (ruby)","int(random()*1e6)"}},
 {"dotnet",f_net,2,{"Next(1000000)","Next()%1e6"}},
 {"java",f_java,2,{"nextInt(1000000)","nextDouble*1e6"}},
 {"drand48",f_drand,2,{"drand48*1e6","lrand48%1e6"}}};
static int cmpl(const void*a,const void*b){long x=*(const long*)a,y=*(const long*)b;return (x>y)-(x<y);}
static void test(void){u32 r[5];
 srand(12345);gl_fill(12345,r,5);for(int i=0;i<5;i++)if((u32)rand()!=r[i]){puts("glibc FAIL");exit(1);}
 for(int k=0;k<20000;k++){u32 s=k*2654435761u+7,q[40];gl_fill(s,q,40);srand(s);for(int i=0;i<40;i++)if((u32)rand()!=q[i]){printf("glibc FAIL %u\n",s);exit(1);}}
 puts("glibc: equals native rand() for 20000 seeds incl >2^31");
 msvc_fill(1,r,5);printf("msvc srand(1): %u %u %u %u %u (ref 41 18467 6334 26500 19169)\n",r[0],r[1],r[2],r[3],r[4]);
 MT m;mt_genrand(&m,5489);u32 y=0;for(int i=0;i<10000;i++)y=mt_next(&m);printf("mt19937(5489) 10000th %u (ref 4123659995)\n",y);
 u32 key[4]={0x123,0x234,0x345,0x456};mt_array(&m,key,4);printf("init_by_array first %u (ref 1067595299)\n",mt_next(&m));
 mt_genrand(&m,1);printf("php7 mt_srand(1): %u (ref 895547922)\n",mt_next(&m)>>1);mt_genrand(&m,1);m.php=1;printf("php5 mt_srand(1): %u (ref 1244335972)\n",mt_next(&m)>>1);
 NET g;net_seed(&g,0);printf("dotnet Random(0): %d %d %d (ref 1559595546 1755192844 1649316166)\n",net_next(&g),net_next(&g),net_next(&g));
 static Out o;memset(o.n,0,sizeof o.n);f_java(42,&o);printf("java(42) nextInt: %d %d %d; nextDouble*1e6: %d %d %d\n",o.v[0][0],o.v[0][1],o.v[0][2],o.v[1][0],o.v[1][1],o.v[1][2]);
 memset(o.n,0,sizeof o.n);f_py(42,&o);printf("py seed 42 randint: %d %d %d; int(random*1e6): %d %d %d\n",o.v[0][0],o.v[0][1],o.v[0][2],o.v[2][0],o.v[2][1],o.v[2][2]);
 memset(o.n,0,sizeof o.n);f_mt(42,&o);printf("numpy seed 42 masked: %d %d %d; 53bit: %d %d %d\n",o.v[3][0],o.v[3][1],o.v[3][2],o.v[4][0],o.v[4][1],o.v[4][2]);
 srand48(42);memset(o.n,0,sizeof o.n);f_drand(42,&o);double d=drand48();printf("drand48(42) native %d ours %d\n",(int)(d*1e6),o.v[0][0]);}
int main(int ac,char**av){load(av[1]);if(!strcmp(av[2],"test")){test();return 0;}
 int ms=!strcmp(av[2],"ms");if(ms)K=200;
 /* windows [lo,hi] per season, in seconds or ms */
 static long lo[NS],hi[NS];int act[NS],na=0;long iv[2*NS][2];
 for(int s=1;s<NS;s++){if(ndist[s]<(ms?150:75))continue;long f=ms?1000:1;hi[s]=t0[s]*f+f-1;lo[s]=(t0[s]-(ms?3600:30*86400))*f;act[na++]=s;}
 for(int i=0;i<na;i++){iv[i][0]=lo[act[i]];iv[i][1]=hi[act[i]];}qsort(iv,na,sizeof iv[0],cmpl);
 int ni=0;for(int i=0;i<na;i++){if(ni&&iv[i][0]<=iv[ni-1][1]+1){if(iv[i][1]>iv[ni-1][1])iv[ni-1][1]=iv[i][1];}else{iv[ni][0]=iv[i][0];iv[ni][1]=iv[i][1];ni++;}}
 long total=0;for(int i=0;i<ni;i++)total+=iv[i][1]-iv[i][0]+1;
 printf("# %s mode: %d seasons, %ld distinct seeds, K=%d\n",av[2],na,total,K);
 for(int a=3;a<ac;a++){int gi=-1;for(int i=0;i<8;i++)if(!strcmp(G[i].n,av[a]))gi=i;if(gi<0)continue;int M=G[gi].nm;double T=now();
  static int best[8][NS],cnt[8][NS];static long bseed[8][NS];memset(best,0,sizeof best);memset(cnt,0,sizeof cnt);
  for(int v=0;v<ni;v++){
   #pragma omp parallel
   {Out*o=malloc(sizeof*o);int lb[8][NS]={0};long ls[8][NS];
    #pragma omp for schedule(dynamic,4096)
    for(long s=iv[v][0];s<=iv[v][1];s++){u32 am=0;for(int i=0;i<na;i++){int q=act[i];if(s>=lo[q]&&s<=hi[q])am|=1u<<q;}
     if(!am)continue;memset(o->n,0,sizeof o->n);G[gi].f((u64)s,o);
     for(int j=0;j<M;j++){int h[NS]={0};for(int k=0;k<o->n[j];k++){u32 b=mask[o->v[j][k]]&am;while(b){h[__builtin_ctz(b)]++;b&=b-1;}}
      for(u32 b=am;b;b&=b-1){int q=__builtin_ctz(b);if(h[q]>lb[j][q]){lb[j][q]=h[q];ls[j][q]=s;}}}}
    #pragma omp critical
    for(int j=0;j<M;j++)for(int q=0;q<NS;q++)if(lb[j][q]>best[j][q]){best[j][q]=lb[j][q];bseed[j][q]=ls[j][q];}
    free(o);}}
  for(int j=0;j<M;j++){double me=1e300,tot=0;int mq=0;for(int i=0;i<na;i++){int q=act[i];double e=(double)(hi[q]-lo[q]+1)*tail(best[j][q],K,ndist[q]/1e6);if(e<me){me=e;mq=q;}}
   printf("%s | %s | best: season %d hits %d/%d (chance mean %.2f) seed %ld | expected seeds >= that: %.3g | season16 best %d (mean %.1f)\n",G[gi].n,G[gi].m[j],mq,best[j][mq],K,K*ndist[mq]/1e6,bseed[j][mq],me,best[j][16],K*ndist[16]/1e6);}
  printf("# %s %.0f s\n",G[gi].n,now()-T);fflush(stdout);}}
