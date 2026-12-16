"""Blind walk, prime field only. The last rank line is the best screened hit."""
import itertools, random, math
random.seed(20261216)
D = 5
N = 3 ** D
V = list(itertools.product(range(3), repeat=D))
E = [[] for _ in V]
for i, x in enumerate(V):
    for j in range(i):
        if all((a != b for a, b in zip(x, V[j]))):
            E[N - 1 - i - j].append((i, j, (-1) ** sum((a > b for a, b in zip(x, V[j])))))

def rank(W):
    p = 65521
    A = [{} for i in V]
    for w in W:
        t = random.randrange(1, p)
        for i, j, s in E[w]:
            A[i][j] = s * t
            A[j][i] = -s * t
    piv = {}
    for a in A:
        while a:
            i = min(a)
            if i not in piv:
                h = pow(a[i], -1, p)
                piv[i] = {j: v * h % p for j, v in a.items()}
                break
            f = a[i]
            for j, v in piv[i].items():
                u = (a.get(j, 0) - f * v) % p
                if u:
                    a[j] = u
                else:
                    a.pop(j, None)
    return len(piv)

def score(W):
    deg = [0] * N
    nei = [0] * N
    for w in W:
        for i, j, _ in E[w]:
            deg[i] += 1
            deg[j] += 1
            nei[i] = j
            nei[j] = i
    leaves = [nei[i] for i, d in enumerate(deg) if d == 1]
    return deg.count(0) + len(leaves) - len(set(leaves))
best = 1000
br = 0
for rep in range(100):
    W = random.sample(range(N), 16)
    s = score(W)
    for k in range(12000):
        i = random.randrange(16)
        u = random.randrange(N)
        if u in W:
            continue
        orig = W[i]
        W[i] = u
        t = score(W)
        if t < best:
            best = t
            print(rep, k, best, W, flush=True)
        if t <= 1:
            r = rank(W)
            if r > br:
                print('rank', r, W, flush=True)
                br = r
            if r == 242:
                quit()
        if t <= s or random.random() < math.exp((s - t) / (1.9 * (1 - k / 12000) + 0.05)):
            s = t
        else:
            W[i] = orig
