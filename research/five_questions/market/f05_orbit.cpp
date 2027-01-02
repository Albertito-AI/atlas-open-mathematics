// Exhaustive subsets containing zero; keep only circular distance multisets
// containing every separation once or twice, then try each duplicate edge.
#include <algorithm>
#include <iostream>
#include <vector>
#include <utility>
#include <cstdint>
#include <cstdlib>
#include <set>
#include <stdexcept>
using namespace std;
using Edge=pair<int,int>;
int n,k,h;
int chosen[10],freq[26];
Edge listd[26][2];
int doubles[10];
int target;
int best;
int64_t leaves, feasible, valids;
vector<Edge> matched, solution;
vector<long long> hist;
set<vector<int>> seven;
void findEdges(int j, int used){
    if(j==target){
        int bound=doubles[j-1];
        ++valids;
        ++hist[bound];
        if(bound<best){best=bound;solution=matched;}
        return;
    }
    int d=doubles[j];
    for(auto [a,b]:listd[d]){
        int bits=(1<<a)|(1<<b);
        if(bits&used)continue;
        matched.emplace_back(chosen[a],chosen[b]);
        findEdges(j+1,used|bits);
        matched.pop_back();
    }
}
void choose(int t,int repeated){
    if(t==k){
        ++leaves;
        if(repeated!=target) return;
        ++feasible;
        if(n==49) seven.emplace(chosen,chosen+k);
        int x=0;
        for(int j=1;j<=h;j++)if(freq[j]==2)doubles[x++]=j;
        findEdges(0,0);
        return;
    }
    for(int y=chosen[t-1]+1;y<=n-k+t;++y){
        int labels[10], m=0, dup=repeated;
        for(int i=0;i<t;i++){
            int d=y-chosen[i];d=min(d,n-d);
            if(freq[d]==2 || (freq[d]==1 && dup==target))break;
            if(freq[d]) ++dup;
            listd[d][freq[d]++]={i,t};
            labels[m++]=d;
        }
        if(m==t){
            chosen[t]=y;
            choose(t+1,dup);
        }
        for(int i=0;i<m;i++)--freq[labels[i]];
    }
}
void orbit_check(){
    vector<int> x{0,1,2,5,24,33,36,44};
    set<vector<int>> orbit;
    for(int a=1;a<49;++a) if(a%7) for(int b:x){
        vector<int> image;
        for(int z:x)image.push_back(a*(z-b+49)%49);
        sort(image.begin(),image.end());
        orbit.insert(image);
    }
    if(orbit.size()!=336 || orbit!=seven) throw logic_error("Orbit mismatch");
    cout<<"All 336 sets in the seven-case are images of 0 1 2 5 24 33 36 44.\n";
    int multiplicity[25]={};
    for(int i:x)for(int j:x)if(i<j)++multiplicity[min(j-i,49-j+i)];
    for(int i:x)if(i!=24){
        int d=abs(i-24);
        if(multiplicity[min(d,49-d)]!=1)throw logic_error("Incident double");
    }
    cout<<"All seven distances incident with 24 occur only once.\n";
}
int main(){
    for (int q:{3,5,7}){
        n=q*q;k=q+1;h=n/2;target=k/2;best=h+1;
        leaves=feasible=valids=0;
        solution.clear();hist.assign(h+1,0);
        choose(1,0);
        cout<<"q="<<q<<" multisets passing="<<feasible<<" valid paired subsets with 0="<<valids<<" optimum=";
        if(valids) cout<<best; else cout<<"impossible";
        cout<<" witness: ";
        for (auto [x,y]:solution)cout<<x<<","<<y<<" ";
        cout<<"\nhistogram";
        for(int j=1;j<=h;j++)if(hist[j])cout<<" "<<j<<":"<<hist[j];
        cout<<endl;
    }
    orbit_check();
}
