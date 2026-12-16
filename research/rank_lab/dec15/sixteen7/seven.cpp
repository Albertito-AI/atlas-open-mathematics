// Tan Rank Lab. Sixteen-term supports with a sevenfold omitted digit.
// g++ -O3 -std=c++17 seven.cpp -o seven
// Add -fopenmp for optional two-thread search. Needs unsigned __int128.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

namespace {
using Mask=unsigned __int128;
constexpr Mask all=(Mask(1)<<81)-1;
using Digits=array<int,4>;
Digits digits[81];
Mask touch[81];
int column[81][81];

int first(Mask x) {
    uint64_t lo=uint64_t(x);
    return lo? __builtin_ctzll(lo) : 64+__builtin_ctzll(uint64_t(x>>64));
}
int bits(Mask x) {
    return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));
}
void prepare() {
    for(int t=0;t<81;t++) {
        int x=t;
        for(int j=3;j>=0;j--) {digits[t][j]=x%3; x/=3;}
    }
    for(int t=0;t<81;t++) for(int r=0;r<81;r++) {
        int x=0;
        for (int j=0;j<4;j++) {
            int a=digits[r][j],b=digits[t][j];
            if(a==b){x=-1;break;}
            x=3*x+3-a-b;
        }
        column[t][r]=x;
        if(x>=0)touch[t]|=Mask(1)<<r;
    }
    for(Mask x:touch) if(bits(x)!=16) throw logic_error("bad row mask");
}

struct Part {
    Mask terms=0, cover=0, repeated=0;
    Part add(int t)const {
        return {terms | Mask(1)<<t, cover|touch[t], repeated|(cover&touch[t])};
    }
    vector<int> words()const {
        vector<int> w;
        for(Mask m=terms;m;m&=m-1)w.push_back(first(m));
        return w;
    }
};

// Enumerate all k-subsets of 'pool' extending the current prefix so as to
// touch every row in 'need'. For the first uncovered row, sort remaining
// words touching it. Partition completions by their first such word.
// Words not touching this row stay available, even if their index is small.
template<int k,class Emit>
inline void cover(Mask pool,Mask need,Part prefix,Emit& emit) {
    if constexpr(k==1) {
        // The final word must touch every residual row.
        for (;need && pool;need&=need-1) pool &= touch[first(need)];
        while (pool) {
            emit(prefix.add(first(pool)));
            pool &= pool-1;
        }
    } else {
        Mask choices=need ? pool & touch[first(need)] : pool;
        while(choices) {
            int t=first(choices);
            pool ^= Mask(1)<<t;
            choices&=choices-1;
            cover<k-1>(pool, need&~touch[t], prefix.add(t),emit);
        }
    }
}

// Classify suffix sets up to permutation of positions and relabelling
// of the three symbols in each position.
Digits key(Part c) {
    vector<int> w=c.words();
    Digits best{81,81,81,81};
    do {
        Digits code{};
        for(int j=0;j<4;j++) {
            int label[3]={-1,-1,-1},next=0;
            for(int t:w) {
                int d=digits[t][j];
                if(label[d]<0)label[d]=next++;
                code[j]=3*code[j]+label[d];
            }
        }
        sort(code.begin(),code.end());
        best=min(best,code);
    }while(next_permutation(w.begin(),w.end()));
    return best;
}

// For the row slice with omissions in p and q, a singleton via p lands
// in the column block of q. Record those column tails. A collision between
// singleton rows or with a previously reserved column is fatal.
bool reserve(const Part& p,Mask singles,Mask& occupied) {
    for(Mask m=p.terms;m;m&=m-1) {
        int t=first(m);
        for(Mask s=singles&touch[t];s;s&=s-1) {
            int x=column[t][first(s)];
            Mask bit=Mask(1)<<x;
            if(occupied&bit)return false;
            occupied|=bit;
        }
    }
    return true;
}
bool disjoint(const Part& p,const Part& q,Mask& block_p,Mask& block_q) {
    Mask singles=(p.cover ^ q.cover) & ~(p.repeated|q.repeated);
    return reserve(p,singles,block_q) && reserve(q,singles,block_p);
}

struct Side {Part a,c;Mask block_a,block_c;};
struct Totals {
    long long all_cover=0, isolated=0;
    vector<array<Part,3>> pending;
};
// Rebuild all 243 rows from the digits, without using the suffix masks.
// Pivot on any singleton row, erase its only column and discard that row.
// The remaining rows with no entries are a lower bound on rank deficiency.
int empty_rows(const vector<int>& tiles) {
    vector<int> cols[243], rows[243];
    for (int r=0;r<243;r++) for (int t:tiles) {
        int a=r,b=t;
        bool meets=true;
        for (int j=0;j<5;j++) {
            if (a%3==b%3) {meets=false;break;}
            a/=3;b/=3;
        }
        if (meets) {
            int x=363-r-t; // row, omission and column digits sum to 3
            cols[r].push_back(x);
            rows[x].push_back(r);
        }
    }
    vector<int> stack;
    bool forced[243]{};
    for (int r=0;r<243;r++) {
        if (cols[r].empty()) throw logic_error("uncovered row");
        if (cols[r].size()==1) {
            int x=cols[r][0];
            if (forced[x]) throw logic_error("column collision");
            forced[x]=true;
            stack.push_back(r);
        }
    }
    int lost=0;
    while (!stack.empty()) {
        int pivot=stack.back();
        stack.pop_back();
        if (cols[pivot].empty()) continue; // already lost
        int x=cols[pivot][0];
        for(int r:rows[x]) {
            auto& v=cols[r];
            auto pos=find(v.begin(),v.end(),x);
            if (pos==v.end()) throw logic_error("column already deleted");
            v.erase(pos);
            if (v.empty() && r!=pivot) ++lost;
            if (v.size()==1) stack.push_back(r);
        }
    }
    return lost;
}

template<int K> int run(bool list) {
    long long examined=0, covered_ac=0, unique_ac=0;
    map<Digits,Part> reps;
    auto count_rep=[&](Part c){++examined;reps.emplace(key(c),c);};
    cover<K>(all,0,{},count_rep);
    vector<Side> sides;
    for(auto item:reps) {
        Part c=item.second;
        auto add_side=[&](Part a) {
            covered_ac++;
            Mask ca=0,cc=0;
            if(!disjoint(a,c,ca,cc))return;
            unique_ac++;
            sides.push_back({a,c,ca,cc});
        };
        cover<9-K>(all,all&~c.cover,{},add_side);
    }
    cout<<"Smallest group size "<<K<<". Labelled sets "<<examined<<", representatives "<<reps.size()
        <<", AC covered "<<covered_ac<<", unique forced columns "<<unique_ac
        <<"\n"<<flush;
    vector<Totals> results(sides.size());
#ifdef _OPENMP
#pragma omp parallel for num_threads(2) schedule(dynamic)
#endif
    for(int i=0;i<int(sides.size());i++) {
        Side s=sides[i];auto& stat=results[i];
        auto test=[&](Part b) {
            ++stat.all_cover;
            Mask ca=s.block_a, cc=s.block_c, cb=0;
            if(!disjoint(b,s.c,cb,cc) || !disjoint(s.a,b,ca,cb))return;
            ++stat.isolated;
            stat.pending.push_back({s.a,b,s.c});
        };
        // B must fill all holes of A and all holes of C, with overlap
        // across different groups permitted. Both orders of A,B are kept.
        cover<7>(all,all & ~(s.a.cover & s.c.cover),{},test);
    }
    long long count=0, passed=0;
    int minimum=244, open=0;
    for(const auto& r:results) {
        count+=r.all_cover;passed+=r.isolated;
        for(auto w:r.pending) {
            vector<int> support;
            for(int i=0;i<3;i++)for(int x:w[i].words())support.push_back(81*i+x);
            int lost=empty_rows(support);
            minimum=min(minimum,lost);
            if (lost<2) ++open;
            if (list || lost<2) {
                cout<<"P";
                for(int t:support) cout<<" "<<t;
                cout<<"\n";
            }
        }
    }
    cout<<"ABC covered "<<count<<", distinct forced columns "<<passed;
    if (passed) cout<<", minimum loss after pivots "<<minimum;
    cout<<", unresolved "<<open<<"\n"<<flush;
    return open;
}
}
int main(int argc, char** argv){
    if (argc>2 || (argc==2 && string(argv[1])!="--list")) {
        cerr<<"Usage: seven [--list]\n"; return 2;
    }
    bool list=argc==2;
    prepare();
    int open=run<2>(list);
    open+=run<3>(list);
    open+=run<4>(list);
    return open!=0;
}
