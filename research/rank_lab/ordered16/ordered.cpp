// Fresh enumeration of the five splits at exactly 16 elementary terms.
// Read no inputs. Compare outputs to the published tables only afterwards.
// GCC, C++17, optional OpenMP. See README.md for definitions and limits.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using M = unsigned __int128;
using W = array<int, 7>;
using Support = array<int,16>;
constexpr M ALL = (M(1)<<81)-1;
M cover[81], future[82];
int digits[81][4], limitPair[82];
int leftEnd[3240], rightEnd[3240];
struct Block { U touches[81]; };
Block blocks[51];
int bit(M x) {
    return U(x) ? __builtin_ctzll(U(x)) : 64+__builtin_ctzll(U(x>>64));
}
void init() {
    for(int t=0;t<81;++t)
        for(int d=0,p=1;d<4;++d,p*=3) digits[t][d]=t/p%3;
    for(int t=80;t>=0;--t) {
        for(int r=0;r<81;++r) {
            bool hit=true;
            for(int d=0;d<4;++d) if(digits[t][d]==digits[r][d]) hit=false;
            if(hit) cover[t] |= M(1)<<r;
        }
        future[t]=future[t+1]|cover[t];
    }
    int N=0;
    for(int i=80;i>=0;--i) {
        for(int j=i+1;j<81;++j,++N) {
            leftEnd[N]=i; rightEnd[N]=j;
            for(M rows=cover[i]|cover[j];rows;rows&=rows-1)
                blocks[N/64].touches[bit(rows)] |= U(1)<<(N%64);
        }
        limitPair[i]=N;
    }
    assert(N==3240);
}
// Index terminal pairs by decreasing smaller element. For a prefix ending at
// start-1, exactly the first limitPair[start] pairs extend the sorted subset.
template<int K, int D, class F>
void generate(W &w,int start,M gaps,M used,F &emit) {
    if(gaps & ~future[start]) return;
    if constexpr(D<K-2) {
        for(int i=start;i<=81-(K-D);++i) {
            w[D]=i;
            generate<K,D+1>(w,i+1,gaps & ~cover[i],used|cover[i],emit);
        }
    } else {
        int n=limitPair[start];
        for(int b=0;b*64<n;++b) {
            U ok=~U(0);
            if(n-b*64<64) ok=(U(1)<<(n-b*64))-1;
            for(M r=gaps;r && ok;r&=r-1) ok &= blocks[b].touches[bit(r)];
            for(;ok;ok&=ok-1) {
                int p=b*64+__builtin_ctzll(ok);
                w[K-2]=leftEnd[p]; w[K-1]=rightEnd[p];
                emit(w,used|cover[leftEnd[p]]|cover[rightEnd[p]]);
            }
        }
    }
}
template<int N>
M singleColumns(const W &g,M others) {
    // Rows hit by exactly one member of g and no member of the other group.
    M once=0, any=0;
    for(int k=0;k<N;k++) {
        M h=cover[g[k]];
        once=(once & ~h)|(h & ~any);
        any|=h;
    }
    M cols=0, rows=once & ~others;
    for(int k=0;k<N;k++) {
        int t=g[k];
        for(M r=rows&cover[t];r;r&=r-1) {
            M c=M(1)<<(120-t-bit(r));
            if(cols&c) return ALL;
            cols|=c;
        }
    }
    return cols;
}
using Perm=array<int,81>;
vector<Perm> symmetry() {
    vector<Perm> group;
    array<int,4> axis{0,1,2,3};
    do {
        // All digit permutations of 0,1,2 are x -> a*x+b mod 3, a=1 or 2.
        for(int s=0;s<1296;s++) {
            Perm p{};
            for(int x=0;x<81;x++) {
                int code=s;
                for(int d:axis) {
                    int a=1+(code%6)/3, b=code%3;
                    p[x]=3*p[x]+(a*digits[x][d]+b)%3;
                    code/=6;
                }
            }
            group.push_back(p);
        }
    } while(next_permutation(axis.begin(),axis.end()));
    return group;
}
struct Result {
    W c{};
    int weight=0;
    array<long long,7> count{};
    vector<Support> passed;
};
vector<Result> extend(const vector<Result>& old,int k,const vector<Perm>& group) {
    // Any proper initial segment of an orbit minimum is also minimal.
    vector<Result> out;
    for(const auto &base:old) {
        for(int x=(k==1?0:base.c[k-2]+1);x<81;x++) {
            W c=base.c;
            c[k-1]=x;
            int stabilizer=0;
            bool least=true;
            for(const auto &perm:group) {
                W y{};
                for(int i=0;i<k;i++) {
                    int z=perm[c[i]],j=i;
                    while(j && y[j-1]>z) { y[j]=y[j-1];j--; }
                    y[j]=z;
                }
                if(y<c){least=false;break;}
                if(y==c) ++stabilizer;
            }
            if(least) {
                assert(stabilizer && group.size()%stabilizer==0);
                Result r;
                r.c=c; r.weight=int(group.size())/stabilizer;
                out.push_back(r);
            }
        }
    }
    return out;
}
struct First {W w; M coverage; M toC,toA;};
bool balanced(const W &a,const W &b,const W &c) {
    for(int d=0;d<4;d++) {
        int n[3]={};
        for(int j=0;j<5;j++) {
            ++n[digits[a[j]][d]]; ++n[digits[c[j]][d]];
        }
        for(int j=0;j<6;j++) ++n[digits[b[j]][d]];
        if(n[0]<5 || n[1]<5 || n[2]<5) return false;
    }
    return true;
}
template<int A,int B,int C>
void run(Result &r) {
    static_assert(A+B+C==16);
    auto &n=r.count;
    W c=r.c,w{};
    M cc=0;
    for(int i=0;i<C;i++) cc|=cover[c[i]];
    vector<First> first;
    auto addA=[&](const W&a,M ac) {
        ++n[0];
        M aC=singleColumns<A>(a,cc),cA=singleColumns<C>(c,ac);
        if(aC==ALL || cA==ALL) return;
        ++n[1];
        first.push_back({a,ac,aC,cA});
    };
    generate<A,0>(w,0,ALL^cc,0,addA);
    if(first.empty()) return;
    auto addB=[&](const W&b,M bc) {
        ++n[2];
        M cB=singleColumns<C>(c,bc);
        M bC=singleColumns<B>(b,cc);
        bool ok=cB!=ALL && bC!=ALL;
        if(ok) ++n[3];
        if(B!=7 && !ok) return;
        M gaps=ALL^bc;
        for(const auto &e:first) {
            if(gaps & ~e.coverage) continue;
            if(C==5 && !balanced(e.w,b,c)) continue;
            if(A==6 && B==6 && e.w>b) continue;
            ++n[4];
            if(!ok) continue;
            if(A==6 && B==6) {
                if(e.toC&bC) continue;
                ++n[5];
            }
            M aB=singleColumns<A>(e.w,bc),bA=singleColumns<B>(b,e.coverage);
            if(aB==ALL || bA==ALL) continue;
            if(C==5) ++n[5];
            if((e.toC&bC)||(e.toA&bA)||(aB&cB)) continue;
            ++n[6];
            Support x{};
            for(int i=0;i<A;i++) x[i]=e.w[i];
            for(int i=0;i<B;i++) x[i+A]=b[i]+81;
            for(int i=0;i<C;i++) x[i+A+B]=c[i]+162;
            r.passed.push_back(x);
        }
    };
    generate<B,0>(w,0,ALL^cc,0,addB);
}
template<int A,int B,int C>
void split(vector<Result> reps) {
    string label=to_string(A)+to_string(B)+to_string(C);
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<int(reps.size());i++) run<A,B,C>(reps[i]);
    ofstream sums(label+".counts"),sets(label+".sets");
    if(!sums||!sets) throw runtime_error("Cannot create result files");
    array<long long,7> totals{};
    vector<Support> result;
    for(auto &r:reps) {
        for(int j=0;j<C;j++) sums<<r.c[j]<<' ';
        sums<<r.weight;
        for(int i=0;i<7;i++) {
            if(i!=5 || B!=7) sums<<' '<<r.count[i];
            totals[i]+=r.count[i];
        }
        sums<<'\n';
        result.insert(result.end(),r.passed.begin(),r.passed.end());
    }
    sort(result.begin(),result.end());
    for(auto &a:result) {
        for(int i=0;i<16;i++) sets<<(i?" ":"")<<a[i];
        sets<<'\n';
    }
    if(!sums.flush()||!sets.flush()) throw runtime_error("Output failure");
    cout<<label;
    for(int i=0;i<7;i++) if(i!=5 || B!=7) cout<<' '<<totals[i];
    cout<<endl;
}
int main() {
    init();
    auto group=symmetry();
    vector<Result> reps(1);
    for(int k=1;k<=5;k++) {
        reps=extend(reps,k,group);
        long long weights=0;
        for(const auto &r:reps) weights+=r.weight;
        cout<<"Suffix size "<<k<<", classes "<<reps.size()<<", weight "<<weights<<endl;
        if(k==2) split<7,7,2>(reps);
        if(k==3) split<6,7,3>(reps);
        if(k==4) {split<5,7,4>(reps);split<6,6,4>(reps);}
        if(k==5) split<5,6,5>(reps);
    }
}
