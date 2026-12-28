// starts of .NET's Random for which given pairs of clips have equal numbers floor(Q*u).  stdin: Q, n, n lines "i j", then A B.  argv: added places from, to, least pairs
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
static int64_t A[100000],B[100000];int main(int c,char**v){int Q,n;static int p[5000],q[5000];if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d %d",p+i,q+i)!=2)return 1;int m=0;while(m<100000&&scanf("%ld %ld",A+m,B+m)==2)m++;
 int R=atoi(v[3]),top=0,ta=0;int64_t ts=0;for(int a=atoi(v[1]);a<=atoi(v[2]);a++){int64_t x=B[a+p[0]],y=B[a+q[0]],dx=A[a+p[0]],dy=A[a+q[0]],w=M/Q+1;
  for(int64_t s=0;s<M;s++){int64_t d=x-y;if(d<w&&-d<w&&x*Q/M==y*Q/M){int i=1;for(;i<n;i++){int64_t e=(A[a+p[i]]*s+B[a+p[i]])%M*Q/M,f=(A[a+q[i]]*s+B[a+q[i]])%M*Q/M;if(e!=f)break;} if(i>top){top=i;ta=a;ts=s;} if(i>=R)printf("added %d start %ld pairs %d of %d\n",a,s,i,n),fflush(stdout);}
   x+=dx;x-=x>=M?M:0;y+=dy;y-=y>=M?M:0;}}
 printf("most %d at added %d start %ld\n",top,ta,ts);}
