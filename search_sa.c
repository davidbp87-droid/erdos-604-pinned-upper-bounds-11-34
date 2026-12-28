#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int PX[200],PY[200],P,mode,D[200][200];
static unsigned long long rng=88172645463325252ULL;
static unsigned rnd(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng>>32;}
static int seen[1024]; static int mark=1;
static int score(int*S,int n,int*mx){
 int sum=0,m=0;
 for(int i=0;i<n;i++){mark++;int c=0;
  for(int j=0;j<n;j++)if(j!=i){int v=D[S[i]][S[j]];if(seen[v]!=mark){seen[v]=mark;c++;}}
  if(c>m)m=c; sum+=c*c;}
 *mx=m; return m*1000+sum;
}
int main(){
 for(mode=0;mode<2;mode++){
  P=0;
  if(mode==0){int R=4;for(int q=-R;q<=R;q++)for(int r=-R;r<=R;r++)if(abs(q+r)<=R){PX[P]=q;PY[P]=r;P++;}}
  else {int R=4;for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){PX[P]=x;PY[P]=y;P++;}}
  for(int a=0;a<P;a++)for(int b=0;b<P;b++){int dx=PX[a]-PX[b],dy=PY[a]-PY[b];D[a][b]=mode==0?dx*dx+dx*dy+dy*dy:dx*dx+dy*dy;}
  for(int n=25;n<=34;n++){
   int bestE=1e9,best[64],bestMx=99;
   for(int restart=0;restart<40;restart++){
    int S[64],inS[200]={0};
    for(int i=0;i<n;){int v=rnd()%P;if(!inS[v]){inS[v]=1;S[i++]=v;}}
    int mx;int E=score(S,n,&mx); double T=25.0;
    for(int it=0;it<60000;it++){
     int i=rnd()%n, v=rnd()%P; if(inS[v])continue;
     int old=S[i]; S[i]=v; int mx2; int E2=score(S,n,&mx2);
     if(E2<=E || (rnd()%1000000)/1e6 < exp(-(E2-E)/T)){inS[old]=0;inS[v]=1;E=E2;mx=mx2;}
     else S[i]=old;
     T*=0.99995; if(T<0.05)T=0.05;
    }
    if(E<bestE){bestE=E;bestMx=mx;memcpy(best,S,n*sizeof(int));}
   }
   printf("%s n=%d max=%d E=%d pts:",mode?"sq":"tri",n,bestMx,bestE);
   for(int i=0;i<n;i++)printf(" (%d,%d)",PX[best[i]],PY[best[i]]);
   printf("\n");fflush(stdout);
  }
 }
 return 0;
}
