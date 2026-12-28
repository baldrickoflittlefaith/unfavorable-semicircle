#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
typedef uint32_t u32; typedef uint64_t u64; typedef int32_t i32;
#define NS 27
static u32 mask[1000000]; static int ndist[NS]; static long t0[NS];
static void load(const char*p){FILE*f=fopen(p,"r");if(!f)exit(1);int s,n;long t;while(fscanf(f,"%d %ld %d",&s,&t,&n)==3){if(!t0[s]||t<t0[s])t0[s]=t;if(!(mask[n]>>s&1)){mask[n]|=1u<<s;ndist[s]++;}}fclose(f);}
static double now(void){struct timespec a;clock_gettime(CLOCK_MONOTONIC,&a);return a.tv_sec+a.tv_nsec*1e-9;}
/* P(Bin(K,p)>=h) */
static double tail(int h,int K,double p){if(h<=0)return 1;if(h>K)return 0;double l=lgamma(K+1)-lgamma(h+1)-lgamma(K-h+1)+h*log(p)+(K-h)*log1p(-p),t=exp(l),s=t;for(int k=h;k<K;k++){t*=(double)(K-k)/(k+1)*p/(1-p);s+=t;if(t<s*1e-12)break;}return s>1?1:s;}
