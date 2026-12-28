/* scalar generators. MT19937 */
typedef struct{u32 s[624];int i;int php;} MT;
static void mt_genrand(MT*m,u32 s){m->s[0]=s;for(int i=1;i<624;i++)m->s[i]=1812433253U*(m->s[i-1]^(m->s[i-1]>>30))+i;m->i=624;m->php=0;}
static void mt_array(MT*m,const u32*key,int len){static u32 base[624];static int have=0;
 #pragma omp critical
 {if(!have){MT b;mt_genrand(&b,19650218U);memcpy(base,b.s,sizeof base);have=1;}}
 memcpy(m->s,base,sizeof base);int i=1,j=0;u32*s=m->s;
 for(int k=624>len?624:len;k;k--){s[i]=(s[i]^((s[i-1]^(s[i-1]>>30))*1664525U))+key[j]+j;i++;j++;if(i>=624){s[0]=s[623];i=1;}if(j>=len)j=0;}
 for(int k=623;k;k--){s[i]=(s[i]^((s[i-1]^(s[i-1]>>30))*1566083941U))-i;i++;if(i>=624){s[0]=s[623];i=1;}}
 s[0]=0x80000000U;m->i=624;m->php=0;}
static inline u32 mt_next(MT*m){u32*s=m->s;if(m->i>=624){for(int k=0;k<624;k++){u32 u=s[k],v=s[(k+1)%624],y=(u&0x80000000U)|(v&0x7fffffffU);s[k]=s[(k+397)%624]^(y>>1)^(((m->php?u:v)&1)?0x9908b0dfU:0);}m->i=0;}
 u32 y=s[m->i++];y^=y>>11;y^=(y<<7)&0x9d2c5680U;y^=(y<<15)&0xefc60000U;y^=y>>18;return y;}
/* glibc TYPE_3 */
static void gl_fill(u32 seed,u32*o,int n){u32 r[344+4096];if(!seed)seed=1;r[0]=seed;int64_t w=(i32)seed;for(int i=1;i<31;i++){w=(16807*w)%2147483647;if(w<0)w+=2147483647;r[i]=w;}
 for(int i=31;i<34;i++)r[i]=r[i-31];for(int i=34;i<344+n;i++)r[i]=r[i-31]+r[i-3];for(int i=0;i<n;i++)o[i]=r[344+i]>>1;}
static void msvc_fill(u32 h,u32*o,int n){for(int i=0;i<n;i++){h=h*214013u+2531011u;o[i]=(h>>16)&0x7fff;}}
/* .NET Framework System.Random */
typedef struct{i32 a[56];int i,p;} NET;
static void net_seed(NET*g,i32 seed){const i32 MB=2147483647;i32 sub=seed==INT32_MIN?MB:abs(seed);i32 mj=161803398-sub,mk=1;g->a[55]=mj;
 for(int i=1;i<55;i++){int ii=(21*i)%55;g->a[ii]=mk;mk=mj-mk;if(mk<0)mk+=MB;mj=g->a[ii];}
 for(int k=1;k<5;k++)for(int i=1;i<56;i++){g->a[i]-=g->a[1+(i+30)%55];if(g->a[i]<0)g->a[i]+=MB;}g->i=0;g->p=21;}
static inline i32 net_next(NET*g){const i32 MB=2147483647;if(++g->i>=56)g->i=1;if(++g->p>=56)g->p=1;i32 r=g->a[g->i]-g->a[g->p];if(r==MB)r--;if(r<0)r+=MB;g->a[g->i]=r;return r;}
/* 48-bit LCG: Java Random and drand48 */
#define M48 ((1ULL<<48)-1)
static inline u64 l48(u64 *s){*s=(*s*0x5DEECE66DULL+0xB)&M48;return *s;}
