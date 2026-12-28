// force: if given, only this layout is allowed (to compare a known layout with the one found).
// Evidence of a colour sequence laid out in rows of W with unmarked losses. See CHECKS.txt "THE MEASURE".  gcc -O3 -march=native -ffast-math -shared -fPIC
// x: n x 3 colours. bg: general density of each colour. Classes of forecast: 0 general, 1 previous video, 2 the one before, 3.. offsets in row above, then two rows above.
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NS 4
static const float SG[NS]={1.5f,5.f,15.f,45.f};
static float KN[NS],K2[NS];
static void init(void){for(int s=0;s<NS;s++){KN[s]=1.f/powf(6.2831853f*SG[s]*SG[s],1.5f);K2[s]=-.5f/(SG[s]*SG[s]);}}
// offset groups |d|: 0 | 1 | 2 | 3-4 | 5-8 | 9-16
#define NO 6
static const int OLO[NO]={0,1,2,3,5,9},OHI[NO]={0,1,2,4,8,16};
#define NB 8
// blends 4 to 7 ("deep"): straight above 2 rows, 4 rows, mean of 1 and 2 rows above, mean of 1, 2 and 4 rows above; used only if they have weight
#define NC0 (3+2*NO)
#define NC (NC0+NB)
void density(int n,const float*x,const float*w,float*bg){init(); // leave-one-out mixture of kernels, scale weights w
  for(int i=0;i<n;i++){double t=0;for(int j=0;j<n;j++){if(j==i)continue;float a=x[3*i]-x[3*j],b=x[3*i+1]-x[3*j+1],c=x[3*i+2]-x[3*j+2],d=a*a+b*b+c*c;for(int s=1;s<NS;s++)t+=w[s]*KN[s]*expf(K2[s]*d);}bg[i]=t/(n-1);}}
// blends (classes NC0..): 0 mean of above and left, 1 above + left - above-left, 2 mean of the three above, 3 mean of left and the three above. A missing neighbour removes the blend.
static int blend(const float*x,const int*Hs,int M,int p,int W,int deep,float o[NB][3]){
  int a=p-W-1<0?-1:Hs[(p-W-1)%M],b=p-W<0?-1:Hs[(p-W)%M],c=p-W+1<0?-1:Hs[(p-W+1)%M],l=p-1<0?-1:Hs[(p-1)%M],m=0;
  for(int k=0;k<3;k++){float A=a<0?0:x[3*a+k],B=b<0?0:x[3*b+k],Cc=c<0?0:x[3*c+k],L=l<0?0:x[3*l+k];
    if(b>=0&&l>=0){o[0][k]=.5f*(B+L);m|=1;} if(a>=0&&b>=0&&l>=0){float v=B+L-A;o[1][k]=v<0?0:v>255?255:v;m|=2;} if(a>=0&&b>=0&&c>=0){o[2][k]=(A+B+Cc)/3;m|=4;if(l>=0){o[3][k]=.5f*L+(A+B+Cc)/6;m|=8;}}}
  if(deep){int e=p<2*W?-1:Hs[(p-2*W)%M],g=p<4*W?-1:Hs[(p-4*W)%M];
    if(e>=0){for(int k=0;k<3;k++){o[4][k]=x[3*e+k];if(b>=0)o[6][k]=.5f*(x[3*b+k]+x[3*e+k]);}m|=16;if(b>=0)m|=64;}
    if(g>=0){for(int k=0;k<3;k++){o[5][k]=x[3*g+k];if(b>=0&&e>=0)o[7][k]=(x[3*b+k]+x[3*e+k]+x[3*g+k])/3;}m|=32;if(b>=0&&e>=0)m|=128;}}
  return m;}
static inline float d2(const float*a,const float*b){float x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2];return x*x+y*y+z*z;}
// w[NC*NS] weights (class 0 uses w[0] only). q[r],t[r]: chance of a gap, and of one more loss, in regime r; sw: chance of changing regime
// a class counts only where its neighbour exists; its weight otherwise goes to the others in proportion.
// out: path g (best end state traced back), resp[NC*NS] responsibilities (weighted by the states). returns log2 evidence. pre[i]: log2 forecast of each video
double forward(int n,const float*x,const float*bg,const unsigned char*hid,int W,int G,int KM,int D,int rows,const float*w,const float*q,const float*tl,float sw,double prune,const int*force,int*g,double*resp,float*pre){
  init(); int deep=0;for(int s=0;s<4*NS;s++)deep|=w[(NC0+4)*NS+s]>0; int M=(deep?4*W:2*W)+D+KM+4;
  int*H=malloc((size_t)G*M*sizeof(int)); for(size_t k=0;k<(size_t)G*M;k++)H[k]=-1;
  double*A=calloc(G*2,8),*B=calloc(G*2,8); unsigned char*bk=calloc((size_t)n*G,1); A[0]=A[1]=.5;
  int win=2*W+D+2; float*V=malloc(sizeof(float)*n*NC0);
  float*ks=malloc(sizeof(float)*NS*n); double tot=0; int lo=0,hi=0; float pg[2][64];
  for(int r=0;r<2;r++){pg[r][0]=1-q[r];for(int k=1;k<=KM;k++)pg[r][k]=q[r]*(1-tl[r])*powf(tl[r],k-1);}
  float cs[NC];for(int c=0;c<NC;c++){cs[c]=0;for(int s=0;s<NS;s++)cs[c]+=w[c*NS+s];} cs[0]=w[0];
  if(!rows)for(int c=3;c<NC;c++)cs[c]=0;
  double*num=malloc(G*8);
  for(int i=0;i<n;i++){
    int h=hid&&hid[i]; int j0=i-win<0?0:i-win;
    if(!h){for(int j=j0;j<i;j++){float a=x[3*i]-x[3*j],b=x[3*i+1]-x[3*j+1],c=x[3*i+2]-x[3*j+2],d=a*a+b*b+c*c;for(int s=0;s<NS;s++)ks[j*NS+s]=KN[s]*expf(K2[s]*d);}
      for(int c=1;c<NC0;c++)for(int j=j0;j<i;j++){float v=0;for(int s=0;s<NS;s++)v+=w[c*NS+s]*ks[j*NS+s];V[c*(size_t)n+j]=v;}}
    int nh=hi+(i?KM:0);if(nh>G-1)nh=G-1; double sum=0;
    for(int s=nh;s>=lo;s--){ double b0=0,b1=0,best=-1;int kb=0;
      if(!i){b0=s?0:.5;b1=b0;} else for(int k=0;k<=KM&&s-k>=lo;k++){if(s-k>hi)continue;double a0=A[2*(s-k)],a1=A[2*(s-k)+1];double u0=(a0*(1-sw)+a1*sw)*pg[0][k],u1=(a1*(1-sw)+a0*sw)*pg[1][k];b0+=u0;b1+=u1;if(u0+u1>best){best=u0+u1;kb=k;}}
      if(force&&force[i]!=s)b0=b1=0; B[2*s]=b0;B[2*s+1]=b1;num[s]=0; int*Hs=H+(size_t)s*M; if(b0+b1<=0){bk[(size_t)i*G+s]=0;continue;}
      if(kb)memcpy(Hs,H+(size_t)(s-kb)*M,M*sizeof(int)); int p=i+s; for(int k=1;k<=kb;k++)Hs[(p-k)%M]=-1; bk[(size_t)i*G+s]=kb;
      double e=1;
      if(!h){ double nu=cs[0]*bg[i],de=cs[0]; int v;
        #define AT(q) ((q)<0?-1:Hs[(q)%M])
        if(i>0&&!(hid&&hid[i-1])){nu+=V[1*(size_t)n+i-1];de+=cs[1];} if(i>1&&!(hid&&hid[i-2])){nu+=V[2*(size_t)n+i-2];de+=cs[2];}
        if(rows)for(int r=0;r<2;r++){int pp=p-(r+1)*W; if(pp+D<0)break; for(int o=0;o<NO&&OLO[o]<=D;o++){int c=3+r*NO+o;if(cs[c]<=0)continue;float t=0;int m=0;const float*Vc=V+c*(size_t)n;
            for(int d=OLO[o];d<=OHI[o]&&d<=D;d++){ if((v=AT(pp+d))>=0){t+=Vc[v];m++;} if(d&&(v=AT(pp-d))>=0){t+=Vc[v];m++;} }
            if(m){nu+=t/m;de+=cs[c];}}}
        if(rows&&p>=W){float o[NB][3];int m=blend(x,Hs,M,p,W,deep,o);for(int c=0;c<NB;c++)if(m>>c&1){float z=d2(x+3*i,o[c]),t=0;for(int k=0;k<NS;k++)t+=w[(NC0+c)*NS+k]*KN[k]*expf(K2[k]*z);nu+=t;de+=cs[NC0+c];}}
        e=nu/de; num[s]=nu; }
      Hs[p%M]=h?-1:i; B[2*s]*=e;B[2*s+1]*=e; sum+=B[2*s]+B[2*s+1]; }
    if(resp&&!h)for(int s=lo;s<=nh;s++){double a=(B[2*s]+B[2*s+1])/sum;if(!(a>1e-3)||num[s]<=0)continue;int*Hs=H+(size_t)s*M;int p=i+s,v;double z=a/num[s];resp[0]+=z*cs[0]*bg[i];
        for(int c=1;c<3;c++)if(i>=c&&!(hid&&hid[i-c]))for(int k=0;k<NS;k++)resp[c*NS+k]+=z*w[c*NS+k]*ks[(i-c)*NS+k];
        if(rows)for(int r=0;r<2;r++){int pp=p-(r+1)*W;for(int o=0;o<NO&&OLO[o]<=D;o++){int c=3+r*NO+o,m=0;if(cs[c]<=0)continue;double t[NS]={0,0,0,0};for(int d=-OHI[o];d<=OHI[o];d++){if(abs(d)<OLO[o]||abs(d)>D||pp+d<0)continue;v=Hs[(pp+d)%M];if(v>=0){m++;for(int k=0;k<NS;k++)t[k]+=ks[v*NS+k];}}
            if(m)for(int k=0;k<NS;k++)resp[c*NS+k]+=z*w[c*NS+k]*t[k]/m;}}
        if(rows&&p>=W){int sv=Hs[p%M];Hs[p%M]=-1;float o[NB][3];int m=blend(x,Hs,M,p,W,deep,o);Hs[p%M]=sv;for(int c=0;c<NB;c++)if(m>>c&1){float zz=d2(x+3*i,o[c]);for(int k=0;k<NS;k++)resp[(NC0+c)*NS+k]+=z*w[(NC0+c)*NS+k]*KN[k]*expf(K2[k]*zz);}}}
    tot+=log2(sum); if(pre)pre[i]=log2(sum);
    double mx=0;for(int s=lo;s<=nh;s++){B[2*s]/=sum;B[2*s+1]/=sum;double a=B[2*s]+B[2*s+1];if(a>mx)mx=a;}
    int l2=lo,h2=nh;while(l2<h2&&B[2*l2]+B[2*l2+1]<mx*prune){B[2*l2]=B[2*l2+1]=0;l2++;}while(h2>l2&&B[2*h2]+B[2*h2+1]<mx*prune){B[2*h2]=B[2*h2+1]=0;h2--;}
    lo=l2;hi=h2;double*T=A;A=B;B=T;
  }
  if(g){int s=lo;for(int j=lo;j<=hi;j++)if(A[2*j]+A[2*j+1]>A[2*s]+A[2*s+1])s=j; for(int i=n-1;i>=0;i--){g[i]=s;s-=bk[(size_t)i*G+s];}}
  free(H);free(A);free(B);free(bk);free(V);free(ks);free(num);return tot;}
