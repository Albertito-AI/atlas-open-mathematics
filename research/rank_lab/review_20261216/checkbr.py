"""Run with python -I checkbr.py. Standard library only."""
if not __debug__: raise RuntimeError("Run without -O")
from collections import deque
from itertools import product
from random import Random
SEED = 20261216
P = 65521
D = 7
N = 3 ** D
LABELS = (0,40,98,154,268,308,374,384,658,678,728,779,789,835,875,989,1045,1053,1093,1397,1447,1632,1648,1914,1922,1948,1980,2060,2100)
assert len(set(LABELS)) == len(LABELS)
assert all(P % d for d in range(2, 257))

def neighbourhoods():
    # Independently determine neighbours of each row by its ternary digits.
    words = list(product(range(3),repeat=D))
    labels = [words[t] for t in LABELS]
    graph = []
    for r in words:
        adj = []
        for omitted in labels:
            j = 0
            for x,y in zip(r,omitted):
                if x == y:
                    break
                j = 3*j + 3-x-y
            else:
                adj.append(j)
        graph.append(adj)
    return graph

def matching(graph):
    left = [-1]*N
    right = [-1]*N
    def search(sources):
        queue = deque(sources)
        rows = set(sources)
        prev = {}
        while queue:
            i = queue.popleft()
            for j in graph[i]:
                if j in prev:
                    continue
                prev[j] = i
                if right[j] == -1:
                    while j != -1:
                        i = prev[j]
                        left[i],right[j],j = j,i,left[i]
                    return True, None, None
                if right[j] not in rows:
                    rows.add(right[j])
                    queue.append(right[j])
        return False,rows,set(prev)
    order = list(range(N))
    Random(SEED).shuffle(order)
    for i in order:
        search([i])
    free = [i for i in order if left[i] == -1]
    found,S,T = search(free)
    assert not found
    assert T == {j for i in S for j in graph[i]}
    assert all(j in graph[i] and right[j]==i for i,j in enumerate(left) if j!=-1)
    assert N-len(free) == N-len(S)+len(T)
    print("S, N(S), deficiency, matching",len(S),len(T),len(S)-len(T),N-len(free))
    return N-len(free)

def alternating():
    A = {i:{} for i in range(N)}
    for t in LABELS:
        # Build tensor entries from right to left, in increasing place values.
        entries = [(0,0,t+1)]
        place = 1
        q = t
        for _ in range(D):
            q,omit = divmod(q,3)
            a,b = [(1,2),(0,2),(0,1)][omit]
            entries = [(i+place*x,j+place*y,v*sign)
                       for i,j,v in entries for x,y,sign in ((a,b,1),(b,a,-1))]
            place *= 3
        assert not q
        for i,j,v in entries:
            assert i != j and j not in A[i]
            A[i][j] = v%P
    assert all(A[j][i] == -v%P for i,row in A.items() for j,v in row.items())
    return A

def alternating_rank(A):
    rank = 0
    while A:
        i = min(A,key=lambda k:len(A[k]))
        u = A.pop(i)
        if not u:
            continue
        j = min(u,key=lambda k:len(A[k]))
        v = A.pop(j)
        inv = pow(u.pop(j),-1,P)
        assert (inv*v.pop(i))%P == P-1
        for a in u:
            del A[a][i]
        for b in v:
            del A[b][j]
        # Schur complement A' = A + (v u^T - u v^T)/A_ij.
        for a,x in u.items():
            c = (x*inv)%P
            for b,y in v.items():
                if a==b:
                    continue
                z = (A[a].get(b,0)-c*y)%P
                if z:
                    A[a][b], A[b][a] = z,P-z
                else:
                    A[a].pop(b,None)
                    A[b].pop(a,None)
        rank += 2
    return rank

def main():
    G = neighbourhoods()
    print("nonzeros",sum(map(len,G)),"isolated",G.count([]))
    bound = matching(G)
    A = alternating()
    assert all(set(G[i]) == A[i].keys() for i in A)
    rank = alternating_rank(A)
    print("rank mod",P,rank,"gap",bound-rank)
    assert rank == bound == 1758

if __name__ == '__main__':
    main()
