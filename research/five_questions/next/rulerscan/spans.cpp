// Exhaustive binary-mask search for the shortest damaged rulers.
// Build with GNU C++17, a 64-bit target and hardware population counts.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using Word = std::uint64_t;
using namespace std;
void require(bool ok) {
    if (!ok) throw logic_error("Ruler verification failed");
}

Word choose(int a, int b) {
    Word value = 1;
    for (int i = 1; i <= b; ++i) value = value * (a+1-i) / i;
    return value;
}

// R = reflection of A about L/2. Shift R to reflect about (x+y)/2.
// Bit shifts that discard high or low positions remove only positions
// outside the ruler. Count terminal sites in arithmetic runs.
inline int distance_by_runs(Word A, Word R, int L, int x, int y) {
    int k = x+y-L;
    Word reflected = k < 0 ? R >> -k : R << k;
    Word S = A & ~reflected;
    return __builtin_popcountll(S & ~(S >> abs(x-y)));
}

// Read the marks outward from the middle. Every internal pair is tested
// unless an earlier one has already failed.
inline bool passes(Word A, Word R, int L, int q) {
    Word halves[2] = { (A >> 1) & ((1ULL << (L/2))-1),
                       (R >> 1) & ((1ULL << ((L-1)/2))-1) };
    int sites[48], m=0;
    for (;;) {
        Word remaining = halves[0] | halves[1];
        if (!remaining) return true;
        int offset=63-__builtin_clzll(remaining);
        int side=(halves[0] >> offset) ? 0 : 1;
        halves[side] ^= 1ULL << offset;
        int x=side ? L-1-offset : offset+1;
        for (int j=m-1; j>=0; --j)
            if (distance_by_runs(A,R,L,x,sites[j]) < q) return false;
        sites[m++]=x;
    }
}

vector<int> unpack(Word A, int L) {
    vector<int> marks;
    for (int i=0;i<=L;++i) if ((A >> i)&1) marks.push_back(i);
    return marks;
}

// Directly count actual positive distances left after each deletion.
// This check does not use the two-layer encoding or the run identity.
int verify(Word A, Word R, int L) {
    auto marks=unpack(A,L);
    int n=marks.size(), least=n;
    vector<vector<int>> deck(n,vector<int>(L+1));
    for (int x=1;x<n-1;++x)
        for (int a=0;a<n;++a) if (a!=x)
            for (int b=0;b<a;++b) if (b!=x)
                ++deck[x][marks[a]-marks[b]];
    for (int x=1;x<n-1;++x) for (int y=1;y<x;++y) {
        int d=0;
        for (int r=1;r<=L;++r) d+=max(0,deck[x][r]-deck[y][r]);
        require(d==distance_by_runs(A,R,L,marks[x],marks[y]));
        least=min(least,d);
    }
    return least;
}

struct Half {Word left,right;};
Word scan(int n,int L) {
    int q=(n-1)/2, h=(L-1)/2;
    vector<vector<Half>> lists(h+1);
    for (Word B=0;B<(1ULL<<h);++B) {
        Word left=1|(B<<1),right=0;
        for(int j=0;j<=h;++j) if ((left>>j)&1) right|=1ULL<<(L-j);
        lists[__builtin_popcountll(B)].push_back({left,right});
    }
    vector<vector<int>> winners;
    Word represented=0;
    for (int mid=0;mid<=1-L%2;++mid) {
        Word centre=Word(mid)<<(L/2);
        for(int i=0;i<=h;++i) {
            int j=n-2-mid-i;
            // Reflection exchanges the halves. Enumerate one orientation
            // and include its reverse, except for symmetric masks.
            if(j<i || j>h) continue;
            for (size_t a=0;a<lists[i].size();++a) {
                const Half u=lists[i][a];
                for (size_t b=i==j?a:0;b<lists[j].size();++b) {
                    const Half v=lists[j][b];
                    Word A=u.left|v.right|centre,R=v.left|u.right|centre;
                    represented+=1+(A!=R);
                    bool ok=passes(A,R,L,q);
                    if(ok || n<=10) require(ok==(verify(A,R,L)>=q));
                    if(ok) {
                        require(A!=R && verify(R,A,L)>=q);
                        winners.push_back(unpack(A,L));
                        winners.push_back(unpack(R,L));
                    }
                }
            }
        }
    }
    require(represented==choose(L-1,n-2));
    if (winners.empty()) return 0;
    sort(winners.begin(),winners.end());
    require(adjacent_find(winners.begin(),winners.end())==winners.end());
    cout<<"n "<<n<<" target "<<q<<" span "<<L<<" represented "
        <<choose(L,n-1)<<" winners "<<winners.size()<<'\n';
    for(const auto &marks:winners) {
        cout<<" ";
        for(int m:marks)cout<<" "<<m;
        cout<<'\n';
    }
    cout.flush();
    return winners.size();
}

int main(int argc,char **argv) {
    int first=argc>1?atoi(argv[1]):4, last=argc>2?atoi(argv[2]):16;
    require(4<=first && first<=last && last<=20);
    for(int n=first;n<=last;++n) {
        int L=n-1;
        while (L<=42 && !scan(n,L)) ++L;
        require(L<=42);
    }
}
