// Follow-up to the nine-tail search. Input is a checked small-group table.
#include "mask.hpp"
#include <array>
#include <vector>
#include <sstream>
#include <string>
using Tuple=array<int,6>;
struct Group{Tuple x;Mask rows,toSmall,fromSmall;};
Tuple c{},work;
int k;
long long totals[7];
vector<Group> lefts;
bool balanced(const Tuple &a,const Tuple &b){
    for(int p=1;p<81;p*=3){
        int f[3]={};
        for(int i=0;i<5;i++){++f[a[i]/p%3];++f[c[i]/p%3];}
        for(int t:b)++f[t/p%3];
        if(min({f[0],f[1],f[2]})<5)return false;
    }
    return true;
}
void accept(bool left,Mask rows){
    int n=left?10-k:6;
    ++totals[left?0:2];
    Mask u,v;
    if(!add(work.data(),n,cc,u)||!add(c.data(),k,rows,v))return;
    ++totals[left?1:3];
    Tuple ordered=work;sort(ordered.begin(),ordered.begin()+n);
    if(left){lefts.push_back({ordered,rows,u,v});return;}
    for(const Group &a:lefts){
        if(!(all-(rows|a.rows)).empty())continue;
        if(k==4&&a.x>ordered)continue;
        if(k==5&&!balanced(a.x,ordered))continue;
        ++totals[4];
        if(k==4&&!(a.toSmall&u).empty())continue;
        if(k==4)++totals[5];
        Mask x,y;
        if(!add(a.x.data(),10-k,rows,x)||!add(ordered.data(),6,a.rows,y))continue;
        if(k==5)++totals[5];
        if(!(a.toSmall&u).empty()||!(x&v).empty()||!(y&a.fromSmall).empty())continue;
        ++totals[6];
        for(int i=0;i<10-k;i++)cout<<a.x[i]<<' ';
        for(int t:ordered)cout<<t+81<<' ';
        for(int i=0;i<k;i++)cout<<c[i]+162<<(i==k-1?'\n':' ');
    }
}
void extend(bool left,int n,int i,Mask gaps,Mask rows,Mask pool){
    if(n==i){if(gaps.empty())accept(left,rows);return;}
    if(gaps.size()>16*(n-i))return;
    Mask choices=gaps.empty()?pool:pool&hit[gaps.first()];
    if(n==i+1){
        while(!gaps.empty()&&!choices.empty()){
            int r=gaps.first();gaps=gaps-bit[r];choices=choices&hit[r];
        }
    }
    while(!choices.empty()){
        int t=choices.first();
        pool=pool-bit[t];choices=choices-bit[t];work[i]=t;
        extend(left,n,i+1,gaps-hit[t],rows|hit[t],pool);
    }
}
int main(int argc,char**argv){
    init();assert(argc==2);
    k=stoi(argv[1]);assert(k==4||k==5);
    string row;
    while(getline(cin,row)){
        istringstream in(row);
        int index;
        if(!(in>>index))continue;
        if(index>1245)continue; // descriptive header in the four-tail table
        cc={};lefts.clear();work={};
        for(int i=0;i<k;i++){
            in>>c[i];assert(in&&c[i]>=0&&c[i]<81);
            cc=cc|hit[c[i]];
        }
        extend(true,10-k,0,all-cc,{},all);
        if(!lefts.empty())extend(false,6,0,all-cc,{},all);
    }
    cerr<<k;
    for(auto v:totals)cerr<<' '<<v;
    cerr<<'\n';
}
