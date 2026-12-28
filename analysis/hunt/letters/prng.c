#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;typedef uint32_t u32;
typedef struct{const char*n;u64 a,c,m;int sh,bits;}G;
static G gs[]={{"ansi31",1103515245,12345,1ull<<31,0,31},{"ansi15",1103515245,12345,1ull<<32,16,15},{"msvc",214013,2531011,1ull<<32,16,15},{"NR",1664525,1013904223,1ull<<32,0,32},{"borland",22695477,1,1ull<<32,16,15},{"minstd16807",16807,0,2147483647,0,31},{"minstd48271",48271,0,2147483647,0,31},{"VBrnd",0x43FD43FD,0xC39EC3,1ull<<24,0,24}};
static inline u64 nx(const G*g,u64 s,u64 a,u64 c){u64 v=s*a+c;return (g->m&(g->m-1))?v%g->m:v&(g->m-1);}
static inline u32 ou(const G*g,u64 s){return (s>>g->sh)&((1ull<<g->bits)-1);}
static void jump(const G*g,int k,u64*A,u64*C){u64 a=1,c=0;for(int i=0;i<k;i++){a=nx(g,a,g->a,0);c=nx(g,c,g->a,g->c);}*A=a;*C=c;}
int main(int ac,char**av){int gi=atoi(av[1]);const G*g=&gs[gi];
 if(!strcmp(av[2],"title")){int n=48259;int*t=malloc(4*n);FILE*f=fopen("titles.i32","rb");if(fread(t,4,n,f)!=n)return 1;
  int*pos=malloc(4*1000001);for(int i=0;i<=1000000;i++)pos[i]=-1;int*nxt=malloc(4*n);for(int i=0;i<n;i++){nxt[i]=pos[t[i]];pos[t[i]]=i;}
  int two=g->bits==15;for(int sc=0;sc<2;sc++){u64 best=0,h3=0,h4=0;
   u64 A1,C1;jump(g,1,&A1,&C1);u64 JA[17],JC[17];for(int k=1;k<=16;k++)jump(g,k,&JA[k],&JC[k]);
   for(u64 s=0;s<g->m;s++){
    #define VAL(st) ({u64 o=ou(g,st);int b=g->bits;if(two){o=o<<15|ou(g,nx(g,st,A1,C1));b=30;} (u32)(sc?(o*1000000)>>b:o%1000000);})
    u32 v=VAL(s);if(pos[v]<0)continue;
    for(int k=1;k<=16;k++){u64 q=nx(g,s,JA[k],JC[k]);u32 w=VAL(q);if(pos[w]<0)continue;
      for(int i=pos[v];i>=0;i=nxt[i])for(int j=pos[w];j>=0;j=nxt[j])if(abs(i-j)<=6&&i!=j){int len=2,p=j;u64 z=q;for(;;){z=nx(g,z,JA[k],JC[k]);int r=pos[VAL(z)];while(r>=0&&(abs(r-p)>6||r==p))r=nxt[r];if(r<0)break;p=r;len++;if(len>50)break;}
        if(len>=3)h3++;if(len>=4){h4++;}if(len>best){best=len;}}}}
   printf("%s title %s longest %lu n>=3 %lu n>=4 %lu\n",g->n,sc?"scaled":"mod",best,h3,h4);fflush(stdout);}
 }else{FILE*f=fopen("windows.txt","r");char nm[99];int L;while(fscanf(f,"%98s %d",nm,&L)==2){int x[100],V[5][100];for(int i=0;i<L;i++)if(fscanf(f,"%d",x+i)!=1)return 1;
   int q,nv,K; int mx=0,mn=99;for(int i=0;i<L;i++){if(x[i]>mx)mx=x[i];if(x[i]<mn)mn=x[i];}
   int Q[5];
   if(L==14){nv=5;K=8;for(int i=0;i<L;i++){int c=x[i],d=(c+10)%36;V[0][i]=c;V[1][i]=d;V[2][i]=c;V[3][i]=d;V[4][i]=d<=10?d:d+1;}Q[0]=Q[1]=36;Q[2]=Q[3]=Q[4]=37;}
   else if(L==20){nv=2;K=8;for(int i=0;i<L;i++){V[0][i]=x[i]-26;V[1][i]=(x[i]-26+9)%10;}Q[0]=Q[1]=10;}
   else{nv=2;K=8;for(int i=0;i<L;i++){V[0][i]=x[i]-26;V[1][i]=1-V[0][i];}Q[0]=Q[1]=2;}
   u64 JA[9],JC[9];for(int k=1;k<=8;k++)jump(g,k,&JA[k],&JC[k]);
   for(int sc=0;sc<2;sc++){int best=0;u64 full=0;for(u64 s=0;s<g->m;s++){u64 o=ou(g,s);for(int v=0;v<nv;v++){int qq=Q[v];
      #define M(o) (sc?((o)*qq)>>g->bits:(o)%qq)
      if(M(o)!=V[v][0])continue;for(int k=1;k<=K;k++){u64 z=s;int l=1;while(l<L){z=nx(g,z,JA[k],JC[k]);u64 oo=ou(g,z);if(M(oo)!=V[v][l])break;l++;}if(l>best)best=l;if(l==L)full++;}}}
    printf("%s %s %s longest %d/%d full %lu\n",g->n,nm,sc?"scaled":"mod",best,L,full);fflush(stdout);}}}
}
