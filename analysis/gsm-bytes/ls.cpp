/* Exact step for one sub-block: with the filter and everything before it given, the sound of a sub-block is linear in its 13 pulses. For each lag, gain and grid the best pulses are found by least squares,
   one combination is drawn by its likelihood at temperature T, then the size and the 8-level pulses are drawn in the same way, pulse by pulse. Clipped samples only say "beyond full scale".
   U: 160x160 lower triangular whitening with slack at clipped samples, mt: wanted sound (beyond full scale where clipped). Included by solve.cpp. */
static inline int PO(int j,int M,int i){ int p=M+3*i; return opt==3&&(j&1)?(p*7+5)%40:p; }
static inline float QL(int b){ return opt==1?0:QLB[b]; }
#define DEM (opt==2?0.f:.85998535f)
static inline float gum(){ return -logf(-logf((float)(ru()*.999998+1e-6))); }
static inline float cs(float x){ return x>.99997f?.99997f:x<-1.f?-1.f:x; }
static void lsq(P32&P,int c,const S32&S,const float*U,const float*mt,int j0,int j1,double T,bool whole=false,bool zero=false){
  static const int st[5]={0,13,27,40,160}; w L0[8],L1[8]; for(int i=0;i<8;i++){L0[i]=S.lar[i][c];L1[i]=LT[i][P.p[i][c]];}
  float rz[4][8]; for(int z=0;z<4;z++)rpfl(L0,L1,z,rz[z]); float d[280],v[9],ms=S.msr[c]/32768.f; for(int i=0;i<120;i++)d[i]=S.h[i][c]/32768.f; for(int i=0;i<9;i++)v[i]=S.v[i][c]/32768.f;
  float er[160]; int last=S.nrp[c]; const float it=.5f/(float)T;
  for(int j=0;j<j1;j++){ int o=8+17*j,a=40*j; float*D=d+120+a;
    if(whole?j==j0:j>=j0){
      /* window: this sub-block, or (whole) everything up to sample n, with the later sub-blocks' lags, gains and pulses kept: they copy this one's excitation */
      int e1=whole?std::min(j1*40,a+((rn()&1)?80:160)):a+40, L=e1-a; alignas(64) static thread_local float Dm[160][48],H[160][48],A[160][48]; float base[280],vv0=0; (void)vv0; memset(Dm,0,sizeof Dm); for(int i=0;i<120+a;i++)base[i]=d[i];
      for(int k=0;k<40;k++){ Dm[k][k]=1; base[120+a+k]=0; }
      /* the decoder is not linear where it overflows, so the sound is made linear around the present choice; an overflowing node stays where it is */
      if(!zero){ int N=P.p[o][c]; if(N<40||N>120)N=last; float g=QL(P.p[o+1][c])/32768.f; for(int k=0;k<40;k++)base[120+a+k]=g*base[120+a+k-N]; for(int i=0;i<13;i++)base[120+a+PO(j,P.p[o+2][c],i)]+=ET[P.p[o+3][c]][P.p[o+4+i][c]]/32768.f; }
      { int l2=P.p[o][c]; l2=(l2<40||l2>120)?last:l2; for(int u=j+1;u*40<e1;u++){ int q=8+17*u,N=P.p[q][c]; if(N<40||N>120)N=l2; l2=N; float g=QL(P.p[q+1][c])/32768.f; for(int k=0;k<40;k++){ int t=u*40+k; base[120+t]=g*base[120+t-N]; if(t-N>=a)for(int x=0;x<48;x++)Dm[t-a][x]=g*Dm[t-N-a][x]; } for(int i=0;i<13;i++)base[120+u*40+PO(u,P.p[q+2][c],i)]+=ET[P.p[q+3][c]][P.p[q+4+i][c]]/32768.f; } }
      alignas(64) float vv[9][48],mm[48]; memset(vv,0,sizeof vv); memset(mm,0,sizeof mm); float v0[9],m0=ms,s0[160]; memcpy(v0,v,sizeof v0);
      for(int k=0;k<L;k++){ int z=(j||k>=40)?3:k<13?0:k<27?1:2; const float*r=rz[z]; alignas(64) float s[48]; memcpy(s,Dm[k],sizeof s); float q=base[120+a+k];
        for(int i=8;i--;){ float g=r[i]; float*x=vv[i],*y=vv[i+1]; for(int t=0;t<48;t++){ s[t]-=g*x[t]; } q-=g*v0[i]; if(fabsf(q)>=1){ q=cs(q); memset(s,0,sizeof s); } for(int t=0;t<48;t++)y[t]=x[t]+g*s[t]; float w_=v0[i]+g*q; if(fabsf(w_)>=1){ w_=cs(w_); memset(y,0,192); } v0[i+1]=w_; }
        memcpy(vv[0],s,sizeof s); v0[0]=q; m0=q+DEM*m0; bool of=fabsf(m0)>=1; m0=cs(m0); for(int t=0;t<48;t++){ mm[t]=of?0:s[t]+DEM*mm[t]; H[k][t]=2*mm[t]; } s0[k]=2*m0; for(int x=0;x<40;x++)s0[k]-=H[k][x]*base[120+a+x]; }
      float tg[160]; memset(A,0,L*192);
      for(int i=0;i<L;i++){ const float*u=U+(a+i)*160; float x=0; for(int t=0;t<a;t++)x+=u[t]*er[t]; for(int k=0;k<=i;k++){ float g=u[a+k]; x+=g*(mt[a+k]-s0[k]); __m512 z=_mm512_set1_ps(g); for(int t=0;t<48;t+=16)_mm512_store_ps(A[i]+t,_mm512_fmadd_ps(z,_mm512_load_ps(H[k]+t),_mm512_load_ps(A[i]+t))); } tg[i]=x; }
      alignas(64) float G[40][48],cv[48]; memset(G,0,sizeof G); memset(cv,0,sizeof cv); float tt=0; for(int i=0;i<L;i++){ tt+=tg[i]*tg[i]; for(int t=0;t<48;t++)cv[t]+=tg[i]*A[i][t]; }
      for(int i=0;i<L;i++)for(int x=0;x<40;x++){ __m512 z=_mm512_set1_ps(A[i][x]); for(int t=0;t<48;t+=16)_mm512_store_ps(G[x]+t,_mm512_fmadd_ps(z,_mm512_load_ps(A[i]+t),_mm512_load_ps(G[x]+t))); }
      /* one Cholesky per grid, first pulse decided first: indices run backwards */
      float R_[4][13][13]; for(int M=0;M<4;M++)for(int x=0;x<13;x++)for(int y=0;y<=x;y++){ float s=G[PO(j,M,12-x)][PO(j,M,12-y)]+(x==y?6.f:0); for(int t=0;t<y;t++)s-=R_[M][x][t]*R_[M][y][t]; R_[M][x][y]=x==y?sqrtf(std::max(s,1e-6f)):s/R_[M][y][y]; }
      auto sol=[&](int M,const float*q,float*x){ for(int i=0;i<13;i++){ float s=q[PO(j,M,12-i)]; for(int t=0;t<i;t++)s-=R_[M][i][t]*x[t]; x[i]=s/R_[M][i][i]; } };
      float yc[4][13]; for(int M=0;M<4;M++)sol(M,cv,yc[M]); float bv=-1e30; int bN=0,bb=0,bM=0; float yb[13];
      /* all 82 lags side by side: hh[x] old excitation, Gh = G hh, then the triangular solutions of each grid */
      alignas(64) float hh[40][96],Gh[40][96],ch[96],h2[96],yh[13][96],a1[96],a2[96],E_[96]; memset(ch,0,384); memset(h2,0,384); memset(hh,0,sizeof hh);
      for(int x=0;x<40;x++){ for(int q=0;q<81;q++)hh[x][q]=D[x-40-q]; hh[x][81]=D[x-last]; }
      for(int x=0;x<40;x++){ __m512 z[6]; for(int i=0;i<6;i++)z[i]=_mm512_setzero_ps(); for(int y=0;y<40;y++){ __m512 g=_mm512_set1_ps(G[x][y]); for(int i=0;i<6;i++)z[i]=_mm512_fmadd_ps(g,_mm512_load_ps(hh[y]+16*i),z[i]); } for(int i=0;i<6;i++)_mm512_store_ps(Gh[x]+16*i,z[i]); for(int q=0;q<96;q++){ ch[q]+=hh[x][q]*cv[x]; h2[q]+=hh[x][q]*Gh[x][q]; } }
      for(int M=0;M<4;M++){ memset(a1,0,384); memset(a2,0,384); float a0=0; for(int i=0;i<13;i++){ float*y=yh[i]; memcpy(y,Gh[PO(j,M,12-i)],384); for(int t=0;t<i;t++){ float g=R_[M][i][t]; for(int q=0;q<96;q++)y[q]-=g*yh[t][q]; } float iv=1/R_[M][i][i],c0=yc[M][i]; a0+=c0*c0; for(int q=0;q<96;q++){ y[q]*=iv; a1[q]+=c0*y[q]; a2[q]+=y[q]*y[q]; } }
        for(int b=0;b<4;b++){ float g=QL(b)/32768.f; for(int q=0;q<96;q++)E_[q]=-it*((tt-a0)-2*g*(ch[q]-a1[q])+g*g*(h2[q]-a2[q])); for(int q=0;q<82;q++){ if(E_[q]+18.f<bv)continue; float u=E_[q]+gum()+(q==81?1.5f:0); if(u>bv){ bv=u;bN=q;bb=b;bM=M; for(int i=0;i<13;i++)yb[i]=yc[M][i]-g*yh[i][q]; } } } }
      const auto&Q=R_[bM]; float g=QL(bb)/32768.f; int NN=bN<81?40+bN:last;
      /* size: greedy rounding for each of the 64 sizes, then a draw */
      bv=-1e30; int bx=0; auto rnd=[&](int x,int*pm,bool draw){ float e=0,p[13]; float top=ET[x][7]/32768.f; for(int i=12;i>=0;i--){ float s=yb[i]; for(int t=i+1;t<13;t++)s-=Q[t][i]*p[t]; float w_=Q[i][i],aa=s/w_; int m;
          if(!draw)m=cl((int)floorf((aa/top*7+7)/2+.5f),8); else { float bu=-1e30; m=0; for(int k=0;k<8;k++){ float zz=(aa-ET[x][k]/32768.f)*w_,u=-zz*zz*it+gum(); if(u>bu){bu=u;m=k;} } }
          p[i]=ET[x][m]/32768.f; float zz=(aa-p[i])*w_; e+=zz*zz; pm[12-i]=m; } return e; };
      int pm[13]; for(int x=0;x<64;x++){ float u=-rnd(x,pm,false)*it+gum(); if(u>bv){bv=u;bx=x;} } rnd(bx,pm,true);
      int oldN=P.p[o][c]; P.p[o][c]=bN<81?40+bN:(oldN<40||oldN>120?oldN:0); P.p[o+1][c]=bb; P.p[o+2][c]=bM; P.p[o+3][c]=bx; for(int i=0;i<13;i++)P.p[o+4+i][c]=pm[i]; (void)g;(void)NN; }
    int N=P.p[o][c]; if(N<40||N>120)N=last; last=N; float g=QL(P.p[o+1][c])/32768.f; for(int k=0;k<40;k++)D[k]=g*D[k-N]; for(int i=0;i<13;i++)D[PO(j,P.p[o+2][c],i)]+=ET[P.p[o+3][c]][P.p[o+4+i][c]]/32768.f; for(int k=0;k<40;k++)D[k]=cs(D[k]);
    for(int k=0;k<40;k++){ int z=j?3:k<13?0:k<27?1:2; float q=D[k]; for(int i=8;i--;){ q=cs(q-rz[z][i]*v[i]); v[i+1]=cs(v[i]+rz[z][i]*q); } v[0]=q; ms=cs(q+DEM*ms); er[a+k]=mt[a+k]-(fabsf(mt[a+k])>1.2f?(2*ms*mt[a+k]>0&&fabsf(2*ms)>=1?mt[a+k]:2*ms):cs(2*ms)); } }
}
