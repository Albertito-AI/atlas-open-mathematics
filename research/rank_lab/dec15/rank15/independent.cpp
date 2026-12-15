// Stand-alone enumeration of balanced subsets of the ternary 5-cube.
// g++ -std=c++17 -O3 -march=native independent.cpp -o independent
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;
using Set=unsigned __int128;
using Counts=uint64_t;
using Word=uint8_t;
using PairWord=array<Word,2>;
using Four=array<Word,4>;
using Five=array<Word,5>;
using Group=array<Word,81>;
static constexpr Set universe=(Set(1)<<81)-1;
int digits[81][4];
Counts hist[81],total[81],guard;
Set disjoint[81]; // tail antipodes
int third[81][81]; // unique remaining tail, -1 if impossible
vector<Group> group_elements;
void initialise(){
  for(int t=0;t<81;t++){
    int a=t;
    for(int j=0;j<4;j++){
      int d=digits[t][j]=a%3; a/=3;
      hist[t]+=Counts(1)<<(4*(3*j+d));
    }
  }
  for(int i=0;i<12;i++)guard+=Counts(8)<<(4*i);
  for(int t=0;t<81;t++){
    total[t]=(guard/8)*5-hist[t];
    for(int r=0;r<81;r++){
      int v=0;
      for(int j=3;j>=0;j--){
        int a=digits[t][j], b=digits[r][j];
        if(a==b){v=-1;break;}
        v=v*3+(3-a-b);
      }
      third[t][r]=v;
      if(v>=0)disjoint[t]|=Set(1)<<r;
    }
    assert(__builtin_popcountll((uint64_t)disjoint[t])+__builtin_popcountll(disjoint[t]>>64)==16);
  }
  int perm[4]={0,1,2,3};
  int p[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  do{
    for(int i=0;i<1296;i++){
      Group g;
      for(int t=0;t<81;t++){
        int v=0,n=i;
        for(int j=0;j<4;j++){
          v=3*v+p[n%6][digits[t][perm[j]]];
          n/=6;
        }
        g[t]=v;
      }
      group_elements.push_back(g);
    }
  }while(next_permutation(perm,perm+4));
  assert(group_elements.size()==31104);
}
int ccode(Four a){
  return ((a[0]*81+a[1])*81+a[2])*81+a[3];
}
struct Representative{ Four c; int weight; };
vector<Representative> representatives(){
  vector<bool> touched(81*81*81*81);
  vector<Representative> out;
  int sum=0;
  for(int a=0;a<78;a++)for(int b=a+1;b<79;b++)for(int c=b+1;c<80;c++)for(int d=c+1;d<81;d++){
    Four f={(Word)a,(Word)b,(Word)c,(Word)d};
    if(touched[ccode(f)])continue;
    int w=0;
    for(auto& g:group_elements){
      Four x={g[a],g[b],g[c],g[d]};
      sort(x.begin(),x.end());
      int id=ccode(x);
      if(!touched[id]){touched[id]=true; w++;}
    }
    assert(touched[ccode(f)]&&w>0&&31104%w==0);
    sum+=w; out.push_back({f,w});
  }
  assert(sum==81*80*79*78/24);
  printf("C classes = %zu, orbit sum = %d\n",out.size(),sum);
  return out;
}
struct Matcher{
  int deg[243],mate[243],seen[243],stamp;
  Word nb[243][14];
  bool augment(int r){
    if(seen[r]==stamp)return false;
    seen[r]=stamp;
    for(int k=0;k<deg[r];k++){
      int x=nb[r][k];
      if(mate[x]<0||augment(mate[x])){
        mate[x]=r; return true;
      }
    }
    return false;
  }
  int deficiency(int n,int m,int bound){
    fill(mate,mate+m,-1);
    fill(seen,seen+n,0);
    stamp=0;
    int deficit=0;
    // Each processed row either enlarges the matching by one, or increases
    // the deficiency for this prefix permanently by one.
    for(int r=0;r<n;r++){
      ++stamp;
      if(!augment(r)&&++deficit>bound)break;
    }
    return deficit;
  }
  template<size_t N> void add(int row,int xblock,const array<Word,N>& tiles){
    for(int t:tiles){
      int v=third[t][row%81];
      if(v>=0)nb[row][deg[row]++]=81*xblock+v;
    }
  }
  template<size_t N> int slice(const Five& a,const array<Word,N>& b,int bound){
    for(int i=0;i<81;i++){
      deg[i]=0; add(i,0,a);add(i,1,b);
    }
    return deficiency(81,162,bound);
  }
  int full(const Five& a,const Five& b,const Four& c){
    // Block labels A=0, B=1, C=2.  Row block i and column block j
    // get their edges from the remaining block of tiles.
    fill(deg,deg+243,0);
    for(int i=0;i<81;i++){
      add(i,1,c);add(i,2,b);
      add(i+81,0,c);add(i+81,2,a);
      add(i+162,0,b);add(i+162,1,a);
    }
    return deficiency(243,243,243);
  }
};
inline bool atMostOne(Set u){return !(u&(u-1));}
struct Side{Five a;Set absent; Counts h;int deficit;};
struct Totals{
  long long cover,pass,exact,balanced,pair_cover,slice_pass,full_pass;
  void add(const Totals& t,int weight=1){
    cover+=t.cover*weight;pass+=t.pass*weight;exact+=t.exact*weight;
    balanced+=t.balanced*weight;pair_cover+=t.pair_cover*weight;
    slice_pass+=t.slice_pass*weight;full_pass+=t.full_pass*weight;
  }
  void print() const {
    printf("%lld %lld %lld %lld %lld %lld %lld\n",cover,pass,exact,balanced,pair_cover,slice_pass,full_pass);
  }
};
Totals solve(Four c){
  Totals s{};
  Counts hc=0;
  Set holes=universe;
  for(int t:c){hc+=hist[t];holes&=~disjoint[t];}
  Matcher M;
  vector<Side> sides;
  unordered_map<Counts,vector<int>> bycounts;
  for(int i=0;i<77;i++){
    Set u1=holes&~disjoint[i];
    for(int j=i+1;j<78;j++){
      Set u2=u1&~disjoint[j];
      for(int k=j+1;k<79;k++){
        Set u3=u2&~disjoint[k];
        for(int l=k+1;l<80;l++){
          Set u4=u3&~disjoint[l];
          for(int m=l+1;m<81;m++){
            Set u=u4&~disjoint[m];
            if(!atMostOne(u))continue;
            s.cover++;
            Five a={(Word)i,(Word)j,(Word)k,(Word)l,(Word)m};
            int d=M.slice(a,c,1);
            if(d>1)continue;
            s.pass++;s.exact+=!d;
            Set z=universe; Counts h=0;
            for(int t:a){z&=~disjoint[t];h+=hist[t];}
            bycounts[h].push_back(sides.size());
            sides.push_back({a,z,h,d});
          }
        }
      }
    }
  }
  for(int i=0;i<(int)sides.size();i++){
    auto& a=sides[i];
    Counts headroom=guard-hc-a.h;
    for(Counts t:total){
      Counts h=headroom+t; // digitwise (8+target-C-A) mod 16
      if((h&guard)!=guard)continue;
      auto it=bycounts.find(h^guard);
      if(it==bycounts.end())continue;
      for(int j:it->second){
        if(i>j)continue;
        auto& b=sides[j];
        assert(a.h+b.h+hc==t);
        s.balanced++;
        int room=1-a.deficit-b.deficit;
        if(room<0)continue;
        Set both=a.absent&b.absent;
        if(room==0?bool(both):!atMostOne(both))continue;
        s.pair_cover++;
        if(M.slice(a.a,b.a,room)>room)continue;
        s.slice_pass++;
        int full_def=M.full(a.a,b.a,c);
        printf("CANDIDATE deficit=%d A", full_def);
        for(int t:a.a)printf(" %d",t);
        printf(" B");
        for(int t:b.a)printf(" %d",t);
        printf(" C");
        for(int t:c)printf(" %d",t);
        printf("\n");
        // In a bipartite graph a set of rows reachable from unmatched
        // rows along alternating paths is a Hall witness.
        bool rows[243]={},cols[243]={};
        fill(rows,rows+243,true);
        for(int j=0;j<243;j++)if(M.mate[j]>=0)rows[M.mate[j]]=false;
        bool changed=true;
        while(changed){
          changed=false;
          for(int r=0;r<243;r++)if(rows[r]){
            for(int p=0;p<M.deg[r];p++){
              int x=M.nb[r][p]; cols[x]=true;
              assert(M.mate[x]>=0);
              if(!rows[M.mate[x]]){rows[M.mate[x]]=true;changed=true;}
            }
          }
        }
        int nr=count(rows,rows+243,true),nc=count(cols,cols+243,true);
        assert(nr-nc==full_def);
        printf("HALL %d %d R",nr,nc);
        for(int r=0;r<243;r++)if(rows[r])printf(" %d",r);
        printf(" X");
        for(int x=0;x<243;x++)if(cols[x])printf(" %d",x);
        putchar('\n');
        if(full_def<=1){
          s.full_pass++;
          printf("HIT");
          for(int t:a.a)printf(" %d",t);
          for(int t:b.a)printf(" %d",81+t);
          for(int t:c)printf(" %d",162+t);
          putchar('\n');
        }
      }
    }
  }
  return s;
}
int main(){
  setvbuf(stdout,nullptr,_IOLBF,0);
  initialise();
  auto reps=representatives();
  printf("ordinal C0 C1 C2 C3 orbit_size cover pass exact balanced pair_cover slice_pass full_pass\n");
  Totals totals{},weighted{};
  int i=0;
  for(auto rep:reps){
    Totals s=solve(rep.c);
    totals.add(s);weighted.add(s,rep.weight);
    printf("%d %d %d %d %d %d ",++i,rep.c[0],rep.c[1],rep.c[2],rep.c[3],rep.weight);s.print();
  }
  printf("UNWEIGHTED ");totals.print();
  printf("WEIGHTED ");weighted.print();
}
