// 1l: the title is number kt of a start; which of 60 numbers gives the letter (Q kinds)?  sums and squares by video
#include <stdint.h>
#include <string.h>
#define M 2147483647LL
#define K 60
void score(int n,int Q,const int64_t*t,const int64_t*x,const int64_t*A,const int64_t*B,int kt,int64_t I,double*T,double*V){
  for(int i=0;i<n;i++){int64_t lo=(t[i]*M+999999)/1000000,hi=((t[i]+1)*M+999999)/1000000,s=((lo-B[kt]+M)%M)*I%M,v[K],d[K],xl=(x[i]*M+Q-1)/Q,xh=((x[i]+1)*M+Q-1)/Q;int32_t c[K]={0};
    for(int k=0;k<K;k++){v[k]=(A[k]*s+B[k])%M;d[k]=A[k]*I%M;}
    for(int64_t r=lo;r<hi;r++)for(int k=0;k<K;k++){c[k]+=(v[k]>=xl)&(v[k]<xh);v[k]+=d[k];v[k]-=v[k]>=M?M:0;}
    for(int k=0;k<K;k++){double e=c[k]-(double)(hi-lo)/Q;T[k]+=e;V[k]+=e*e;}}}
