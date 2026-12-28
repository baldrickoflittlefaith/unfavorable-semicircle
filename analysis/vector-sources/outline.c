/* gcc -O3 -march=native -shared -fPIC outline.c -o WORK/outline.so -lm      Reads the "d" text of an SVG path, fills it, and describes a mask in circles about its centre. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { double *o; int n,max,*st,ns,maxs; double *m; } P;
static void add(P*p,double x,double y){ if(p->n<p->max){ p->o[2*p->n]=p->m[0]*x+p->m[2]*y+p->m[4]; p->o[2*p->n+1]=p->m[1]*x+p->m[3]*y+p->m[5]; p->n++; } }
static void sub(P*p){ if(p->ns<p->maxs && !(p->ns && p->st[p->ns-1]==p->n)) p->st[p->ns++]=p->n; }
static const char* skip(const char*s){ while(*s && (*s==' '||*s==','||*s=='\n'||*s=='\t'||*s=='\r')) s++; return s; }
static int num(const char**s,double*v){ const char*c=skip(*s); char b[64]; int n=0,dot=0,e=0,dig=0; if(*c=='+'||*c=='-') b[n++]=*c++;
  while(n<60){ if(*c>='0'&&*c<='9'){dig=1;b[n++]=*c++;} else if(*c=='.'&&!dot&&!e){dot=1;b[n++]=*c++;} else if((*c=='e'||*c=='E')&&dig&&!e&&((c[1]>='0'&&c[1]<='9')||((c[1]=='-'||c[1]=='+')&&c[2]>='0'&&c[2]<='9'))){e=1;b[n++]=*c++;if(*c=='-'||*c=='+')b[n++]=*c++;} else break; }
  if(!dig) return 0; b[n]=0; *v=atof(b); *s=c; return 1; }
static int flag(const char**s,double*v){ const char*c=skip(*s); if(*c=='0'||*c=='1'){*v=*c-'0';*s=c+1;return 1;} return 0; }
static void cub(P*p,double a,double b,double c,double d,double e,double f,double g,double h){ int k=10; for(int i=1;i<=k;i++){ double t=(double)i/k,u=1-t; add(p,u*u*u*a+3*u*u*t*c+3*u*t*t*e+t*t*t*g,u*u*u*b+3*u*u*t*d+3*u*t*t*f+t*t*t*h);} }
static void arc(P*p,double x1,double y1,double rx,double ry,double phi,int fa,int fs,double x2,double y2){ rx=fabs(rx);ry=fabs(ry); if(rx==0||ry==0||(x1==x2&&y1==y2)){add(p,x2,y2);return;} double r=phi*M_PI/180,c=cos(r),s=sin(r),dx=(x1-x2)/2,dy=(y1-y2)/2,x=c*dx+s*dy,y=-s*dx+c*dy,l=x*x/(rx*rx)+y*y/(ry*ry); if(l>1){l=sqrt(l);rx*=l;ry*=l;}
  double q=(rx*rx*ry*ry-rx*rx*y*y-ry*ry*x*x)/(rx*rx*y*y+ry*ry*x*x); q=q<0?0:sqrt(q); if(fa==fs)q=-q; double cx=q*rx*y/ry,cy=-q*ry*x/rx,X=c*cx-s*cy+(x1+x2)/2,Y=s*cx+c*cy+(y1+y2)/2,t1=atan2((y-cy)/ry,(x-cx)/rx),t2=atan2((-y-cy)/ry,(-x-cx)/rx),d=t2-t1; if(fs&&d<0)d+=2*M_PI; if(!fs&&d>0)d-=2*M_PI;
  int k=2+(int)(fabs(d)*6); for(int i=1;i<=k;i++){ double t=t1+d*i/k,u=rx*cos(t),v=ry*sin(t); add(p,X+c*u-s*v,Y+s*u+c*v);} }
int flatten(const char*s,double*m,double*out,int max,int*st,int maxs,int*ns){
  P p={out,0,max,st,0,maxs,m}; double x=0,y=0,sx=0,sy=0,lx=0,ly=0,a[7]; char c=0,last=0;
  while(1){ s=skip(s); if(!*s) break; if((*s>='A'&&*s<='Z')||(*s>='a'&&*s<='z')) c=*s++; else if(!c||c=='z'||c=='Z') break;
    char u=c&~32; int r=c&32; double X=r?x:0,Y=r?y:0; int need=u=='M'||u=='L'||u=='T'?2:u=='H'||u=='V'?1:u=='C'?6:u=='S'||u=='Q'?4:u=='A'?7:0,ok=1;
    if(u=='Z'){ x=sx;y=sy; add(&p,x,y); last=u; continue; } if(!need) break;
    for(int i=0;i<need&&ok;i++) ok=(u=='A'&&(i==3||i==4))?flag(&s,a+i):num(&s,a+i); if(!ok) break;
    switch(u){ case 'M': x=X+a[0];y=Y+a[1];sx=x;sy=y;sub(&p);add(&p,x,y);c=r?'l':'L';break; case 'L': x=X+a[0];y=Y+a[1];add(&p,x,y);break; case 'H': x=X+a[0];add(&p,x,y);break; case 'V': y=Y+a[0];add(&p,x,y);break;
      case 'C': cub(&p,x,y,X+a[0],Y+a[1],X+a[2],Y+a[3],X+a[4],Y+a[5]);lx=X+a[2];ly=Y+a[3];x=X+a[4];y=Y+a[5];break;
      case 'S': { double q=(last=='C'||last=='S')?2*x-lx:x,w=(last=='C'||last=='S')?2*y-ly:y; cub(&p,x,y,q,w,X+a[0],Y+a[1],X+a[2],Y+a[3]);lx=X+a[0];ly=Y+a[1];x=X+a[2];y=Y+a[3];break; }
      case 'Q': case 'T': { double q,w,e,f; if(u=='Q'){q=X+a[0];w=Y+a[1];e=X+a[2];f=Y+a[3];} else {q=(last=='Q'||last=='T')?2*x-lx:x;w=(last=='Q'||last=='T')?2*y-ly:y;e=X+a[0];f=Y+a[1];} cub(&p,x,y,x+2*(q-x)/3,y+2*(w-y)/3,e+2*(q-e)/3,f+2*(w-f)/3,e,f);lx=q;ly=w;x=e;y=f;break; }
      case 'A': arc(&p,x,y,a[0],a[1],a[2],(int)a[3],(int)a[4],X+a[5],Y+a[6]);x=X+a[5];y=Y+a[6];break; }
    last=u; }
  *ns=p.ns; return p.n; }
typedef struct { double x; int w; } H;
static int cmp(const void*a,const void*b){ double d=((H*)a)->x-((H*)b)->x; return d<0?-1:d>0; }
/* ORs the filled path into img (N x N); pixel = k*x+ox. odd: even-odd rule */
int fill(const double*q,int n,const int*st,int ns,int odd,double k,double ox,double oy,uint8_t*img,int N){
  int cap=1024,*cnt=calloc(N,4),tot=0; H**row=calloc(N,sizeof(H*)); int*cp=calloc(N,4);
  for(int s=0;s<ns;s++){ int a=st[s],b=s+1<ns?st[s+1]:n; for(int i=a;i<b;i++){ int j=i+1<b?i+1:a; double x0=k*q[2*i]+ox,y0=k*q[2*i+1]+oy,x1=k*q[2*j]+ox,y1=k*q[2*j+1]+oy; if(!(fabs(x0)<1e7&&fabs(y0)<1e7&&fabs(x1)<1e7&&fabs(y1)<1e7)) continue; int w=1; if(y0==y1) continue; if(y0>y1){double t=x0;x0=x1;x1=t;t=y0;y0=y1;y1=t;w=-1;}
      int l=(int)ceil(y0-.5),h=(int)ceil(y1-.5)-1; if(l<0)l=0; if(h>=N)h=N-1; for(int r=l;r<=h;r++){ if(cnt[r]==cp[r]){cp[r]=cp[r]?2*cp[r]:16;row[r]=realloc(row[r],cp[r]*sizeof(H));} row[r][cnt[r]].x=x0+(r+.5-y0)*(x1-x0)/(y1-y0); row[r][cnt[r]++].w=w; } } }
  for(int r=0;r<N;r++){ if(cnt[r]){ qsort(row[r],cnt[r],sizeof(H),cmp); int w=0; for(int i=0;i+1<cnt[r];i++){ w+=row[r][i].w; if(odd?((i+1)&1):w!=0){ int a=(int)ceil(row[r][i].x-.5),b=(int)ceil(row[r][i+1].x-.5)-1; if(a<0)a=0; if(b>=N)b=N-1; for(int c=a;c<=b;c++){img[r*N+c]=1;} } } } free(row[r]); }
  (void)cap; for(int i=0;i<N*N;i++) tot+=img[i]; free(row);free(cnt);free(cp); return tot; }
/* circles about the centre: nr rings up to rmax x sqrt(area), na angles; returns area */
double rings(const uint8_t*g,int N,int nr,int na,double rmax,uint8_t*out,double*cx,double*cy){ double A=0,X=0,Y=0; for(int y=0;y<N;y++)for(int x=0;x<N;x++) if(g[y*N+x]){A++;X+=x;Y+=y;} if(A<1) return 0; X/=A;Y/=A;*cx=X;*cy=Y; double S=sqrt(A);
  for(int i=0;i<nr;i++){ double r=(i+.5)/nr*rmax*S; for(int j=0;j<na;j++){ double t=2*M_PI*j/na; int x=(int)lrint(X+r*cos(t)),y=(int)lrint(Y+r*sin(t)); out[i*na+j]=x>=0&&y>=0&&x<N&&y<N?g[y*N+x]:0; } } return A; }
