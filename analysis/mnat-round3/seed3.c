// As seed2.c without skipped numbers, about 30 times faster: the starts that give the first two values are stepped through directly (three-gap rule).
// stdin: Q, n, values (-1 unknown; the first two must be known), lines A B.  argv: first place, last place, step from, step to, least run to print
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
static int64_t pw(int64_t a,int64_t e){int64_t r=1;for(a%=M;e;e>>=1,a=a*a%M)if(e&1)r=r*a%M;return r;}
#define MX 200000
static int64_t A[MX],B[MX];static int L[100000];
int main(int c,char**v){int Q,n;if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d",L+i)!=1)return 1;int m=0;while(m<MX&&scanf("%ld %ld",A+m,B+m)==2)m++;
 int p0=atoi(v[1]),p1=atoi(v[2]),d0=atoi(v[3]),d1=atoi(v[4]),R=atoi(v[5]);int64_t E[64];for(int q=0;q<=Q;q++)E[q]=((int64_t)q*M+Q-1)/Q;int top=0,tp=0,td=0;int64_t ts=0;long tot=0;
 for(int d=d0;d<=d1;d++)for(int p=p0;p<=p1;p++){ if(p+d>=m)break;int64_t I=pw(A[p],M-2),lo=E[L[0]],N=E[L[0]+1]-lo,l1=E[L[1]],w=E[L[1]+1]-l1,D=A[p+d]*I%M,s0=(lo-B[p]+M)%M*I%M,y=((A[p+d]*s0+B[p+d]-l1)%M+M)%M;
  int64_t a=0,al=0,b=0,be=0,t=0,x=0;while(!a||!b){t++;x+=D;x-=x>=M?M:0;if(!a&&x<w){a=t;al=x;}if(!b&&M-x<w){b=t;be=M-x;}if(t>N)break;} if(!a)a=N+1;if(!b)b=N+1;
  int64_t r=0,z=y;while(r<N&&z>=w){r++;z+=D;z-=z>=M?M:0;}
  while(r<N){ tot++;int64_t s=(s0+(r%M)*I)%M;int k=2;for(;k<n&&p+(long)k*d<m;k++){if(L[k]<0)continue;int64_t q=(A[p+k*d]*s+B[p+k*d])%M;if(q<E[L[k]]||q>=E[L[k]+1])break;}
    if(k>top){top=k;tp=p;td=d;ts=s;} if(k>=R)printf("place %d start %ld step %d run %d\n",p,s,d,k),fflush(stdout);
    int u=z+al<w,g=z-be>=0; if(u&&(!g||a<b)){r+=a;z+=al;}else if(g){r+=b;z-=be;}else{r+=a+b;z+=al-be;} } }
 printf("longest run %d at place %d step %d start %ld; starts tried %ld\n",top,tp,td,ts,tot);}
