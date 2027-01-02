// C++20, no sorting by gain. Enumerate by the earliest repair of a chosen hole.
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using U=unsigned long long;
constexpr int N=2187;
int main(){
    vector<int> terms[N];
    for(int r=0;r<N;r++){
        terms[r]={0};
        for(int p=1;p<N;p*=3){
            auto before=terms[r];terms[r].clear();
            for(int t:before)for(int d=0;d<3;d++)
                if(d!=r/p%3)terms[r].push_back(t+p*d);
        }
        sort(terms[r].begin(),terms[r].end());
    }
    for(char list:{'A','B'}){
        set<int> base;
        for(int i=0,t;i<49;i++){cin>>t;assert(cin&&t>=0&&t<N);base.insert(t);}
        assert(base.size()==49);
        vector<int> label(base.begin(),base.end()), opts[N];
        U hit[N]={}, gain[N]={};
        for(int r=0;r<N;r++)
            for(int t:terms[r]){
                if(base.count(t))hit[r]|=1ULL<<(lower_bound(label.begin(),label.end(),t)-label.begin());
                else opts[r].push_back(t);
            }
        int quads=0,covered=0,passed=0,viable=0;
        for(int a=0;a<46;a++)for(int b=a+1;b<47;b++)
        for(int c=b+1;c<48;c++)for(int d=c+1;d<49;d++){
            U lost=(1ULL<<a)|(1ULL<<b)|(1ULL<<c)|(1ULL<<d);
            ++quads;
            int old=covered;
            vector<int> holes;
            for(int r=0;r<N;r++)if(!(hit[r]&~lost))holes.push_back(r);
            int n=holes.size();
            assert(n>0&&n<64);
            U all=(1ULL<<n)-1;
            int mx=0;
            for(int i=0;i<n;i++)for(int t:opts[holes[i]]){
                gain[t]|=1ULL<<i;
                mx=max(mx,popcount(gain[t]));
            }
            auto check=[&](int x,int y,int z){
                ++covered;
                bool mark[N]={};
                for(int r=0;r<N;r++){
                    U m=hit[r]&~lost;
                    if(popcount(m)>1)continue;
                    int sole=m?label[countr_zero(m)]:-1;
                    for(int t:{x,y,z})if(binary_search(terms[r].begin(),terms[r].end(),t)){
                        if(sole>=0){sole=-2;break;}
                        sole=t;
                    }
                    assert(sole!=-1);
                    if(sole<0)continue;
                    int col=3279-r-sole;
                    if(mark[col])return;
                    mark[col]=true;
                }
                ++passed;
                array<int,3> ins{x,y,z};sort(ins.begin(),ins.end());
                cout<<label[a]<<' '<<label[b]<<' '<<label[c]<<' '<<label[d]<<" +";
                for(int t:ins)cout<<' '<<t;
                cout<<'\n';
            };
            if(3*mx>=n)for(int x:opts[holes.front()]){
                U rem=all-gain[x];
                // On these inputs one new term never suffices.
                assert(rem);
                if(popcount(rem)>2*mx)continue;
                int j=countr_zero(rem);
                for(int y:opts[holes[j]]){
                    if((gain[y]&1)&&y<=x)continue;
                    U need=rem&~gain[y];
                    if(popcount(need)>mx)continue;
                    auto last=[&](int z){
                        if(((gain[z]&1)&&z<=x)||(((gain[z]>>j)&1)&&z<=y))return;
                        if(!(need&~gain[z]))check(x,y,z);
                    };
                    if(need)for(int z:opts[holes[countr_zero(need)]])last(z);
                    else for(int z=0;z<N;z++)if(!base.count(z))last(z);
                }
            }
            viable+=covered>old;
            for(int r:holes)for(int t:opts[r])gain[t]=0;
        }
        cout<<list<<' '<<quads<<' '<<viable<<' '<<covered<<' '<<passed<<endl;
    }
}
