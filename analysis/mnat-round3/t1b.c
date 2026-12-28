// for every video and every start that its title leaves (title = number kt): which of 60 numbers give the dot's column, which its row.  T sums the pairs, V the squares by video.
#include <stdint.h>
#include <string.h>
#define M 2147483647LL
#define K 60
void score(int n,const int64_t*t,const int64_t*x,const int64_t*y,const int64_t*A,const int64_t*B,int kt,int64_t I,double*T,double*V){
  static double c[K][K]; int64_t H[2*K];
  for(int i=0;i<n;i++){ memset(c,0,sizeof c); int64_t lo=(t[i]*M+999999)/1000000,hi=((t[i]+1)*M+999999)/1000000;
    int64_t s=((lo-B[kt]+M)%M)*I%M,v[K],d[K],xl=(x[i]*M+49)/50,xh=((x[i]+1)*M+49)/50,yl=(y[i]*M+49)/50,yh=((y[i]+1)*M+49)/50;
    for(int k=0;k<K;k++){v[k]=(A[k]*s+B[k])%M;d[k]=A[k]*I%M;}
    for(int64_t r=lo;r<hi;r++){ int a=0,b=0,X[K],Y[K];
      for(int k=0;k<K;k++){ X[a]=k;a+=v[k]>=xl&&v[k]<xh; Y[b]=k;b+=v[k]>=yl&&v[k]<yh; v[k]+=d[k]; v[k]-=v[k]>=M?M:0; }
      for(int i1=0;i1<a;i1++)for(int j=0;j<b;j++)c[X[i1]][Y[j]]++; }
    for(int a=0;a<K;a++)for(int b=0;b<K;b++){T[a*K+b]+=c[a][b];V[a*K+b]+=c[a][b]*c[a][b];} } }
