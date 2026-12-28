/* Which filters (8 LAR numbers) suit a held block, whatever the pulses are? The excitation is taken as noise with one loudness per sub-block, so the block is Gaussian and its likelihood can be worked out.
   Included by solve.cpp. */
static const int RW=128;
struct LarProb{ int rows; const float*Phi; const float*y; }; /* Phi rows x 160, y rows */
static double larlik(const LarProb&L,const int*c,const float*amp,const St&S,const float*Cq){
  w L1[8]; for(int i=0;i<8;i++)L1[i]=LT[i][c[i]]; static const int st[5]={0,13,27,40,160}; int R_=L.rows;
  alignas(64) static thread_local float Sm[160][176],v[9][176],ms[176]; memset(v,0,sizeof v); memset(ms,0,sizeof ms); for(int i=0;i<9;i++)v[i][160]=S.v[i]/32768.f; ms[160]=S.msr/32768.f;
  for(int z=0;z<4;z++){ float r[8]; rpfl(S.lar,L1,z,r); for(int k=st[z];k<st[z+1];k++){ alignas(64) float s[176]; memset(s,0,sizeof s); s[k]=amp[k/40]; int hi=(k+16)/16*16;
      for(int i=8;i--;){ float a=r[i]; float*vi=v[i],*vn=v[i+1]; for(int t=0;t<hi;t++){ s[t]-=a*vi[t]; vn[t]=vi[t]+a*s[t]; } s[160]-=a*vi[160]; vn[160]=vi[160]+a*s[160]; }
      memcpy(v[0],s,sizeof s); for(int t=0;t<hi;t++)ms[t]=s[t]+(opt==2?0.f:.85998535f)*ms[t]; ms[160]=s[160]+(opt==2?0.f:.85998535f)*ms[160]; for(int t=0;t<160;t++)Sm[k][t]=t<hi?2*ms[t]:0; Sm[k][160]=2*ms[160]; } }
  alignas(64) static thread_local float G[RW][160],Cc[RW][RW]; float d[RW];
  for(int i=0;i<R_;i++){ alignas(64) float g[176]; memset(g,0,sizeof g); const float*p=L.Phi+i*160; for(int k=0;k<160;k++){ __m512 a=_mm512_set1_ps(p[k]); int hi=(k+16)/16*16; for(int t=0;t<hi;t+=16)_mm512_store_ps(g+t,_mm512_fmadd_ps(a,_mm512_load_ps(Sm[k]+t),_mm512_load_ps(g+t))); g[160]+=p[k]*Sm[k][160]; } memcpy(G[i],g,640); d[i]=L.y[i]-g[160]; }
  for(int i=0;i<R_;i++)for(int j=0;j<=i;j++){ __m512 a=_mm512_setzero_ps(); for(int t=0;t<160;t+=16)a=_mm512_fmadd_ps(_mm512_load_ps(G[i]+t),_mm512_load_ps(G[j]+t),a); Cc[i][j]=_mm512_reduce_add_ps(a)+Cq[i*RW+j]; }
  double ld=0,e=0; for(int i=0;i<R_;i++){ for(int j=0;j<=i;j++){ float x=Cc[i][j]; const float*a=Cc[i],*b=Cc[j]; __m512 z=_mm512_setzero_ps(); int t=0; for(;t+16<=j;t+=16)z=_mm512_fmadd_ps(_mm512_loadu_ps(a+t),_mm512_loadu_ps(b+t),z); x-=_mm512_reduce_add_ps(z); for(;t<j;t++)x-=a[t]*b[t]; if(i==j){ Cc[i][i]=sqrtf(std::max(x,1e-14f)); } else Cc[i][j]=x/Cc[j][j]; }
    float x=d[i]; for(int t=0;t<i;t++)x-=Cc[i][t]*d[t]; d[i]=x/Cc[i][i]; e+=d[i]*d[i]; ld+=2*log(Cc[i][i]); }
  return e+ld; }
extern "C" {
/* st: nst possible states. chains x 8 LAR numbers; the loudness of each sub-block is sampled too. start: keep the LAR fixed and only fit the loudness */
void lars(const float*Phi,const float*y,const float*N,const float*q,int rows,const St*st,int nst,int chains,int steps,double Thot,double Tend,uint64_t seed,const int*start,int*out,double*eo,float*ao){
  init(); R=seed*0x9E3779B97F4A7C15ull+777; for(int i=0;i<9;i++)rn(); LarProb L{rows,Phi,y}; static thread_local float Cq[RW*RW]; memset(Cq,0,sizeof Cq); for(int i=0;i<rows;i++)for(int j=0;j<=i;j++){ float a=0; for(int t=0;t<160;t++)a+=Phi[i*160+t]*q[t]*Phi[j*160+t]; Cq[i*RW+j]=a+(i==j?N[i]:0); }
  std::vector<int> P(chains*8); std::vector<float> A(chains*4); std::vector<double> e(chains); std::vector<int> sx(chains);
  for(int c=0;c<chains;c++){ sx[c]=c%nst; for(int i=0;i<8;i++)P[c*8+i]=start?start[i]:MX[i]/4+rn()%(MX[i]/2); for(int j=0;j<4;j++)A[c*4+j]=pow(2,-7+(int)(rn()%6)); e[c]=larlik(L,&P[c*8],&A[c*4],st[sx[c]],Cq); }
  for(int k=0;k<steps;k++){ double T=std::max(Tend,Thot*pow(Tend/Thot,k/(.7*steps))); for(int c=0;c<chains;c++){ int p[8]; float a[4]; memcpy(p,&P[c*8],32); memcpy(a,&A[c*4],16);
      if(!start&&rn()%5){ int m=1+rn()%2; while(m--){int i=rn()%8; int r=std::max(1,MX[i]/(T>2?6:16)); p[i]=cl(p[i]+((rn()&1)?1:-1)*(1+(int)(rn()%r)),MX[i]);} } if(start||rn()%4==0){ int j=rn()%4; float f=pow(2,(ru()-.5)*3); a[j]=std::min(2.f,std::max(1e-4f,a[j]*f)); if(rn()%3==0)a[rn()%4]*=f; }
      double f=larlik(L,p,a,st[sx[c]],Cq); if(f<e[c]||ru()<exp((e[c]-f)/(2*T))){ e[c]=f; memcpy(&P[c*8],p,32); memcpy(&A[c*4],a,16);} }
    if(k%20==19&&k<steps*.8) for(int c=0;c<chains;c++){ int o=rn()%chains; if(e[o]<e[c]&&ru()>exp((e[o]-e[c])/(2*T)*.5)){ e[c]=e[o]; memcpy(&P[c*8],&P[o*8],32); memcpy(&A[c*4],&A[o*4],16); sx[c]=sx[o]; } } }
  memcpy(out,P.data(),chains*32); memcpy(eo,e.data(),chains*8); memcpy(ao,A.data(),chains*16); }
}
