// Starts of .NET's Random that give a list of values, faster: only starts whose first number falls in the first value's interval are walked through.
// stdin: Q, n, values (-1 unknown), then lines A B for places 0,1,...   argv: first place, last place, step between clips from, to, most numbers skipped (lost clips), least run to report
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
static int64_t pw(int64_t a,int64_t e){int64_t r=1;for(a%=M;e;e>>=1,a=a*a%M)if(e&1)r=r*a%M;return r;}
#define MX 40000
static int64_t A[MX],B[MX];
int main(int c,char**v){int Q,n;static int L[4000];if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d",L+i)!=1)return 1;
 int m=0;while(m<MX&&scanf("%ld %ld",A+m,B+m)==2)m++;
 int p0=atoi(v[1]),p1=atoi(v[2]),d0=atoi(v[3]),d1=atoi(v[4]),G=atoi(v[5]),R=atoi(v[6]);int64_t E[64];for(int q=0;q<=Q;q++)E[q]=((int64_t)q*M+Q-1)/Q;
 int top=0,tp=0,td=0;int64_t ts=0;
 for(int d=d0;d<=d1;d++)for(int p=p0;p<=p1;p++){ int64_t I=pw(A[p],M-2),lo=E[L[0]],hi=E[L[0]+1];int W=n*(G+1)+1;if(W>200)W=200;if(p+W*d>m)W=(m-p)/d;
  int64_t D[200],V[200];for(int i=1;i<W;i++){D[i]=A[p+i*d]*I%M;V[i]=0;}
  int64_t s0=(lo-B[p]+M)%M*I%M;int g=G+1;int64_t x[8];for(int i=1;i<=g;i++)x[i]=(A[p+i*d]*s0+B[p+i*d])%M;int64_t a1=L[1]>=0?E[L[1]]:0,b1=L[1]>=0?E[L[1]+1]:M;
  for(int64_t r=lo;r<hi;r++){ int hit=0;for(int i=1;i<=g;i++){hit|=(x[i]>=a1&&x[i]<b1)<<i;x[i]+=D[i];x[i]-=x[i]>=M?M:0;}
   if(!hit)continue; int64_t s=(s0+(r-lo)*I)%M; __uint128_t S=(__uint128_t)hit; int k=2; 
   for(;k<n;k++){__uint128_t N=0;for(int i=1;i<W&&i<127;i++)if((S>>i)&1)for(int j=i+1;j<=i+g&&j<W&&j<127;j++){ if(L[k]<0){N|=(__uint128_t)1<<j;continue;} int64_t y=(A[p+j*d]*s+B[p+j*d])%M;if(y>=E[L[k]]&&y<E[L[k]+1])N|=(__uint128_t)1<<j;} if(!N)break;S=N;}
   if(k>top){top=k;tp=p;td=d;ts=s;} if(k>=R||k>=n)printf("place %d start %ld step %d run %d\n",p,s,d,k),fflush(stdout); } }
 fprintf(stderr,"longest run %d at place %d step %d start %ld\n",top,tp,td,ts);}
