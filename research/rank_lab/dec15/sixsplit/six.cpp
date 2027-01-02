// A finite test for the two unbalanced 15-term configurations.
// g++ -std=c++17 -O3 six.cpp -o six
// Add -fopenmp for an optional two-thread run.
// Requires the unsigned __int128 extension. No input, downloads or files.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;

namespace {
using Mask = unsigned __int128;
constexpr Mask all = (Mask(1)<<81)-1;
using Digits = array<int,4>;
Digits digits[81];
Mask touch[81];
int target[81][81];

int first(Mask x) { // Nonzero input.
    uint64_t lo=uint64_t(x);
    return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll(uint64_t(x>>64));
}
int count_bits(Mask x) {
    return __builtin_popcountll(uint64_t(x)) + __builtin_popcountll(uint64_t(x>>64));
}
bool multiple(Mask x) {return (x&(x-1))!=0;}

void prepare() {
    for (int i=0;i<81;i++) {
        int t=i;
        for (int j=3;j>=0;j--) {digits[i][j]=t%3; t/=3;}
    }
    for (int i=0;i<81;i++) {
        for (int r=0;r<81;r++) {
            int x=0;
            for (int j=0;j<4;j++) {
                int a=digits[i][j], b=digits[r][j];
                if (a==b) {x=-1; break;}
                x=3*x+(3-a-b);
            }
            target[i][r]=x;
            if (x>=0) touch[i]|=Mask(1)<<r;
        }
        if (count_bits(touch[i])!=16) throw logic_error("invalid tail");
    }
}

// Fix the smallest group up to relabelling and permuting suffix coordinates.
template<size_t N> Digits key(array<int,N> c) {
    Digits best{81,81,81,81};
    do {
        Digits res{};
        for (int j=0;j<4;j++) {
            int rename[3]={-1,-1,-1}, next=0;
            for (int t:c) {
                int d=digits[t][j];
                if (rename[d]<0) rename[d]=next++;
                res[j]=3*res[j]+rename[d];
            }
        }
        sort(res.begin(),res.end());
        best=min(best,res);
    } while (next_permutation(c.begin(),c.end()));
    return best;
}

template<size_t N> auto representatives() {
    map<Digits,array<int,N>> reps;
    long long total=0;
    for (int i=0;i<79;i++) for (int j=i+1;j<80;j++)
    for (int k=j+1;k<81;k++) {
        if constexpr (N==3) {
            array<int,3> c{i,j,k};
            reps.emplace(key(c),c); ++total;
        } else {
            for (int l=k+1;l<81;l++) {
                array<int,4> c{i,j,k,l};
                reps.emplace(key(c),c); ++total;
            }
        }
    }
    vector<array<int,N>> out;
    for (const auto& p:reps) out.push_back(p.second);
    cout<<"Size "<<N<<": "<<total<<" sets, "<<out.size()<<" representatives\n"<<flush;
    return out;
}

struct Tiles {
    int size;
    array<int,6> v{};
    Mask coverage=0, repeated=0;
    template<size_t N> explicit Tiles(array<int,N> t):size(int(N)) {
        for (int j=0;j<size;j++) {
            int u=v[j]=t[j];
            repeated |= coverage & touch[u];
            coverage |= touch[u];
        }
    }
};

// A pair of groups p,q supplies the slice of rows of the third prefix.
// 'from_p' records the suffix columns hit by singleton rows via p.
// These columns have prefix q, and conversely for 'from_q'.
struct Slice {
    Mask from_p=0, from_q=0;
    int loss=0;
    void scan(const Tiles& p,Mask single,Mask& hits) {
        for (int j=0;j<p.size;j++) {
            int t=p.v[j];
            Mask left=single & touch[t];
            while (left) {
                int r=first(left);
                left&=left-1;
                Mask bit=Mask(1)<<target[t][r];
                if (hits&bit) ++loss;
                hits|=bit;
            }
        }
    }
    Slice(const Tiles& p,const Tiles& q) {
        Mask holes=all & ~(p.coverage | q.coverage);
        loss=count_bits(holes);
        Mask single=(p.coverage ^ q.coverage) & ~(p.repeated | q.repeated);
        scan(p,single,from_p);
        scan(q,single,from_q);
    }
};

struct Side {Tiles tile; Slice with_c;};
struct Exception {
    vector<int> tiles;
    vector<int> rows, columns;
    int matching=0;
};

// An auditable obstruction for each support surviving the simple tests.
// Row, omission and column digits always sum to three in each position.
// Build the full graph afresh without using the suffix masks.
struct Graph {
    vector<int> adj[243];
    int mate[243];
    bool visited[243];
    bool augment(int r) {
        if (visited[r]) return false;
        visited[r]=true;
        for (int x:adj[r]) {
            if (mate[x]<0 || augment(mate[x])) {
                mate[x]=r;
                return true;
            }
        }
        return false;
    }
    Exception certificate(const Tiles& a,const Tiles& b,const Tiles& c,int expected_loss) {
        Exception w;
        int prefix=0;
        for (auto g:{a,b,c}) {
            for (int j=0;j<g.size;j++) {
                int t=81*prefix+g.v[j];
                w.tiles.push_back(t);
                for (int r=0;r<243;r++) {
                    int u=t,v=r;
                    bool hit=true;
                    for (int k=0;k<5;k++) {
                        if (u%3==v%3) {hit=false; break;}
                        u/=3; v/=3;
                    }
                    if (hit) adj[r].push_back(363-r-t);
                }
            }
            ++prefix;
        }
        bool used[243]={};
        int loss=0;
        for (const auto& list:adj) {
            if (list.empty()) ++loss;
            if (list.size()==1) {
                if (used[list[0]]) ++loss;
                used[list[0]]=true;
            }
        }
        if (loss!=expected_loss) throw logic_error("inconsistent row loss");
        fill(mate,mate+243,-1);
        for (int r=0;r<243;r++) {
            fill(visited,visited+243,false);
            if (augment(r)) ++w.matching;
        }
        // Start with all unmatched rows. Include their adjacent columns and
        // the rows matched to those columns until closure.
        bool rows[243], cols[243]={};
        fill(rows,rows+243,true);
        for (int r:mate) if (r>=0) rows[r]=false;
        bool change=true;
        while (change) {
            change=false;
            for (int r=0;r<243;r++) if (rows[r]) for (int x:adj[r]) {
                cols[x]=true;
                if (mate[x]<0) throw logic_error("incomplete matching");
                if (!rows[mate[x]]) {rows[mate[x]]=true; change=true;}
            }
        }
        for (int r=0;r<243;r++) if (rows[r]) w.rows.push_back(r);
        for (int x=0;x<243;x++) if (cols[x]) w.columns.push_back(x);
        if (243-int(w.rows.size())+int(w.columns.size())!=w.matching)
            throw logic_error("inconsistent matching and cover");
        return w;
    }
};

struct Stats {
    long long near_a=0, near_b=0, kept_a=0, kept_b=0;
    long long pairs=0, first_pass=0, covered=0, too_little_loss=0;
    vector<Exception> cases;
    void combine(const Stats& s) {
        near_a+=s.near_a; near_b+=s.near_b; kept_a+=s.kept_a; kept_b+=s.kept_b;
        pairs+=s.pairs; first_pass+=s.first_pass; covered+=s.covered;
        too_little_loss+=s.too_little_loss;
        cases.insert(cases.end(),s.cases.begin(),s.cases.end());
    }
};

template<int N>
vector<Side> extend(const Tiles& c,long long& near) {
    vector<Side> sides;
    auto keep=[&](auto words) {
        ++near;
        Tiles p(words);
        Slice s(p,c);
        if (s.loss<=1) sides.push_back({p,s});
    };
    for (int i=0;i<77;i++) for (int j=i+1;j<78;j++)
    for (int k=j+1;k<79;k++) for (int l=k+1;l<80;l++) {
        Mask four=touch[i]|touch[j]|touch[k]|touch[l];
        Mask uncovered=all & ~(c.coverage|four);
        for (int m=l+1;m<81;m++) {
            Mask gap=uncovered & ~touch[m];
            if constexpr (N==5) {
                if (!multiple(gap)) keep(array<int,5>{i,j,k,l,m});
            } else {
                // full and near record possible final tiles covering every
                // processed row and all but at most one, respectively.
                Mask full=all & ~((Mask(1)<<(m+1))-1), near_set=full;
                while (gap && near_set) {
                    int r=first(gap);
                    gap &= gap-1;
                    near_set=(near_set & touch[r]) | full;
                    full &= touch[r];
                }
                while (near_set) {
                    int n=first(near_set);
                    near_set &= near_set-1;
                    keep(array<int,6>{i,j,k,l,m,n});
                }
            }
        }
    }
    return sides;
}

template<size_t N> Stats examine(array<int,N> words) {
    Stats s;
    Tiles c(words);
    vector<Side> left=extend<9-N>(c,s.near_a);
    vector<Side> right;
    if constexpr (N==4) {
        if (!left.empty()) right=extend<6>(c,s.near_b);
    } else s.near_b=s.near_a;
    const vector<Side>& partners=N==4 ? right : left;
    s.kept_a=left.size();
    s.kept_b=partners.size();
    for (size_t i=0;i<left.size();i++) {
        const Side& a=left[i];
        for (size_t j=(N==3 ? i : 0);j<partners.size();j++) {
            const Side& b=partners[j];
            ++s.pairs;
            const Slice& ac=a.with_c;
            const Slice& bc=b.with_c;
            int d=ac.loss+bc.loss;
            if (d>1) continue;
            // Both the A+C and B+C slices point into column block C.
            d+=count_bits(ac.from_p & bc.from_p);
            if (d>1) continue;
            ++s.first_pass;
            Mask gap=all & ~(a.tile.coverage|b.tile.coverage);
            if (multiple(gap) || (gap && d)) continue;
            ++s.covered;
            Slice ab(a.tile,b.tile);
            d+=ab.loss;
            // Block A gets contributions from C in AC and B in AB.
            // Block B gets contributions from C in BC and A in AB.
            d+=count_bits(ac.from_q & ab.from_q);
            d+=count_bits(bc.from_q & ab.from_p);
            if (d<2) {
                ++s.too_little_loss;
                s.cases.push_back(Graph().certificate(a.tile,b.tile,c,d));
            }
        }
    }
    return s;
}

template<size_t N> int run() {
    auto reps=representatives<N>();
    vector<Stats> rows(reps.size());
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic) num_threads(2)
#endif
    for (int i=0;i<int(reps.size());i++) rows[i]=examine(reps[i]);
    Stats s;
    for (const auto& r:rows) s.combine(r);
    cout<<"AC near "<<s.near_a<<", kept "<<s.kept_a
        <<"; BC near "<<s.near_b<<", kept "<<s.kept_b
        <<"\nPairs "<<s.pairs<<", first pass "<<s.first_pass
        <<", AB coverage "<<s.covered
        <<", loss < 2 "<<s.too_little_loss<<"\n"<<flush;
    int hits=0;
    for (const auto& w:s.cases) {
        cout<<"Matching "<<w.matching;
        cout<<" T"; for (int t:w.tiles) cout<<" "<<t;
        cout<<" R"; for (int r:w.rows) cout<<" "<<r;
        cout<<" X"; for (int x:w.columns) cout<<" "<<x;
        cout<<"\n";
        if (w.matching>=242) ++hits;
    }
    cout<<"Supports admitting 242 positions in distinct rows and columns: "<<hits<<"\n";
    return hits!=0;
}
}
int main() {
    prepare();
    int result=run<3>();
    result+=run<4>();
    return result;
}
