// As seed3.c for any depth: makes A and B itself, for the four overflow variants.  stdin: Q, n, values.  4 x 55 lines "A B" follow (variants.py 55).  argv: first place, last place, step of the place, least run, ring width around each place
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define M 2147483647LL
static int64_t pw(int64_t a,int64_t e){int64_t r=1;for(a%=M;e;e>>=1,a=a*a%M)if(e&1)r=r*a%M;return r;}
static int L[1000];static int64_t *A,*B[4];
int main(int c,char**v){int Q,n;if(scanf("%d %d",&Q,&n)!=2)return 1;for(int i=0;i<n;i++)if(scanf("%d",L+i)!=1)return 1;long p0=atol(v[1]),p1=atol(v[2]),st=atol(v[3]);int R=atoi(v[4]),rg=atoi(v[5]);long T=p1+n+rg+60;
 A=malloc(T*8);for(int q=0;q<4;q++){B[q]=malloc(T*8);for(int i=0;i<55;i++)if(scanf("%ld %ld",A+i,B[q]+i)!=2)return 1;for(long i=55;i<T;i++){B[q][i]=(B[q][i-55]-B[q][i-34]+M)%M;if(!q)A[i]=(A[i-55]-A[i-34]+M)%M;}}
 int64_t E[128];for(int q=0;q<=Q;q++)E[q]=((int64_t)q*M+Q-1)/Q;int top=0,tq=0;long tp=0;int64_t ts=0;long tot=0;
 for(long pc=p0;pc<=p1;pc+=st)for(long p=pc-rg;p<=pc+rg;p++){if(p<0)continue;int64_t I=pw(A[p],M-2),lo=E[L[0]],N=E[L[0]+1]-lo,l1=E[L[1]],w=E[L[1]+1]-l1,D=A[p+1]*I%M;
  int64_t a=0,al=0,b=0,be=0,t=0,x=0;while(!a||!b){t++;x+=D;x-=x>=M?M:0;if(!a&&x<w){a=t;al=x;}if(!b&&M-x<w){b=t;be=M-x;}if(t>N)break;} if(!a)a=N+1;if(!b)b=N+1;
  for(int q=0;q<4;q++){int64_t s0=(lo-B[q][p]+M)%M*I%M,z=((A[p+1]*s0+B[q][p+1]-l1)%M+M)%M,r=0;while(r<N&&z>=w){r++;z+=D;z-=z>=M?M:0;}
  while(r<N){tot++;int64_t s=(s0+(r%M)*I)%M;int k=2;for(;k<n;k++){if(L[k]<0)continue;int64_t y=(A[p+k]*s+B[q][p+k])%M;if(y<E[L[k]]||y>=E[L[k]+1])break;}
    if(k>top){top=k;tp=p;tq=q;ts=s;} if(k>=R)printf("place %ld start %ld variant %d run %d\n",p,s,q,k),fflush(stdout);
    int u=z+al<w,g=z-be>=0;if(u&&(!g||a<b)){r+=a;z+=al;}else if(g){r+=b;z-=be;}else{r+=a+b;z+=al-be;}}}}
 printf("longest run %d at place %ld variant %d start %ld; starts tried %ld\n",top,tp,tq,ts,tot);}
