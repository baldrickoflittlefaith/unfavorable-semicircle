// text.c: beam search for the most likely text. LM: letters after the 5 before them, with back-off, from a training file. Argument: training file. Then on stdin, any number of times: n, error, beam, n heights; on stdout: score, n letters.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define O 6
#define H (1u<<26)
static uint32_t *K,*Cn; static float lpu[256];
static uint32_t hs(const uint8_t*p,int n){uint64_t h=1469598103934665603ULL+n;for(int i=0;i<n;i++)h=(h^p[i])*1099511628211ULL;h^=h>>29;h*=0x9E3779B97F4A7C15ULL;return (uint32_t)(h>>32);}
static uint32_t*slot(const uint8_t*p,int n){uint32_t h=hs(p,n),i=h&(H-1),k=h|1;while(K[i]&&K[i]!=k)i=(i+1)&(H-1);return K[i]?&Cn[i]:(K[i]=k,&Cn[i]);}
static uint32_t get(const uint8_t*p,int n){uint32_t h=hs(p,n),i=h&(H-1),k=h|1;while(K[i]&&K[i]!=k)i=(i+1)&(H-1);return K[i]?Cn[i]:0;}
static float prob(const uint8_t*c,uint8_t x){ // c: last O-1 letters
 uint8_t b[O+1];memcpy(b,c,O-1);b[O-1]=x;double p=lpu[x];for(int n=1;n<O;n++){uint32_t t=get(b+O-1-n,n);t=t&0x7fffffff;if(!t)break;/*contexts counted with x slot*/uint32_t q=get(b+O-1-n,n+1);double l=t/(t+4.0);p=(1-l)*p+l*q/t;}return p;}
typedef struct{float s;int back;uint8_t c[O-1];uint8_t x;}N;
static int cmp(const void*a,const void*b){float d=((N*)b)->s-((N*)a)->s;return d>0?1:d<0?-1:0;}
int main(int ac,char**v){setvbuf(stdin,0,_IOFBF,1<<16);K=calloc(H,4);Cn=calloc(H,4);FILE*f=fopen(v[1],"rb");fseek(f,0,2);long L=ftell(f);rewind(f);uint8_t*t=malloc(L);fread(t,1,L,f);fclose(f);
 double tot=0;static double u[256];for(long i=O;i<L;i++){u[t[i]]++;tot++;for(int n=1;n<=O;n++)(*slot(t+i-n+1,n))++;}
 int al[256],na=0;for(int i=0;i<256;i++){lpu[i]=(u[i]+.1)/(tot+25);if(u[i]>20)al[na++]=i;}
 int n,B;float sg;while(fread(&n,4,1,stdin)==1){fread(&sg,4,1,stdin);fread(&B,4,1,stdin);float*o=malloc(4L*n);fread(o,4,n,stdin);
 N**h=malloc(n*sizeof*h);int*hn=malloc(n*4);N st={0};memset(st.c,' ',O-1);N*pv=&st;int pn=1;N*cand=malloc(sizeof(N)*B*200);
 for(int i=0;i<n;i++){int m=0;for(int a=0;a<na;a++){int x=al[a];float d=(o[i]-x)/sg;if(fabsf(d)>4.2f&&na>60)continue;float e=-.5f*d*d;for(int j=0;j<pn;j++){N q;q.s=pv[j].s+e+logf(prob(pv[j].c,x));q.back=j;q.x=x;memcpy(q.c,pv[j].c+1,O-2);q.c[O-2]=x;cand[m++]=q;}}
  if(!m){for(int j=0;j<pn;j++){N q=pv[j];q.back=j;q.x='?';q.s-=12;memmove(q.c,q.c+1,O-2);q.c[O-2]=' ';cand[m++]=q;}}
  qsort(cand,m,sizeof(N),cmp);// merge equal contexts
  h[i]=malloc(sizeof(N)*B);int k=0;for(int j=0;j<m&&k<B;j++){int dup=0;for(int r=0;r<k;r++)if(!memcmp(h[i][r].c,cand[j].c,O-1)){dup=1;break;}if(!dup)h[i][k++]=cand[j];}hn[i]=k;pv=h[i];pn=k;}
 char*r=malloc(n+1);int j=0;for(int i=n-1;i>=0;i--){r[i]=h[i][j].x;j=h[i][j].back;}float sc=h[n-1][0].s/n;fwrite(&sc,4,1,stdout);fwrite(r,1,n,stdout);fflush(stdout);for(int i=0;i<n;i++)free(h[i]);free(h);free(hn);free(cand);free(o);free(r);}}
