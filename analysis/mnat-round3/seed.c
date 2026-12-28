// which starts of .NET's Random give a list of values 0..Q-1, one number each?  stdin: Q, n, n values (-1 unknown); then AB file lines A B.  argv: first and last place
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
int main(int c,char**v){int Q,n;int64_t A[4000],B[4000];int L[4000];if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d",L+i)!=1)return 1;
 int m=0;while(m<4000&&scanf("%ld %ld",A+m,B+m)==2)m++;
 for(int s=atoi(v[1]);s<=atoi(v[2]);s++){int64_t lo[4000],hi[4000];for(int i=0;i<n;i++){lo[i]=((int64_t)L[i]*M+Q-1)/Q;hi[i]=((int64_t)(L[i]+1)*M+Q-1)/Q;}
  int need=0;for(int i=0;i<n;i++)need+=L[i]>=0;int best=0;int64_t bs=0;
  int f=0;while(L[f]<0)f++;int64_t a=A[s+f],x=B[s+f];
  for(int64_t seed=0;seed<M;seed++){ if(x>=lo[f]&&x<hi[f]){int h=1,miss=0;for(int i=f+1;i<n&&miss<3;i++)if(L[i]>=0){int64_t y=(A[s+i]*seed+B[s+i])%M;if(y>=lo[i]&&y<hi[i])h++;else miss++;}
     if(h>best){best=h;bs=seed;} if(h>=need-2)printf("place %d start %ld gives %d of %d\n",s,seed,h,need),fflush(stdout);} x+=a;x-=x>=M?M:0;}
  fprintf(stderr,"place %d best run %d start %ld\n",s,best,bs);}
}
