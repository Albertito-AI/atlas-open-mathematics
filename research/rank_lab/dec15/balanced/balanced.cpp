// Balanced 15-tile supports. GNU C++17. No files or random choices.
// Omitted-digit convention, with 0-based indices. Compile without -DNDEBUG.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <unordered_map>
using namespace std;
using Bits = unsigned __int128;
using Freq = uint64_t;
using Five = array<int,5>;
using Transform = array<int,81>;
constexpr Bits all = (Bits(1)<<81)-1;
constexpr Freq target = 0x555555555555ULL; // 12 4-bit counts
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
            f[t] += Freq(1)<<(4*(3*j+digit[t][j]));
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
    void add(const Five& a,int r0,int c0){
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
int slice(const Five& a,const Five& c){
    Rows r;
    r.add(a,0,0); r.add(c,0,81);
    return r.loss(81);
}
int globalLoss(const Five& a,const Five& b,const Five& c){
    Rows r;
    r.add(a,81,162); r.add(a,162,81);
    r.add(b,0,162); r.add(b,162,0);
    r.add(c,0,81); r.add(c,81,0);
    return r.loss(243);
}

struct Side {Five a; Bits gaps; Freq freq; int d;};
// Re-examine only the supports passing the simple singleton test.
// For a row set R and its union of neighbour columns N(R), we need
// |R|-|N(R)| >= 2 to exclude rank 242.
struct Witness {
    array<int,15> tiles{};
    vector<int> rows, cols;
    Witness(const Five& a,const Five& b,const Five& c) {
        for(int i=0;i<5;i++){
            tiles[i]=a[i];tiles[i+5]=81+b[i];tiles[i+10]=162+c[i];
        }
        vector<int> neighbours[243];
        int owner[243];
        fill_n(owner,243,-1);
        for(int r=0;r<243;r++) {
            for(int t:tiles) {
                bool touched=true;
                for(int k=1;k<=81;k*=3)if(r/k%3==t/k%3)touched=false;
                if(touched)neighbours[r].push_back(363-r-t);
            }
            if(neighbours[r].size()==1)owner[neighbours[r][0]]=r;
        }
        // Choose two further rows supported entirely in columns that
        // also support singleton rows. Include their singleton owners.
        for(int r=0;r<243 && rows.size()<2;r++){
            auto& v=neighbours[r];
            if(v.size()>1 && all_of(v.begin(),v.end(),[&](int x){return owner[x]>=0;})){
                rows.push_back(r);
                cols.insert(cols.end(),v.begin(),v.end());
            }
        }
        sort(cols.begin(),cols.end());
        cols.erase(unique(cols.begin(),cols.end()),cols.end());
        for(int x:cols)rows.push_back(owner[x]);
    }
    bool excludes() const {return rows.size()>=cols.size()+2;}
    void print() const {
        printf("CASE");
        for(int t:tiles)printf(" %d",t);
        printf(" ROWS");
        for(int r:rows)printf(" %d",r);
        printf(" COLS");
        for(int x:cols)printf(" %d",x);
        putchar('\n');
    }
};

struct Stats {
    long long cover=0, ok=0, perfect=0, joined=0, compatible=0, survivors=0;
    int minloss=244;
    void add(const Stats& s,int scale){
        cover+=s.cover*scale;ok+=s.ok*scale;perfect+=s.perfect*scale;
        joined+=s.joined*scale;compatible+=s.compatible*scale;
        survivors+=s.survivors*scale;minloss=min(minloss,s.minloss);
    }
    void print() const {
        printf("%lld %lld %lld %lld %lld %lld %d\n",cover,ok,perfect,joined,compatible,survivors,minloss);
    }
};

Stats test(Five c,vector<Witness>& finalCases){
    Stats out;
    Bits holes=all;
    Freq fc=0;
    for(int t:c){holes&=~mask[t];fc+=f[t];}
    vector<Side> sides;
    unordered_map<Freq,vector<int>> index;
    // Every five-subset, including overlaps with c.
    for(int i=0;i<77;i++)for(int j=i+1;j<78;j++)
    for(int k=j+1;k<79;k++)for(int l=k+1;l<80;l++){
        Bits gap4=all&~(mask[i]|mask[j]|mask[k]|mask[l]);
        Bits left=gap4&holes;
        for(int m=l+1;m<81;m++){
            Bits gap=left&~mask[m];
            if(gap&(gap-1))continue;
            out.cover++;
            Five a{i,j,k,l,m};
            int d=slice(a,c);
            if(d>1)continue;
            out.ok++;
            if(!d)out.perfect++;
            Freq fa=f[i]+f[j]+f[k]+f[l]+f[m];
            index[fa].push_back(sides.size());
            sides.push_back({a,gap4&~mask[m],fa,d});
        }
    }
    for(int i=0;i<int(sides.size());i++){
        auto &a=sides[i];
        auto found=index.find(target-fc-a.freq);
        if(found==index.end())continue;
        for(int j:found->second){
            if(i>j)continue;
            auto &b=sides[j];
            assert(a.freq+b.freq+fc==target);
            out.joined++;
            int room=1-a.d-b.d;
            if(room<0)continue;
            Bits missed=a.gaps&b.gaps;
            if((missed&(missed-1))||(room==0 && missed))continue;
            if(slice(a.a,b.a)>room)continue;
            out.compatible++;
            int d=globalLoss(a.a,b.a,c);
            out.minloss=min(d,out.minloss);
            if(d<2){
                out.survivors++;
                finalCases.emplace_back(a.a,b.a,c);
            }
        }
    }
    return out;
}

int main(){
    setvbuf(stdout,nullptr,_IOLBF,0);
    init();
    auto r=reps();
    vector<Stats> stats(r.size());
    vector<vector<Witness>> cases(r.size());
    printf("index C0 C1 C2 C3 C4 weight ACcoverage ACpass ACperfect balanced slicePass singletonPass minloss(244=none)\n");
    #pragma omp parallel for schedule(dynamic) num_threads(2) ordered
    for(int i=0;i<int(r.size());i++){
        stats[i]=test(r[i].c,cases[i]);
        #pragma omp ordered
        {
            printf("%d",i+1);
            for(int t:r[i].c)printf(" %d",t);
            printf(" %d ",r[i].size);stats[i].print();
        }
    }
    Stats u,w;
    for(int i=0;i<int(r.size());i++){u.add(stats[i],1);w.add(stats[i],r[i].size);}
    printf("Unweighted ");u.print();
    printf("Weighted ");w.print();
    long long rejected=0;
    for(auto& group:cases)for(auto& w:group) {
        w.print();
        if(w.excludes())rejected++;
    }
    printf("Column witnesses %lld, remaining %lld\n",rejected,u.survivors-rejected);
    return u.survivors==rejected?0:1;
}
