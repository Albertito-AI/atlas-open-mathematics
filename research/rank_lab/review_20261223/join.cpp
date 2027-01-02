#include "mask.hpp"
int a[7],b[7],c[4],k;
long long complete[5],success[5];
void check(Mask cb){
    ++complete[k];
    Mask u,v,w;
    // common destination prefix is the prefix of the other available group
    if(!add(c,k,cb,u)||!add(b,7,cc,v)||!add(a,9-k,cb,u)||!add(b,7,ca,w)
       ||!add(c,k,ca,w)||!add(a,9-k,cc,v))return;
    ++success[k];
    for(int i=0;i<9-k;i++)cout<<a[i]<<' ';
    int copy[7];copy_n(b,7,copy);sort(copy,copy+7);
    for(int x:copy)cout<<81+x<<' ';
    for(int i=0;i<k;i++)cout<<162+c[i]<<(i==k-1?'\n':' ');
}
void fillB(Mask gaps,Mask pool,Mask cb,int n){
    if(n==7){if(gaps.empty())check(cb);return;}
    if(gaps.size()>(7-n)*16)return;
    Mask choices=pool;
    if(!gaps.empty())choices=pool&hit[gaps.first()];
    if(n==6){
        while(!gaps.empty()&&!choices.empty()){
            int r=gaps.first();choices=choices&hit[r];gaps=gaps-bit[r];
        }
    }
    while(!choices.empty()){
        int t=choices.first();
        b[n]=t;
        choices=choices-bit[t];pool=pool-bit[t];
        fillB(gaps-hit[t],pool,cb|hit[t],n+1);
    }
}
int main(){
    init();
    while(cin>>k){
        ca=cc=Mask{};
        for(int i=0;i<k;i++){cin>>c[i];cc=cc|hit[c[i]];}
        for(int i=0;i<9-k;i++){cin>>a[i];ca=ca|hit[a[i]];}
        assert(cin&&(all-(ca|cc)).empty());
        fillB(all-(ca&cc),all,{},0);
    }
    for(int i=2;i<=4;++i)cerr<<i<<" joined "<<complete[i]<<" retained "<<success[i]<<'\n';
}
