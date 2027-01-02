// A 21-term slice with any digit repeated eight times.
// GCC, C++17. Read the report from check_thirty.py on standard input.
#include <algorithm>
#include <bitset>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
using namespace std;
using Set = bitset<243>;
Set boxes[243], equalDigit[5][3];
int terms[21], first, cap[5][3];
int splits, passed, covers, early, tested;

void require(bool ok) {
    if (!ok) throw runtime_error("Unexpected case or count");
}

bool avoids(int a,int b,int n) {
    for (int p=1;p<n;p*=3)
        if (a/p%3==b/p%3) return false;
    return true;
}

// For a 13-term five-tail cover, both sides of the proposed split
// need bipartite singleton graphs, one colour per remaining prefix digit.
bool acceptable() {
    int touched[243]={}, column[243], edge[13]={};
    for (int t=0;t<13;t++) for (int r=0;r<243;r++) if (boxes[terms[t]][r]) {
        touched[r]++;
        column[r]=363-r-terms[t];
    }
    int prior[243]={};
    for (int t=0;t<13;t++) for (int r=0;r<243;r++)
        if (boxes[terms[t]][r] && touched[r]==1) {
            int &p=prior[column[r]];
            edge[t]|=p;
            p|=1<<t;
        }
    for (int i=0;i<13;i++) for (int j=0;j<i;j++)
        if (edge[i]>>j&1) edge[j]|=1<<i;
    int colour[13]={};
    auto paint=[&](auto &self,int i,int c)->bool {
        if (colour[i]) return colour[i]==c;
        colour[i]=c;
        for (int j=0;j<13;j++)
            if ((i<first)==(j<first) && (edge[i]>>j&1) && !self(self,j,-c))
                return false;
        return true;
    };
    for (int i=0;i<13;i++) if (!colour[i] && !paint(paint,i,1)) return false;
    return true;
}

using Small = __uint128_t;
Small box4[81];
int indexOf(Small x) {
    return (unsigned long long)x ? __builtin_ctzll(x) : 64+__builtin_ctzll(x>>64);
}
bool possible(Small bad,int n,Small options) {
    if (!bad) return true;
    if (__builtin_popcountll(bad)+__builtin_popcountll(bad>>64)>16*n) return false;
    for (Small p=box4[indexOf(bad)]&options;p;p&=p-1) {
        int i=indexOf(p);
        options^=Small(1)<<i;
        if (possible(bad&~box4[i],n-1,options)) return true;
    }
    return false;
}

// Lower bounds on the number of the eight new words avoiding each digit.
bool capacities() {
    const Small all=(Small(1)<<81)-1;
    for (int j=0,k=1;j<5;j++,k*=3) {
        int required=0;
        for (int x=0;x<3;x++) {
            Small a=all,b=all;
            int t=0;
            for (int i=0;i<13;i++) {
                int v=terms[i];
                if (v/k%3==x) t++;
                else (i<first?a:b)&=~box4[v/(3*k)*k+v%k];
            }
            // At most 8-t new words can use this digit.
            int m=t;
            while (m<t+3 && !possible(a|b,m,all)) m++;
            required+=m;
            cap[j][x]=8-m;
        }
        if (required>16) return false;
    }
    return true;
}

void collision() {
    tested++;
    int count[729]={},column[729],forced[729]={};
    for (int t=0;t<21;t++) {
        int i=terms[t]+243*(t<first?0:t<13?1:2);
        for (int r=0;r<729;r++) if (avoids(i,r,729)) {
            count[r]++;
            column[r]=1092-r-i;
        }
    }
    for (int r=0;r<729;r++) if (count[r]==1 && ++forced[column[r]]>=3) return;
    throw runtime_error("Unresolved cover");
}

void complete(Set bad,int n,Set options) {
    int rem=bad.count();
    if (rem>32*n) return;
    if (!rem) {
        if (!n) { covers++; collision(); }
        else {
            require(n==1);
            early++;
            // A redundant word can be arbitrary, including a duplicate.
            for (int i=0;i<243;i++) { terms[20]=i; collision(); }
        }
        return;
    }
    for (int j=0;j<5;j++) for(int x=0;x<3;x++)
        if (!cap[j][x]) options&=~equalDigit[j][x];
    int best=0;
    for (int i=options._Find_first();i<243;i=options._Find_next(i)) {
        int hit=(bad&boxes[i]).count();
        best=max(best,hit);
        if (hit+32*(n-1)<rem) options.reset(i);
    }
    if (best*n<rem) return;
    int row=-1,len=33;
    for (int i=bad._Find_first();i<243;i=bad._Find_next(i)) {
        int size=(boxes[i]&options).count();
        if (size<len) { row=i;len=size; }
        if (!len) return;
    }
    Set candidates=options&boxes[row];
    for (int i=candidates._Find_first();i<243;i=candidates._Find_next(i)) {
        options.reset(i);
        terms[21-n]=i;
        for (int j=0,k=1;j<5;j++,k*=3) cap[j][i/k%3]--;
        complete(bad&~boxes[i],n-1,options);
        for (int j=0,k=1;j<5;j++,k*=3) cap[j][i/k%3]++;
    }
}

int main() {
    for(int i=0;i<243;i++) {
        for (int r=0;r<243;r++) boxes[i][r]=avoids(i,r,243);
        for (int j=0,k=1;j<5;j++,k*=3) equalDigit[j][i/k%3].set(i);
    }
    for (int i=0;i<81;i++) for(int j=0;j<81;j++)
        if (avoids(i,j,81)) box4[i]|=Small(1)<<j;
    string line;
    while (getline(cin,line) && line!="Types retained 5") {}
    for (int h=0;h<5;h++) {
        int input[13];
        for (int &i:input) {
            string t; cin>>t;
            require(t.size()==5 && t.find_first_not_of("012")==string::npos);
            i=stoi(t,nullptr,3);
        }
        for (int s=0;s<(1<<13);s++) {
            first=__builtin_popcount(s);
            if (first!=5 && first!=6) continue;
            int p=0,q=first;
            Set a,b;
            for (int i=0;i<13;i++) {
                bool left=(s>>i)&1;
                terms[left?p++:q++]=input[i];
                (left?a:b)|=boxes[input[i]];
            }
            if (!acceptable()) continue;
            splits++;
            if (!capacities()) continue;
            passed++;
            complete(~(a&b),8,Set().set());
        }
    }
    cout<<"Splits "<<splits<<", kept "<<passed<<", covers "<<covers
        <<", early "<<early<<", collision tests "<<tested<<"\n";
    require(splits==1000 && passed==71 && covers==492 && early==7 && tested==2193);
}
