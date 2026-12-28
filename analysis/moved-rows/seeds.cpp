// Marks 5: do JALVINSACH's 43 known shifts come from a common random generator?  See CHECKS.txt.
// g++ -O3 -march=native -o WORK/seeds analysis/moved-rows/seeds.cpp ; WORK/seeds GENERATOR FROM TO [plant SEED]
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <ctime>
typedef uint32_t u32; typedef uint64_t u64;
static int T[43]={18,6,15,-15,-8,10,15,-12,5,9,-6,-9,12,24,17,4,22,-18,22,10,-15,-7,-20,1,11,-5,-8,-9,-12,-8,3,2,-12,-8,-17,-16,6,-19,0,-4,7,7,13};
static u64 hit6=0,hit12=0,rules=0; static int bestk=0;
// ---- generators: raw numbers x[0..n), B bits each
struct Msvc{enum{B=15,full=1};static const char*nm(){return "msvc";}static void gen(u64 s,int n,u32*x){u32 a=s;for(int i=0;i<n;i++){a=a*214013u+2531011u;x[i]=(a>>16)&0x7fff;}}};
struct Ansi{enum{B=15,full=1};static const char*nm(){return "ansi";}static void gen(u64 s,int n,u32*x){u32 a=s;for(int i=0;i<n;i++){a=a*1103515245u+12345u;x[i]=(a>>16)&0x7fff;}}};
struct Type0{enum{B=31,full=1};static const char*nm(){return "type0";}static void gen(u64 s,int n,u32*x){u32 a=s;for(int i=0;i<n;i++){a=(a*1103515245u+12345u)&0x7fffffff;x[i]=a;}}};
struct Borl{enum{B=15,full=1};static const char*nm(){return "borland";}static void gen(u64 s,int n,u32*x){u32 a=s;for(int i=0;i<n;i++){a=a*22695477u+1u;x[i]=(a>>16)&0x7fff;}}};
struct Mstd{enum{B=31,full=1};static const char*nm(){return "minstd16807";}static void gen(u64 s,int n,u32*x){u64 a=s%2147483647;for(int i=0;i<n;i++){a=a*16807%2147483647;x[i]=a;}}};
struct Mst2{enum{B=31,full=1};static const char*nm(){return "minstd48271";}static void gen(u64 s,int n,u32*x){u64 a=s%2147483647;for(int i=0;i<n;i++){a=a*48271%2147483647;x[i]=a;}}};
struct Mwc{enum{B=18,full=1};static const char*nm(){return "v8mwc";}static void gen(u64 s,int n,u32*x){u32 a=s;for(int i=0;i<n;i++){a=18273u*(a&0xffff)+(a>>16);x[i]=a&0x3ffff;}}}; // old Math.random: the upper 18 bits depend on this half only
struct Java{enum{B=31,full=0};static const char*nm(){return "java";}static void gen(u64 s,int n,u32*x){u64 m=(1ull<<48)-1,a=(s^0x5DEECE66Dull)&m;for(int i=0;i<n;i++){a=(a*0x5DEECE66Dull+11)&m;x[i]=a>>17;}}};
struct Dr48{enum{B=31,full=0};static const char*nm(){return "drand48";}static void gen(u64 s,int n,u32*x){u64 m=(1ull<<48)-1,a=((s&0xffffffff)<<16)|0x330E;for(int i=0;i<n;i++){a=(a*0x5DEECE66Dull+11)&m;x[i]=a>>17;}}};
struct Glib{enum{B=31,full=0};static const char*nm(){return "glibc";}static u32 C[300][31];static void init(){ // each output as a sum of the 31 starting words
  static u32 r[344+300][31];for(int j=0;j<31;j++)r[j][j]=1;for(int j=0;j<31;j++)for(int i=31;i<34;i++)r[i][j]=r[i-31][j];for(int i=34;i<644;i++)for(int j=0;j<31;j++)r[i][j]=r[i-31][j]+r[i-3][j];for(int i=0;i<300;i++)for(int j=0;j<31;j++)C[i][j]=r[344+i][j];}
 static void gen(u64 s,int n,u32*x){u32 w[31];u64 a=(u32)s?(u32)s:1;int64_t h=(int32_t)a;w[0]=h;for(int j=1;j<31;j++){h=(16807*h)%2147483647;if(h<0)h+=2147483647;w[j]=h;}for(int i=0;i<n;i++){u32 t=0;for(int j=0;j<31;j++)t+=C[i][j]*w[j];x[i]=t>>1;}}};
u32 Glib::C[300][31];
static inline u32 temper(u32 y){y^=y>>11;y^=(y<<7)&0x9d2c5680u;y^=(y<<15)&0xefc60000u;return y^(y>>18);}
static void twist(u32*m,int n,u32*x){ // the first n <= 227 outputs
 for(int i=0;i<n;i++){u32 y=(m[i]&0x80000000u)|(m[i+1]&0x7fffffffu);x[i]=temper(m[i+397]^(y>>1)^((y&1)?0x9908b0dfu:0));}}
struct Mt{enum{B=32,full=0};static const char*nm(){return "mt19937";}static void gen(u64 s,int n,u32*x){u32 m[625];m[0]=s;int k=n+398;for(int i=1;i<k;i++)m[i]=1812433253u*(m[i-1]^(m[i-1]>>30))+i;twist(m,n,x);}};
struct Py{enum{B=32,full=0};static const char*nm(){return "python";}static u32 I[624];static void init(){I[0]=19650218u;for(int i=1;i<624;i++)I[i]=1812433253u*(I[i-1]^(I[i-1]>>30))+i;}
 static void gen(u64 s,int n,u32*x){u32 m[625];memcpy(m,I,sizeof I);u32 key[2]={(u32)s,(u32)(s>>32)};int L=key[1]?2:1,i=1,j=0;for(int k=624;k;k--){m[i]=(m[i]^((m[i-1]^(m[i-1]>>30))*1664525u))+key[j]+j;i++;j++;if(i>=624){m[0]=m[623];i=1;}if(j>=L)j=0;}
  for(int k=623;k;k--){m[i]=(m[i]^((m[i-1]^(m[i-1]>>30))*1566083941u))-i;i++;if(i>=624){m[0]=m[623];i=1;}}m[0]=0x80000000u;twist(m,n,x);}};
u32 Py::I[624];
struct Net{enum{B=31,full=0};static const char*nm(){return "dotnet";}static void gen(u64 s,int n,u32*x){int A[56];int sub=(int)(s&0x7fffffff);int mj=161803398-sub,mk=1;A[55]=mj;A[0]=0;for(int i=1;i<55;i++){int ii=(21*i)%55;A[ii]=mk;mk=mj-mk;if(mk<0)mk+=2147483647;mj=A[ii];}
  for(int k=1;k<5;k++)for(int i=1;i<56;i++){int q=i+30;if(q>=55)q-=55;A[i]=(int)((u32)A[i]-(u32)A[1+q]);if(A[i]<0)A[i]+=2147483647;}
  int a=0,b=21;for(int i=0;i<n;i++){if(++a>=56)a=1;if(++b>=56)b=1;int r=A[a]-A[b];if(r==2147483647)r--;if(r<0)r+=2147483647;A[a]=r;x[i]=r;}}};
// ---- rules: 0 upper bits x N, 1 remainder, 2 two raw numbers for each (doubles), 3 lowest 6 bits by rejection, 4 highest 6 bits by rejection
static const char*RN[]={"scaled","remainder","scaled, two draws each","low bits, rejection","high bits, rejection","scaled and rounded"};
template<class G>static inline int draw(const u32*x,int&p,int end,int rule,int N){
 if(rule==0)return p<end?(int)((u64)x[p++]*N>>G::B):-1; if(rule==5)return p<end?(int)(((u64)x[p++]*N+(1ull<<(G::B-1)))>>G::B):-1; if(rule==1)return p<end?(int)(x[p++]%N):-1; if(rule==2){if(p>=end)return -1;int v=(int)((u64)x[p]*N>>G::B);p+=2;return v;}
 while(p<end){u32 v=rule==3?x[p]&63:x[p]>>(G::B-6);p++;if(v<(u32)N)return v;}return -1;}
template<class G>static void full(u64 seed,int off,int rule,int N,int sg,const int*t,int n,int dir,int need){
 u32 x[227];int m=off+130;if(m>226)m=226;G::gen(seed,m,x);int p=off,a=draw<G>(x,p,m,rule,N),k=1;for(;k<n;k++){int v=draw<G>(x,p,m,rule,N);if(v<0||v-a!=sg*(t[k]-t[0]))break;}
 if(k>=6){hit6++;if(k>=12)hit12++;if(k>bestk||k>=9){if(k>bestk)bestk=k;printf("   %s seed %llu start %d %s N %d sign %d %s: first %d rows agree\n",G::nm(),(unsigned long long)seed,off,RN[rule],N,sg,dir?"from below":"from above",k);fflush(stdout);}}
}
template<class G,int N>struct Loop{static inline void go(u64 s,const u32*x,int off,const int*t,int dir){int a=x[off]%N,b=(int)(x[off+1]%N)-a;if(b==t[1]-t[0]||b==t[0]-t[1]){int sg=b==t[1]-t[0]?1:-1;int c=(int)(x[off+2]%N)-a;if(c==sg*(t[2]-t[0]))full<G>(s,off,1,N,sg,t,43,dir,0);}Loop<G,N+1>::go(s,x,off,t,dir);}};
template<class G>struct Loop<G,62>{static inline void go(u64,const u32*,int,const int*,int){}};
template<class G>static inline void scaled(u64 s,const u32*x,int off,int step,int rule,const int*t,int dir){
 double k=1./(double)(1ull<<G::B);double a=x[off]*k,b=x[off+step]*k-a,c=x[off+2*step]*k-a;int d1=t[1]-t[0],d2=t[2]-t[0];for(int sg=1;sg>-2;sg-=2){double p=sg*b,q=sg*c;
 double n1=d1>0?(d1-1)/61.:(d1-1)/45.,m1=d1>0?(d1+1)/45.:(d1+1)/61.,n2=d2>0?(d2-1)/61.:(d2-1)/45.,m2=d2>0?(d2+1)/45.:(d2+1)/61.;if(p<n1||p>m1||q<n2||q>m2)continue;
 for(int N=45;N<62;N++){int A=(int)((u64)x[off]*N>>G::B),B1=(int)((u64)x[off+step]*N>>G::B);if(B1-A==sg*d1)full<G>(s,off,rule,N,sg,t,43,dir,0);if(rule==0){A=(int)(((u64)x[off]*N+(1ull<<(G::B-1)))>>G::B);B1=(int)(((u64)x[off+step]*N+(1ull<<(G::B-1)))>>G::B);if(B1-A==sg*d1)full<G>(s,off,5,N,sg,t,43,dir,0);}}}}
template<class G>static inline void reject(u64 s,const u32*x,int off,int m,int rule,const int*t,int dir){ for(int N=45;N<62;N++){int p=off,a=draw<G>(x,p,m,rule,N),b=draw<G>(x,p,m,rule,N)-a;int d=t[1]-t[0];if(b!=d&&b!=-d)continue;int sg=b==d?1:-1;int c=draw<G>(x,p,m,rule,N);if(c<0||c-a!=sg*(t[2]-t[0]))continue;full<G>(s,off,rule,N,sg,t,43,dir,0);}}
template<class G>static void run(u64 lo,u64 hi,int rej,int two,double limit){
 int R[43];for(int i=0;i<43;i++)R[i]=T[42-i];time_t t0=time(0);u64 s=lo;int offs=G::full?1:4;u32 x[40];int need=(rej?12:offs+(two?5:2));if(need<3)need=3;
 for(;s<hi;s++){G::gen(s,need,x);for(int o=0;o<offs;o++){Loop<G,45>::go(s,x,o,T,0);scaled<G>(s,x,o,1,0,T,0);if(two)scaled<G>(s,x,o,2,2,T,0);if(rej&&o<4){reject<G>(s,x,o,need,rej,T,0);}}
  if(G::full){Loop<G,45>::go(s,x,0,R,1);scaled<G>(s,x,0,1,0,R,1);}
  if((s&0xfffff)==0&&difftime(time(0),t0)>limit){s++;break;}}
 double seeds=(double)(s-lo),ways=(double)17*2*((G::full?2:1)*3+(two?1:0)+(rej?1:0))*offs;printf("%-12s seeds %llu to %llu (%.3g), %g ways for each: 6 rows agree %llu times (luck about %.0f), 12 rows %llu times; most rows %d; %.0f s\n",G::nm(),(unsigned long long)lo,(unsigned long long)s-1,seeds,ways,(unsigned long long)hit6,seeds*ways/pow(52,5),(unsigned long long)hit12,bestk,difftime(time(0),t0));}
template<class G>static void go(int c,char**v,int rej,int two){u64 lo=strtoull(v[2],0,0),hi=strtoull(v[3],0,0);double lim=c>4&&strcmp(v[4],"plant")?atof(v[4]):1e9;
 if(c>5&&!strcmp(v[4],"plant")){u64 sd=strtoull(v[5],0,0);int rule=atoi(v[6]);u32 x[227];int off=G::full?0:1;G::gen(sd,200,x);int p=off;for(int i=0;i<43;i++)T[i]=25-draw<G>(x,p,200,rule,51);printf("PLANTED %s seed %llu, %s, N 51, turned round:\n",G::nm(),(unsigned long long)sd,RN[rule]);}
 run<G>(lo,hi,rej,two,lim);}
int main(int c,char**v){Glib::init();Py::init();
#define X(K,r,t) if(!strcmp(v[1],K::nm()))go<K>(c,v,r,t);
X(Msvc,0,0)X(Ansi,0,0)X(Type0,0,0)X(Borl,0,0)X(Mstd,0,0)X(Mst2,0,0)X(Mwc,0,0)X(Java,0,1)X(Dr48,0,0)X(Glib,0,0)X(Mt,3,1)X(Py,4,1)X(Net,0,0)}
