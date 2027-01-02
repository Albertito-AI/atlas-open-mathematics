// Exploratory simulated annealing. The resulting 17-term certificates
// are verified separately by seventeen.py, with no random search.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
using namespace std;

struct Row {
    unsigned long long bits[4]{};
    void set(int d) { bits[d>>6] |= 1ULL << (d&63); }
    int first() const {
        for (int j=0; j<4; j++)
            if (bits[j]) return (j<<6) + __builtin_ctzll(bits[j]);
        return -1;
    }
    void operator^=(const Row& other) {
        for (int i=0; i<4; i++) bits[i] ^= other.bits[i];
    }
};

int hits[243][32];
constexpr int powers[] = {1,3,9,27,81};
int digit(int i, int p) { return i/p%3; }

// t is a pair ordinal. Its omitted-digit label is 242-t.
// If row i is touched, the only column is 363-(242-t)-i.
void initialise() {
    for (int t=0; t<243; t++) {
        int k=0;
        for (int i=0; i<243; i++) {
            bool ok=true;
            for (int p : powers)
                if (digit(242-t,p)==digit(i,p)) {ok=false; break;}
            if (ok) hits[t][k++]=i;
        }
        if (k!=32) abort();
    }
}

struct State {
    int tile[21] = {0,3,16,47,49,55,80,114,119,129,147,151,154,155,166,182,184,204,205,224,228};
    int n=17, rank=-1, empty=0, leaves=0;
    double value=0;
    void score(bool weighted) {
        Row matrix[243]{};
        int deg[243]{}, pivot[243]{}, sole[243]{};
        for (int j=0; j<n; j++) {
            int t=tile[j];
            for (int i : hits[t]) {
                matrix[i].set(121+t-i);
                deg[i]++;
                sole[i]=121+t-i;
            }
        }
        // Ordinary Gaussian elimination over the two-element field.
        rank=empty=leaves=0;
        for (int i=0; i<243; i++) {
            if (!deg[i]) {empty++; continue;}
            if (deg[i]==1) leaves++;
            Row a=matrix[i];
            while (true) {
                int k=a.first();
                if (k<0) break;
                if (pivot[k]) a ^= matrix[pivot[k]-1];
                else {matrix[i]=a; pivot[k]=i+1; rank++; break;}
            }
        }
        if (!weighted) {
            value=rank-0.10*empty-0.015*leaves;
            return;
        }
        int isolated=0, balance=0, repeats=0, count[243]{};
        for (int i=0; i<n; i++) isolated+=deg[242-tile[i]]==0;
        for (int p : powers) {
            int c[3]{};
            for (int i=0; i<n; i++) c[digit(tile[i],p)]++;
            for (int d : c) balance+=d*d;
        }
        for (int i=0; i<243; i++)
            if (deg[i]==1 && count[sole[i]]++) repeats++;
        value=rank-0.91*empty-0.04*leaves-0.18*isolated-0.07*balance-0.23*repeats;
    }

    void print(long long proposals,long long scored) const {
        printf("proposals %lld scored %lld rank %d\n",proposals,scored,rank);
        printf("raw");
        for (int i=0; i<n; i++) printf(" %d",tile[i]);
        // Relabel each digit cyclically to send the smallest tile to 00000.
        int low=*min_element(tile,tile+n), normal[21]{};
        for (int i=0; i<n; i++) for (int p : powers)
            normal[i]+=p*((digit(tile[i],p)-digit(low,p)+3)%3);
        sort(normal,normal+n);
        printf("\nnormalised");
        for (int i=0; i<n; i++) printf(" %d",normal[i]);
        printf("\n");
    }
};

int main(int argc,char** argv) {
    if (argc!=2 || argv[1][0]<'1' || argv[1][0]>'4' || argv[1][1]) {
        fprintf(stderr,"usage: search17 RUN  (1 or 2 for 17, 3 or 4 for 16)\n");
        return 2;
    }
    int run=argv[1][0]-'1';
    bool weighted=run%2;
    int seeds[]={18354,789,1179,1740};
    int n=run<2 ? 17 : 16;
    initialise();
    mt19937 rng(seeds[run]);
    auto random_below=[&](int bound) {return int(rng()%bound);};
    State a,b,best;
    long long proposed=0, scored=0;
    int length=weighted ? 13000 : 40000;
    for (int restart=0; restart<500; restart++) {
        a=State();
        a.n=n;
        shuffle(a.tile,a.tile+21,rng);
        if (restart%3==1) {
            for (int i=0; i<n; i++) {
                int k;
                do k=random_below(243); while (find(a.tile,a.tile+i,k)!=a.tile+i);
                a.tile[i]=k;
            }
        }
        if (restart%3==2 && best.rank>=0) a=best;
        a.score(weighted);
        for (int j=0; j<length; j++) {
            proposed++;
            double t=(weighted?1.9:2.3)*pow(weighted?0.115:0.105,double(j)/length);
            b=a;
            int op=random_below(100), i=random_below(n), k=random_below(n-1);
            k+=(k>=i);
            if (op<(weighted?16:36)) b.tile[i]=random_below(243);
            else if (op<(weighted?52:72)) {
                int p=powers[random_below(5)], d=digit(b.tile[i],p);
                b.tile[i]+=p*((d+1+random_below(2))%3-d);
            } else {
                int delta=0, mask=1+random_below(30);
                for (int c=0; c<5; c++) if (mask>>c&1) {
                    int p=powers[c];
                    delta+=p*(digit(b.tile[k],p)-digit(b.tile[i],p));
                }
                b.tile[i]+=delta;
                b.tile[k]-=delta;
            }
            if (b.tile[i]==a.tile[i] || b.tile[i]==a.tile[k]) continue;
            if (count(b.tile,b.tile+n,b.tile[i])>1 || count(b.tile,b.tile+n,b.tile[k])>1) continue;
            scored++;
            b.score(weighted);
            if (b.rank>best.rank || (weighted && b.rank==best.rank && b.value>best.value)) {
                best=b;
                if (b.rank>=242) {b.print(proposed,scored); return 0;}
            }
            if (b.value>=a.value || rng()/4294967296.0 < exp((b.value-a.value)/t)) a=b;
        }
    }
    best.print(proposed,scored);
    return 0;
}
