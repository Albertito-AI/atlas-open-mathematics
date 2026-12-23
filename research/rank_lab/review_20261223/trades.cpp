// C++20. Seed fixed before testing.
#include <bit>
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <numeric>
#include <chrono>
using namespace std;
constexpr int N=2187,L=49;
constexpr unsigned seed=20261223;
const int A[L]={1,21,38,69,135,193,215,274,337,342,350,368,468,576,643,656,670,719,764,900,918,967,1052,1061,1116,1138,1233,1241,1242,1264,1309,1358,1368,1444,1458,1498,1543,1583,1619,1737,1773,1777,1822,1863,1880,1921,2006,2151,2159};
const int B[L]={11,25,139,190,234,249,311,344,387,445,529,540,633,655,672,698,777,789,825,857,949,968,1051,1084,1086,1097,1137,1190,1225,1247,1286,1366,1413,1463,1511,1539,1630,1653,1750,1766,1796,1834,1857,1983,2032,2099,2113,2128,2135};
int col(int a,int b) {
 int result=0;
 for(int i=1;i<N;i*=3,a/=3,b/=3) {
   if(a%3==b%3) return -1;
   result+=i*(3-a%3-b%3);
 }
 return result;
}
using U=unsigned long long;
U inc[N];
constexpr int M=N-L;
short table[N][N];
vector<int> options[N]; // for a row, outside labels meeting it, in shuffled indices
int outside[M], placed[N];
U gain[M];
int degree[M],ranked[M],position[M];
int holes[64];
const int *base;
U removed;
unsigned long long quads, firsts, pairs_tested, triples, passed, viablequads;
int minimum,maximum;
bool check(int t,int v,int w){
 static unsigned long long seen[N];
 static unsigned long long stamp=0;
 ++stamp;
 for(int r=0;r<N;r++){
   U hits=inc[r]&~removed;
   if(hits&(hits-1))continue;
   int k=hits?table[r][base[countr_zero(hits)]]:-1;
   int h=table[r][t];
   if(h>=0){if(k>=0)continue;k=h;}
   h=table[r][v];
   if(h>=0){if(k>=0)continue;k=h;}
   h=table[r][w];
   if(h>=0){if(k>=0)continue;k=h;}
   assert(k>=0);
   if(seen[k]==stamp)return false;
   seen[k]=stamp;
 }
 return true;
}
void candidate(int i,int j,int k) {
 ++triples;
 int t=outside[i],v=outside[j],w=outside[k];
 if(!check(t,v,w))return;
 ++passed;
 vector<int> labels={t,v,w};
 for(int a=0;a<L;a++)if(!(removed>>a&1)) labels.push_back(base[a]);
 sort(labels.begin(),labels.end());
 assert(labels.size()==48&&adjacent_find(labels.begin(),labels.end())==labels.end());
 // Recheck any success directly, independently of table or masks.
 int counts[N]={},hist[49]={};
 for(int r=0;r<N;r++){
   vector<int> columns;
   for(int x:labels){
     int c=0,p=1;
     for(;p<N;p*=3){
       int a=r/p%3,b=x/p%3;
       if(a==b)break;
       c+=p*((6-a-b)%3);
     }
     if(p==N)columns.push_back(c);
   }
   assert(!columns.empty());++hist[columns.size()];
   if(columns.size()==1)assert(++counts[columns[0]]==1);
 }
 cout<<"Remove ";for(int a=0;a<L;a++)if(removed>>a&1)cout<<base[a]<<" ";
 cout<<"add "<<t<<" "<<v<<" "<<w<<" multiplicities ";
 for(int a=0;a<=48;a++)if(hist[a])cout<<a<<":"<<hist[a]<<" ";
 cout<<endl;
}
void search(U mask){
 removed=mask;
 ++quads;
 int n=0;
 for(int r=0;r<N;r++)if((inc[r]&~mask)==0) {
   assert(n<63);
   holes[n++]=r;
 }
 assert(n>0);
 minimum=min(minimum,n);maximum=max(maximum,n);
 U full=(1ULL<<n)-1;
 fill(gain,gain+M,0ULL);
 for(int r=0;r<n;r++) {
   U bit=1ULL<<r;
   for(int i:options[holes[r]])gain[i]|=bit;
 }
 // Counting sort by the number of holes covered, breaking ties by shuffled index.
 int bucket[65]={};
 for(int i=0;i<M;i++)++bucket[degree[i]=popcount(gain[i])];
 int offset=0;
 for(int a=n;a>=0;a--){int count=bucket[a];bucket[a]=offset;offset+=count;}
 for(int i=0;i<M;i++)ranked[position[i]=bucket[degree[i]]++]=i;
 // Every outside triple has a unique order p<q<s by this ranking.
 // Later gains cannot exceed earlier ones, even before overlap.
 for(int p=0;p<M-2;p++){
   int i=ranked[p];
   if(3*degree[i]<n)break;
   ++firsts;
   U rem=full^gain[i];
   for(int q=p+1;q<M-1;q++) {
     int j=ranked[q];
     if(2*degree[j]<n-degree[i])break;
     U need=rem&~gain[j];
     int m=popcount(need);
     if(m>degree[j])continue;
     ++pairs_tested;
     if(!need) {
       for(int s=q+1;s<M;s++)candidate(i,j,ranked[s]);
     } else {
       // A third label must cover the first outstanding hole.
       for(int k:options[holes[countr_zero(need)]])
         if(position[k]>q && !(need&~gain[k]))candidate(i,j,k);
     }
   }
 }
}
void run(const int* x){
 base=x;
 quads=firsts=pairs_tested=triples=passed=viablequads=0;
 maximum=0; minimum=N;
 bool used[N]={};
 for(int i=0;i<L;i++){assert(!used[x[i]]);used[x[i]]=true;}
 int len=0;
 for(int i=0;i<N;i++)if(!used[i])outside[len++]=i;
 assert(len==M);
 mt19937 rng(seed);
 shuffle(outside,outside+M,rng);
 for(int i=0;i<M;i++)placed[outside[i]]=i;
 for(int r=0;r<N;r++){
   inc[r]=0;
   for(int j=0;j<L;j++)if(table[r][x[j]]>=0)inc[r]|=1ULL<<j;
   options[r].clear();
   for(int j=0;j<N;j++)if(!used[j]&&table[r][j]>=0)options[r].push_back(placed[j]);
 }
 for(int a=0;a<46;a++)for(int b=a+1;b<47;b++)for(int c=b+1;c<48;c++)for(int d=c+1;d<49;d++){
   auto old=triples;
   search((1ULL<<a)|(1ULL<<b)|(1ULL<<c)|(1ULL<<d));
   viablequads+=triples>old;
 }
 assert(quads==211876);
 cout<<(x==A?"A":"B")<<" quads="<<quads<<" holes="<<minimum<<"-"<<maximum
 <<" firsts="<<firsts<<" pairs="<<pairs_tested<<" viablequads="<<viablequads
 <<" covering_triples="<<triples<<" passed="<<passed
 <<endl;
}
int main(){
 for(int r=0;r<N;r++)for(int i=0;i<N;i++)table[r][i]=col(r,i);
 run(A);run(B);
}
