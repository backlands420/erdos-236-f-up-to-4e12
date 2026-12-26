// Independent brute force: f(n)=#{k>=0: n-2^k prime} for all odd n in [L,R].
// For each k, segmented Eratosthenes on [L-2^k, R-2^k] (odd numbers), add 1 to cnt.
// Usage: bf L R [dumpfile]   prints hist m>=12 and HIT lines f>=21.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64;
static unsigned *bp; static int nbp;
static void base(u64 lim){ char*s=calloc(lim+1,1); nbp=0; bp=malloc(sizeof(unsigned)*(lim/2+10));
  for(u64 i=2;i<=lim;i++) if(!s[i]){ bp[nbp++]=i; for(u64 j=i*i;j<=lim;j+=i) s[j]=1; } free(s);}
// mark isp[j]=1 iff lo+2j prime, lo odd, j in [0,M)
static void sieve_odd(u64 lo, u64 M, unsigned char*isp){
  memset(isp,1,M);
  u64 hi=lo+2*(M-1);
  for(int t=1;t<nbp;t++){ u64 p=bp[t]; if(p*p>hi) break;
    u64 st=p*p; if(st<lo){ st=(lo+p-1)/p*p; if(!(st&1)) st+=p; }
    for(u64 x=(st-lo)/2; x<M; x+=p) isp[x]=0; }
  for(u64 j=0;j<M && lo+2*j<2;j++) isp[j]=0; // 1 handled below
  if(lo==1) isp[0]=0;
}
int main(int argc,char**argv){
  u64 L=strtoull(argv[1],0,10), R=strtoull(argv[2],0,10);
  if(!(L&1)) L++; if(!(R&1)) R--;
  u64 M=(R-L)/2+1;
  base((u64)sqrt((double)R)+10);
  unsigned char*cnt=calloc(M,1), *isp=malloc(1<<20);
  const u64 SEG=1<<20;
  for(int k=0;k<63 && (1ULL<<k)<R;k++){ u64 t=1ULL<<k;
    if(k==0){ /* n-1 even: prime only if n=3 */ if(L<=3&&3<=R) cnt[(3-L)/2]++; continue; }
    for(u64 j0=0;j0<M;j0+=SEG){ u64 m=M-j0<SEG?M-j0:SEG;
      u64 nlo=L+2*j0; // n range [nlo, nlo+2(m-1)]
      // values v=n-t; need n>t (v>=1); skip v<3
      u64 jstart=0; if(nlo<=t+1){ u64 need=t+3; if(nlo+2*(m-1)<need) continue; jstart=(need-nlo+1)/2; }
      u64 vlo=nlo+2*jstart-t; u64 mm=m-jstart;
      sieve_odd(vlo,mm,isp);
      for(u64 j=0;j<mm;j++) cnt[j0+jstart+j]+=isp[j];
    }
  }
  u64 hist[64]={0};
  for(u64 j=0;j<M;j++){ int v=cnt[j]; hist[v]++; if(v>=21) printf("HIT n=%llu f=%d\n",(unsigned long long)(L+2*j),v); }
  for(int m=0;m<64;m++) if(hist[m]) printf("m=%d count=%llu\n",m,(unsigned long long)hist[m]);
  if(argc>3){ FILE*F=fopen(argv[3],"wb"); fwrite(cnt,1,M,F); fclose(F); }
  return 0;
}
