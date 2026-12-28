// starts of .NET's Random whose numbers floor(Q*u) fall in allowed sets.  stdin: Q, n, then n lines "place mask"; the first must allow one value.  then lines A B.  argv: added places from, to, least passed
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
static int64_t pw(int64_t a,int64_t e){int64_t r=1;for(a%=M;e;e>>=1,a=a*a%M)if(e&1)r=r*a%M;return r;}
static int64_t A[100000],B[100000];int main(int c,char**v){int Q,n;static int p[20000];static long k[20000];if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d %ld",p+i,k+i)!=2)return 1;int m=0;while(m<100000&&scanf("%ld %ld",A+m,B+m)==2)m++;
 int R=atoi(v[3]),top=0,ta=0;int64_t ts=0;for(int a=atoi(v[1]);a<=atoi(v[2]);a++){int q=__builtin_ctzl(k[0]);int64_t lo=(q*M+Q-1)/Q,hi=((q+1)*M+Q-1)/Q,I=pw(A[a+p[0]],M-2),s=(lo-B[a+p[0]]+M)%M*I%M;
  for(int64_t r=lo;r<hi;r++){int i=1;for(;i<n;i++){int64_t y=(A[a+p[i]]*s+B[a+p[i]])%M*Q/M;if(!((k[i]>>y)&1))break;} if(i>top){top=i;ta=a;ts=s;} if(i>=R)printf("added %d start %ld passes %d of %d\n",a,s,i,n),fflush(stdout); s+=I;s-=s>=M?M:0;}}
 printf("most %d at added %d start %ld\n",top,ta,ts);}
