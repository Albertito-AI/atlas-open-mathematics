// Tan Rank Lab | 16 terms with a coordinate split 6,6,4.
// Build: g++ -std=c++17 -O3 split664.cpp -o split664
// Run: ./split664
// The input convention is the omitted digit, most significant first.
// See split664.md for the argument that reduces the question to this test.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
using Mask = unsigned __int128;
using Six = array<int,6>;
using Four = array<int,4>;
constexpr Mask all = (Mask(1)<<81)-1;
Mask touch[81];
int dst[81][81];
int edge[81][16];
int bit(Mask s) { // least nonzero bit
    return (uint64_t)s ? __builtin_ctzll((uint64_t)s) : 64+__builtin_ctzll((uint64_t)(s>>64));
}
Mask unit(int i) {return Mask(1)<<i;}

vector<Four> setup() {
    Four words[81];
    for(int i=0;i<81;i++) words[i]={i/27,i/9%3,i/3%3,i%3};
    for(int t=0;t<81;t++) {
        int n=0;
        for(int r=0;r<81;r++) {
            int x=0;
            for(int j=0;j<4;j++) {
                int a=words[t][j], b=words[r][j];
                if(a==b){x=-1; break;}
                x=x*3+(3-a-b);
            }
            dst[t][r]=x;
            if(x>=0){edge[t][n++]=r;touch[t]|=unit(r);}
        }
        assert(n==16);
    }
    // Build every digit renaming and coordinate permutation of the last four digits.
    vector<array<int,81>> group;
    const int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    Four order={0,1,2,3};
    do{
        for(int k=0;k<6*6*6*6;k++) {
            array<int,81> f{};
            for(int i=0;i<81;i++) {
                int p=k;
                for(int d:order){f[i]=3*f[i]+P[p%6][words[i][d]];p/=6;}
            }
            group.push_back(f);
        }
    }while(next_permutation(order.begin(),order.end()));
    auto key=[](Four x){return ((x[0]*81+x[1])*81+x[2])*81+x[3];};
    vector<bool> marked(81*81*81*81);
    vector<Four> reps;
    int visits=0, tagged=0;
    for(int i=0;i<78;i++)for(int j=i+1;j<79;j++)
    for(int k=j+1;k<80;k++)for(int l=k+1;l<81;l++) {
        visits++;
        if(marked[key({i,j,k,l})])continue;
        reps.push_back({i,j,k,l});
        for(const auto& f:group) {
            Four u={f[i],f[j],f[k],f[l]};
            sort(u.begin(),u.end());
            auto id=key(u);
            if(!marked[id]){marked[id]=true;tagged++;}
        }
    }
    assert(visits==tagged);
    printf("%d four-sets, %zu transformations, %zu representatives\n",visits,group.size(),reps.size());
    return reps;
}

struct Graph {
    int deg[243], nb[243][16];
    void clear(int n){fill_n(deg,n,0);}
    template<size_t N> void add(const array<int,N>& tiles,int row,int col){
        for(int t:tiles)for(int r:edge[t])nb[row+r][deg[row+r]++]=col+dst[t][r];
    }
    // Two singleton rows in one column would give a two-row dependence.
    bool duplicate() const {
        bool seen[243]={};
        for(int r=0;r<243;r++) if(deg[r]==1){
            int x=nb[r][0];
            if(seen[x])return true;
            seen[x]=true;
        }
        return false;
    }

    // Deleting a singleton row and its column costs at most one rank.
    // Deleting an empty row costs no rank. Two empty rows suffice.
    int peel() const {
        bool removed[243]={}, occupied[243]={};
        int missing=0;
        bool change=true;
        while(change) {
            change=false;
            for(int r=0;r<243;r++)if(!removed[r]) {
                int free=0,last=-1;
                for(int j=0;j<deg[r];j++) {
                    int x=nb[r][j];
                    if(!occupied[x]){free++;last=x;}
                }
                if(free<2) {
                    removed[r]=true;
                    change=true;
                    if(free)occupied[last]=true;
                    else missing++;
                }
            }
        }
        return missing;
    }
};

struct Part {Six a; Mask cover,forced;};
using Stats=array<long long,6>;
struct Check {
    Four c;
    Six a;
    Mask ccover=0;
    vector<Part> parts;
    Stats stats{};
    int leastLoss=244;
    Graph graph;
    void record() {
        stats[0]++;
        graph.clear(81);graph.add(a,0,0);graph.add(c,0,81);
        // In the full matrix the A (or B) terms send this slice into
        // column block 2. C sends it into a different column block.
        Mask forced=0,other=0;
        for(int r=0;r<81;r++) {
            assert(graph.deg[r]);
            if(graph.deg[r]==1) {
                int j=graph.nb[r][0];
                Mask& bank=j<81 ? forced:other;
                Mask b=unit(j%81);
                if(bank&b)return;
                bank|=b;
            }
        }
        stats[1]++;
        Mask cover=0;
        for(int t:a)cover|=touch[t];
        parts.push_back({a,cover,forced});
    }
    // If every row is already covered, complete in ascending order.
    void fill(int n,Mask available) {
        if(n==6){record();return;}
        while(available){
            int t=bit(available);
            available&=available-1;
            a[n]=t;
            fill(n+1,available);
        }
    }
    // Partition remaining sets by their first available tile covering a chosen row.
    void extend(int n, Mask need, Mask available) {
        if(!need){fill(n,available);return;}
        if(n==5) {
            while(need&&available) {
                available &= touch[bit(need)];
                need &= need-1;
            }
            while(available) {a[n]=bit(available);record();available&=available-1;}
            return;
        }
        Mask choices=touch[bit(need)]&available;
        while(choices) {
            int t=bit(choices);
            choices&=choices-1;
            available&=~unit(t);
            a[n]=t;
            extend(n+1,need&~touch[t],available);
        }
    }
    void scan(){
        for(int t:c)ccover|=touch[t];
        // A is allowed to overlap C. The identical list is available
        // for B. A and B may overlap or coincide, and may be exchanged.
#ifdef LEX
        // Optional alternative: choose five increasing indices. The sixth
        // must be larger than the fifth and touch every outstanding row.
        for(int i=0;i<76;i++)for(int j=i+1;j<77;j++)
        for(int k=j+1;k<78;k++)for(int l=k+1;l<79;l++) {
            Mask need=all&~(ccover|touch[i]|touch[j]|touch[k]|touch[l]);
            for(int m=l+1;m<80;m++){
                Mask gap=need&~touch[m];
                Mask opts=all&~(unit(m+1)-1);
                while(gap&&opts){opts&=touch[bit(gap)];gap&=gap-1;}
                while(opts){a={i,j,k,l,m,bit(opts)};record();opts&=opts-1;}
            }
        }
#else
        extend(0,all&~ccover,all);
#endif
        for(size_t i=0;i<parts.size();i++)for(size_t j=i;j<parts.size();j++) {
            const Part& p=parts[i]; const Part& q=parts[j];
            if((p.cover|q.cover)!=all)continue;
            stats[2]++;
            // Singletons in the two slices cannot use the same column in block 2.
            if(p.forced&q.forced)continue;
            stats[3]++;
            // A,B,C respectively prefix 0,1,2. A block contributes whenever
            // its prefix differs from both row and column prefixes, which
            // must in turn differ from each other.
            graph.clear(243);
            graph.add(q.a,0,162);graph.add(c,0,81);
            graph.add(p.a,81,162);graph.add(c,81,0);
            graph.add(p.a,162,81);graph.add(q.a,162,0);
            if(graph.duplicate())continue;
            stats[4]++;
            int losses=graph.peel();
            leastLoss=min(leastLoss,losses);
            if(losses>=2)continue;
            stats[5]++;
            if(stats[5]<10){
                printf("SURVIVOR");
                for(int t:p.a)printf(" %d",t);
                for(int t:q.a)printf(" %d",81+t);
                for(int t:c)printf(" %d",162+t);
                printf("\n");
            }
        }
    }
};

int main(){
    setvbuf(stdout,nullptr,_IOLBF,0);
    auto reps=setup();
    Stats totals{};
    printf("rep C0 C1 C2 C3 ACcovers ACsimple ABcovers crossOK globalSimple unresolved\n");
    int leastLoss=244,k=0;
    for(auto c:reps){
        Check check;
        check.c=c;check.scan();
        leastLoss=min(leastLoss,check.leastLoss);
        printf("%d %d %d %d %d",++k,c[0],c[1],c[2],c[3]);
        for(size_t j=0;j<totals.size();j++){totals[j]+=check.stats[j];printf(" %lld",check.stats[j]);}
        printf("\n");
    }
    printf("TOTAL");for(auto v:totals)printf(" %lld",v);printf("\n");
    if(totals[4])printf("Minimum empty rows among peeled candidates: %d\n",leastLoss);
    if(totals[5]||!totals[4])return 1;
    printf("All retained cases fail the rank-242 test.\n");
}
