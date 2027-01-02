// 6,5,5 16-tile supports. GNU C++17. No files or random choices.
// Omitted-digit convention, with 0-based indices. Compile without -DNDEBUG.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
using Bits = unsigned __int128;
using Freq = uint64_t;
using Five = array<int,5>;
using Six = array<int,6>;
using Transform = array<int,81>;
constexpr Bits all = (Bits(1)<<81)-1;
int digit[81][4];
Bits mask[81];
Freq f[81];
int col[81][81],support[81][16];
int choose[82][6];

void init() {
    for (int i=0;i<=81;i++) {
        choose[i][0]=1;
        if(i) for (int j=1;j<=5;j++)
            choose[i][j]=choose[i-1][j]+choose[i-1][j-1];
    }
    for(int t=0;t<81;t++){
        int x=t;
        for(int j=3;j>=0;j--) {
            digit[t][j]=x%3; x/=3;
            f[t] += Freq(1)<<(5*(3*j+digit[t][j]));
        }
    }
    for(int t=0;t<81;t++){
        int k=0;
        for(int r=0;r<81;r++){
            int x=0;
            for(int j=0;j<4;j++){
                int u=digit[r][j],v=digit[t][j];
                if(u==v){x=-1;break;}
                x=3*x+3-u-v;
            }
            col[t][r]=x;
            if(x>=0){
                mask[t]|=Bits(1)<<r;
                support[t][k++]=r;
            }
        }
        assert(k==16);
    }
}

int index5(const Five& s){
    int x=0;
    for(int j=0;j<5;j++)x+=choose[s[j]][j+1];
    return x;
}

struct Orbit { Five c; int size; };
vector<Orbit> reps() {
    // All 4! * (3!)^4 simultaneous tail relabellings.
    int p[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    vector<Transform> group;
    array<int,4> perm{0,1,2,3};
    do {
        for(int code=0;code<1296;code++){
            Transform tr{};
            for(int t=0;t<81;t++){
                int z=code;
                for(int j:perm){
                    tr[t]=tr[t]*3+p[z%6][digit[t][j]];
                    z/=6;
                }
            }
            group.push_back(tr);
        }
    }while(next_permutation(perm.begin(),perm.end()));
    assert(group.size()==31104);
    vector<bool> seen(choose[81][5]);
    vector<Orbit> out;
    int total=0;
    for(int i=0;i<77;i++)for(int j=i+1;j<78;j++)
    for(int k=j+1;k<79;k++)for(int l=k+1;l<80;l++)
    for(int m=l+1;m<81;m++){
        Five c{i,j,k,l,m};
        if(seen[index5(c)])continue;
        int w=0;
        for(auto &tr:group){
            Five s{tr[i],tr[j],tr[k],tr[l],tr[m]};
            sort(s.begin(),s.end());
            int id=index5(s);
            if(!seen[id]){seen[id]=true;w++;}
        }
        assert(w && 31104%w==0);
        total+=w;
        out.push_back({c,w});
    }
    assert(total==choose[81][5]);
    printf("C classes %zu, sum of weights %d\n",out.size(),total);
    return out;
}

// The loss is the number of zero rows plus the number of repeated
// one-entry rows pointing at a column already used by a one-entry row.
struct Rows {
    int degree[243]={},last[243];
    template<class T> void add(const T& a,int r0,int c0){
        for(int t:a) for(int r:support[t]){
            degree[r+r0]++;
            last[r+r0]=col[t][r]+c0;
        }
    }
    int loss(int n){
        bool seen[243]={};
        int sum=0;
        for(int r=0;r<n;r++){
            if(degree[r]==0)sum++;
            if(degree[r]==1){
                sum+=seen[last[r]];
                seen[last[r]]=true;
            }
        }
        return sum;
    }
};
template<class T> int slice(const Five& a,const T& c){
    Rows r;
    r.add(a,0,0); r.add(c,0,81);
    return r.loss(81);
}
struct Graph {
    int degree[243]={},nb[243][16],match[243],seen[243]={},stamp=0;
    template<class T> void add(const T& a,int r0,int c0){
        for(int t:a) for(int r:support[t])nb[r+r0][degree[r+r0]++]=col[t][r]+c0;
    }
    bool aug(int r) {
        if(seen[r]==stamp)return false;
        seen[r]=stamp;
        for(int i=0;i<degree[r];i++) {
            int c=nb[r][i];
            if(match[c]<0||aug(match[c])) {
                match[c]=r;return true;
            }
        }
        return false;
    }
    int loss() {
        fill_n(match,243,-1);
        int missing=0;
        for(int r=0;r<243;r++){
            stamp++;
            if(!aug(r))missing++;
        }
        // Produce a deficient row set by alternating paths from the
        // unmatched rows. Check its full column neighbourhood afresh.
        bool rows[243], cols[243]={};
        fill_n(rows,243,true);
        for(int c=0;c<243;c++)if(match[c]>=0)rows[match[c]]=false;
        bool changed=true;
        while(changed){
            changed=false;
            for(int r=0;r<243;r++)if(rows[r])
                for(int j=0;j<degree[r];j++){
                    int c=nb[r][j];
                    assert(match[c]>=0);
                    if(!rows[match[c]]){rows[match[c]]=true;changed=true;}
                }
        }
        for(int r=0;r<243;r++)if(rows[r]){
            for(int j=0;j<degree[r];j++)cols[nb[r][j]]=true;
        }
        int deficit=count(rows,rows+243,true)-count(cols,cols+243,true);
        assert(deficit==missing);
        return deficit;
    }
};
template<class T> struct Part{T words;Bits gaps;Freq f;};
struct Stats{
    long long asc=0,asp=0,bsc=0,bsp=0,both=0,ba=0,global=0,matching=0;
    int minimum=244;
    void print()const{
        printf("%lld %lld %lld %lld %lld %lld %lld %lld %d\n",
               asc,asp,bsc,bsp,both,ba,global,matching,minimum);
    }
    void add(const Stats& s){
        asc+=s.asc;asp+=s.asp;bsc+=s.bsc;bsp+=s.bsp;
        both+=s.both;ba+=s.ba;global+=s.global;matching+=s.matching;
        minimum=min(minimum,s.minimum);
    }
};
inline int first(Bits x){
    return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));
}
struct Case {
    Five c;
    Freq fc=0;
    Bits hc=all;
    Stats stats;
    array<int,6> chosen;
    vector<Part<Five>> fives;
    vector<Part<Six>> sixes;
    vector<array<int,16>> hits;
    Case(Five c):c(c){for(int t:c){hc&=~mask[t];fc+=f[t];}}
    // gap excludes only suffixes covered by the current partial choice.
    // hc excludes suffixes covered by the fixed C. If left is nonempty,
    // choose the least available tile in a completion touching its
    // first row. Earlier tried choices stay excluded from this branch.
    // If no row is missing, take arbitrary remaining tiles in order.
    template<int N> void search(int depth,Bits pool,Bits gap,Freq cnt){
        Bits left=gap&hc;
        if(depth==N){
            if(left)return;
            if constexpr(N==5){
                stats.asc++;
                Five a;
                copy_n(chosen.begin(),5,a.begin());
                if(slice(c,a))return;
                stats.asp++;
                fives.push_back({a,gap,cnt});
            }else{
                stats.bsc++;
                if(slice(c,chosen))return;
                stats.bsp++;
                sixes.push_back({chosen,gap,cnt});
            }
            return;
        }
        Bits choices=pool;
        if(left){
            // Row r touches tile t iff row t touches tile r.
            choices &= mask[first(left)];
            // With one slot left, a single tile must cover every gap.
            if(depth==N-1){
                for(left&=left-1;left&&choices;left&=left-1)
                    // Row r touches tile t iff row t touches tile r.
            choices &= mask[first(left)];
            }
        }
        while(choices){
            int t=first(choices);
            choices &= choices-1;
            pool &= ~(Bits(1)<<t);
            chosen[depth]=t;
            search<N>(depth+1,pool,gap&~mask[t],cnt+f[t]);
        }
    }
    // Twelve counts packed in base 32. No digit can exceed 16.
    // Three integers in {5,6} summing to 16 give the desired pattern.
    bool balanced(Freq h){
        for(int j=0;j<12;j++,h>>=5)if((h&31)!=5&&(h&31)!=6)return false;
        return h==0;
    }
    // The first digit of tiles in A,B,C is 0,1,2 respectively.
    // The two other digits are the row and column block labels.
    void test(){
        search<5>(0,all,all,0);
        if(fives.empty())return;
        search<6>(0,all,all,0);
        for(auto& a:fives)for(auto& b:sixes){
            if(a.gaps&b.gaps)continue;
            if(!balanced(a.f+b.f+fc))continue;
            stats.both++;
            if(slice(a.words,b.words))continue;
            stats.ba++;
            Rows r;
            r.add(a.words,81,162);r.add(a.words,162,81);
            r.add(b.words,0,162);r.add(b.words,162,0);
            r.add(c,0,81);r.add(c,81,0);
            if(r.loss(243))continue;
            stats.global++;
            Graph g;
            g.add(a.words,81,162);g.add(a.words,162,81);
            g.add(b.words,0,162);g.add(b.words,162,0);
            g.add(c,0,81);g.add(c,81,0);
            int d=g.loss();stats.minimum=min(stats.minimum,d);
            if(d<=1){
                stats.matching++;
                array<int,16> h;
                for(int j=0;j<5;j++){h[j]=a.words[j];h[j+11]=162+c[j];}
                for(int j=0;j<6;j++)h[5+j]=81+b.words[j];
                sort(h.begin(),h.end());
                hits.push_back(h);
            }
        }
    }
};
int main(){
    setvbuf(stdout,nullptr,_IOLBF,0);
    init();
    auto r=reps();
    Stats u;
    printf("index C0 C1 C2 C3 C4 weight ACcoverage ACpass BCcoverage BCpass ABcoverage ABpass globalPass matchingPass minloss(244=none)\n");
    #pragma omp parallel for schedule(dynamic) num_threads(2) ordered
    for(int i=0;i<int(r.size());i++){
        Case c(r[i].c);c.test();
        #pragma omp ordered
        {
            printf("%d",i+1);
            for(int t:r[i].c)printf(" %d",t);
            printf(" %d ",r[i].size);c.stats.print();
            for(auto &a:c.hits){printf("HIT");for(int t:a)printf(" %d",t);printf("\n");}
            u.add(c.stats);
        }
    }
    printf("Unweighted ");u.print();
    return u.matching?1:0;
}
