// Tan Rank Lab | Private verification draft, 15 December 2026
// Omitted-digit convention. Compile with g++ -std=c++17 -O3 cover.cpp -o cover
// Requires compiler support for 128-bit unsigned integers. No file or network I/O.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;

using Mask = unsigned __int128; // 81 bits used
using Four = array<int,4>;
using Five = array<int,5>;
constexpr Mask all = (Mask(1)<<81)-1;
Four digits[81];
Mask touch[81]={};

// Sort the four coordinates after renaming the first digit seen in
// each coordinate 0, the next new one 1, and the last 2. Minimise
// over the orders of the four words. Input words are sorted.
Four canonical(Four words) {
    Four best{81,81,81,81};
    do {
        Four code{};
        for (int j=0;j<4;j++) {
            int name[3]={-1,-1,-1}, next=0;
            for (int t:words) {
                int d=digits[t][j];
                if (name[d]<0) name[d]=next++;
                code[j]=3*code[j]+name[d];
            }
        }
        sort(code.begin(),code.end());
        best=min(best,code);
    } while (next_permutation(words.begin(),words.end()));
    return best;
}

void prepare() {
    for (int t=0;t<81;t++) {
        int u=t;
        for (int j=3;j>=0;j--) { digits[t][j]=u%3; u/=3; }
    }
    for (int t=0;t<81;t++) for (int r=0;r<81;r++) {
        bool ok=true;
        for (int j=0;j<4;j++) if (digits[t][j]==digits[r][j]) ok=false;
        if (ok) touch[t] |= Mask(1)<<r;
    }
}

// A singleton row points into one column. Rows with the same sole
// column span at most one dimension, regardless of coefficients.
int loss(const Five& a,const Five& b,const Four& c) {
    int degree[243]={}, sole[243]={};
    auto add=[&](int t) {
        for (int r=0;r<243;r++) {
            int u=t,v=r;
            bool ok=true;
            for (int j=0;j<5;j++) {
                if (u%3==v%3) {ok=false; break;}
                u/=3; v/=3;
            }
            if (ok) {
                degree[r]++;
                // Each digit of row, omission and column sums to 3.
                // Thus col = 3*(81+27+9+3+1) - t - r.
                sole[r]=363-t-r;
            }
        }
    };
    for (int t:a) add(t);
    for (int t:b) add(81+t);
    for (int t:c) add(162+t);
    bool seen[243]={};
    int d=0;
    for (int r=0;r<243;r++) {
        if (!degree[r]) d++;
        if (degree[r]==1) {
            if (sole[r]<0 || sole[r]>=243) throw logic_error("column");
            if (seen[sole[r]]) d++;
            seen[sole[r]]=true;
        }
    }
    return d;
}

struct Part {Five words; Mask covered; int miss;};
int main() {
    prepare();
    map<Four, Four> reps;
    int tested=0;
    for (int i=0;i<78;i++) for (int j=i+1;j<79;j++)
    for (int k=j+1;k<80;k++) for (int l=k+1;l<81;l++) {
        Four c{i,j,k,l};
        reps.emplace(canonical(c),c);
        tested++;
    }
    cout<<"Four-sets "<<tested<<", representatives "<<reps.size()<<"\n";
    long long part[2]={}, pairs[2]={};
    int least[2]={244,244};
    // No restrictions on the last four digit frequencies.
    for (const auto& entry:reps) {
        Four c=entry.second;
        Mask outside=all;
        for (int t:c) outside &= ~touch[t];
        vector<Part> options;
        // A may intersect C. Enumerate all 81 choose 5 subsets.
        for (int i=0;i<77;i++) for (int j=i+1;j<78;j++)
        for (int k=j+1;k<79;k++) for (int l=k+1;l<80;l++) {
            Mask four=touch[i]|touch[j]|touch[k]|touch[l];
            Mask need=outside & ~four;
            for (int m=l+1;m<81;m++) {
                Mask gap=need & ~touch[m];
                if ((gap & (gap-1))!=0) continue; // more than one missing bit
                int miss=gap!=0;
                options.push_back({{i,j,k,l,m},four|touch[m],miss});
                part[miss]++;
            }
        }
        // A and B may overlap or be equal. Swapping them is a
        // relabelling of the first coordinate, so take i <= j.
        for (size_t i=0;i<options.size();i++) {
            const auto& a=options[i];
            for (size_t j=i;j<options.size();j++) {
                const auto& b=options[j];
                int miss=a.miss+b.miss;
                if (miss>1) continue;
                Mask gap=all & ~(a.covered | b.covered);
                if ((gap & (gap-1))!=0) continue;
                miss+=(gap!=0);
                if (miss>1) continue;
                int d=loss(a.words,b.words,c);
                if (d<2) {
                    cerr<<"Counterexample to the defect test. Inspect these omissions:\n";
                    for (int t:a.words) cerr<<t<<" ";
                    for (int t:b.words) cerr<<t+81<<" ";
                    for (int t:c) cerr<<t+162<<" ";
                    cerr<<"\n"; return 1;
                }
                pairs[miss]++;
                least[miss]=min(least[miss],d);
            }
        }
    }
    for (int i=0;i<2;i++) {
        cout<<"Missing "<<i<<": AC options "<<part[i]<<", ABC cases "
            <<pairs[i]<<", minimum row loss "<<least[i]<<"\n";
        if (!pairs[i]) return 2;
    }
    cout<<"No 5+5+4 support has row loss below two.\n";
}
