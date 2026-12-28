// 1f: starts that put a clip's dots at numbers a+p*j (column, row or row, column).  stdin: ndots, places (row*50+column), then lines A B.  argv: last a, least dots
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define M 2147483647LL
static int64_t pw(int64_t a,int64_t e){int64_t r=1;for(a%=M;e;e>>=1,a=a*a%M)if(e&1)r=r*a%M;return r;}
static int64_t A[400],B[400];
int main(int c,char**v){int n;int P[20];char S[2500]={0};if(scanf("%d",&n)!=1)return 1;for(int i=0;i<n;i++){if(scanf("%d",P+i)!=1)return 1;S[P[i]]=1;}int m=0;while(m<400&&scanf("%ld %ld",A+m,B+m)==2)m++;
 int la=atoi(v[1]),need=atoi(v[2]);int top=0;long tot=0;char tx[200]="";
 for(int o=0;o<2;o++)for(int a=0;a<=la;a++){int q0=o?P[0]/50:P[0]%50,q1=o?P[0]%50:P[0]/50;int64_t I=pw(A[a],M-2),lo=(q0*M+49)/50,hi=((q0+1)*M+49)/50,l1=(q1*M+49)/50,h1=((q1+1)*M+49)/50,s0=(lo-B[a]+M)%M*I%M,y=(A[a+1]*s0+B[a+1])%M,D=A[a+1]*I%M;
  for(int64_t r=lo;r<hi;r++){ if(y>=l1&&y<h1){int64_t s=(s0+(r-lo)*I)%M;int8_t z[220];memset(z,-1,220);tot++;
     #define Z(k) (z[k]<0?(z[k]=(A[k]*s+B[k])%M*50/M):z[k])
     for(int p=2;p<=8;p++){int h=1;for(int j=-9;j<=9;j++){int k=a+p*j;if(!j||k<0||k>210)continue;int u=Z(k),w=Z(k+1);h+=S[o?u*50+w:w*50+u];}
      if(h>top){top=h;sprintf(tx,"a %d step %d order %s start %ld",a,p,o?"row,column":"column,row",s);} if(h>=need)printf("HIT %d of %d: a %d step %d order %d start %ld\n",h,n,a,p,o,s);} }
   y+=D;y-=y>=M?M:0;}}
 printf("starts tried %ld, most dots %d of %d (%s)\n",tot,top,n,tx);}
