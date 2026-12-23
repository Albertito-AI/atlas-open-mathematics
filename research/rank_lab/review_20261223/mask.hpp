// Shared 81-bit tail incidence operations for both C++20 checks.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
struct Mask {
    uint64_t lo=0, hi=0;
    int first() const {return lo?countr_zero(lo):64+countr_zero(hi);}
    bool empty() const {return !(lo|hi);}
    int size() const {return popcount(lo)+popcount(hi);}
    Mask operator&(Mask b) const {return {lo&b.lo,hi&b.hi};}
    Mask operator-(Mask b) const {return {lo&~b.lo,hi&~b.hi};}
    Mask operator|(Mask b) const {return {lo|b.lo,hi|b.hi};}
};
const Mask all{~uint64_t(0),131071};
Mask bit[81], hit[81], ca,cc;
bool add(const int *xs,int n,Mask other,Mask& used){
    Mask any,one;
    for(int i=0;i<n;++i){
        Mask h=hit[xs[i]]-other;
        one=(one-h)|(h-any);
        any=any|h;
    }
    for(int i=0;i<n;++i){
        Mask r=one&hit[xs[i]];
        while(!r.empty()){
            int j=r.first();
            int dest=120-j-xs[i];
            if(!(used&bit[dest]).empty())return false;
            used=used|bit[dest];
            r=r-bit[j];
        }
    }
    return true;
}
void init(){
    for(int i=0;i<81;i++)bit[i]=i<64?Mask{1ULL<<i,0}:Mask{0,1ULL<<(i-64)};
    for(int i=0;i<81;i++)for(int j=0;j<81;j++){
        int p=1;
        while(p<81&&i/p%3!=j/p%3)p*=3;
        if(p==81)hit[i]=hit[i]|bit[j];
    }
}
