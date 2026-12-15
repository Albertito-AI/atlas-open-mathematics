// Alternate exhaustive search. Use only overlap monotonicity on partial
// rulers, without identifying reflected rulers or using the run identity.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Word=uint64_t;
Word binom[45][45];
struct Search {
    int n, q, L;
    int order[45];
    Word accounted=0;
    vector<vector<int>> solutions;

    // For each chosen internal site, encode exactly the radii
    // with multiplicity >=1, then those with multiplicity 2.
    // A and B count positions from the left and right respectively.
    bool possible(Word A,Word B) const {
        Word once[24],twice[24];
        int count=0;
        // In each half of the ruler, visit the middle sites first.
        Word right=(A&((1ULL<<L)-1))>>(L/2+1);
        Word left=(B&((1ULL<<L)-1))>>(L-L/2);
        for(int side=0;side<2;++side) {
            Word bits=side?right:left;
            while (bits) {
                int pos=__builtin_ctzll(bits);
                bits &= bits-1;
                int x=side ? L/2+1+pos : L/2-pos;
                Word l=B>>(L-x+1), r=A>>(x+1);
                Word one=l|r, two=l&r;
                for(int j=count-1;j>=0;--j) {
                    int shared=__builtin_popcountll(once[j]&one)
                            +__builtin_popcountll(twice[j]&two);
                    if(shared>n-1-q) return false;
                }
                once[count]=one;
                twice[count]=two;
                ++count;
            }
        }
        return true;
    }

    void visit(Word A,Word B,int index,int remain) {
        // Adding a mark cannot erase any shared occurrence at a radius.
        // If a partial overlap already exceeds n-1-q, reject all extensions.
        if(n-remain-1>n-1-q && !possible(A,B)) {
            accounted+=binom[L-1-index][remain];
            return;
        }
        if(!remain) {
            ++accounted;
            vector<int> marks;
            for(int i=0;i<=L;++i) if((A>>i)&1)marks.push_back(i);
            solutions.push_back(marks);
            return;
        }
        for(int i=index;i<=L-1-remain;++i) {
            int x=order[i];
            visit(A|(1ULL<<x),B|(1ULL<<(L-x)),i+1,remain-1);
        }
    }

    void run(int size) {
        n=size; q=(n-1)/2;
        accounted=0;
        solutions.clear();
        for(L=n-1;L<=42;++L) {
            int k=0;
            for(int i=L/2,j=i+1;i>=1||j<L;--i,++j) {
                if(i>=1) order[k++]=i;
                if(j<L) order[k++]=j;
            }
            Word endpoints=1|(1ULL<<L);
            visit(endpoints,endpoints,0,n-2);
            if(accounted!=binom[L][n-1])throw logic_error("Coverage count");
            if(!solutions.empty())break;
        }
        if(solutions.empty())throw logic_error("Unresolved by span 42");
        sort(solutions.begin(),solutions.end());
        cout<<"n "<<n<<" target "<<q<<" span "<<L<<" represented "
            <<accounted<<" winners "<<solutions.size()<<'\n';
        for(const auto&marks:solutions) {
            cout<<" ";
            for(int m:marks) cout<<" "<<m;
            cout<<'\n';
        }
        cout.flush();
    }
};
int main(int argc,char **argv) {
    int first=argc>1?atoi(argv[1]):4, last=argc>2?atoi(argv[2]):16;
    if(first<4 || first>last || last>20) throw logic_error("Wrong range");
    for(int j=0;j<=42;++j) {
        binom[j][0]=1;
        for(int i=1;i<=j;++i)binom[j][i]=binom[j-1][i]+binom[j-1][i-1];
    }
    Search search;
    for(int i=first;i<=last;++i)search.run(i);
}
