"""Bounded sparse rank experiments. Only the fixed matrices are regression fixtures."""
from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random

import rank_cert


def rebuild(dims, indices, weights):
    """Read ordered pairs directly from entries, independently of word expansion."""
    sizes = [d * (d - 1) // 2 for d in dims]
    coefficients = dict(zip(indices, weights, strict=True))
    if len(coefficients) != len(indices):
        raise ValueError("repeated product")
    if any(type(i) != int or not 0 <= i < prod(sizes) for i in indices):
        raise ValueError("invalid index")
    if any(type(w) != int or w == 0 for w in weights):
        raise ValueError("invalid weight")
    basis = list(product(*(range(d) for d in dims)))
    out = []
    for u in basis:
        row = []
        for v in basis:
            index = 0
            sign = 1
            for a, b, d, size in zip(u, v, dims, sizes):
                if a == b:
                    sign = 0
                    break
                if a > b:
                    a, b = b, a
                    sign *= -1
                index = index * size + a * (2*d-a-1)//2 + b-a-1
            row.append(sign * coefficients.get(index, 0))
        out.append(row)
    return out


def modular_rank(table, prime):
    """Lower bound on the ordinary rational rank for an integral matrix."""
    rows = [r[:] for r in table]
    rank = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][c] % prime), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][c], -1, prime)
        nz = [(j, (x*inv) % prime) for j, x in enumerate(rows[rank]) if j > c and x % prime]
        for i in range(rank+1, len(rows)):
            f = rows[i][c] % prime
            if f:
                for j, x in nz:
                    rows[i][j] = (rows[i][j] - f*x) % prime
        rank += 1
    return rank


def rational_rank(table):
    """Exact column-space dimension by sparse reduction with rightmost pivots."""
    basis = {}
    for col in zip(*table, strict=True):
        v = {i: Fraction(a) for i, a in enumerate(col) if a}
        while v:
            i = max(v)
            scale = v[i]
            if i not in basis:
                basis[i] = {j: x/scale for j, x in v.items()}
                break
            for j, x in basis[i].items():
                v[j] = v.get(j, 0) - scale*x
                if v[j] == 0:
                    del v[j]
    return len(basis)


def fixed_certificates():
    record = rank_cert.verify()
    for row in record["minors"]:
        dims, n = row["dimensions"], row["order"]
        mask = int(row["mask"], 16)
        terms = [i for i in range(mask.bit_length()) if (mask >> i) & 1]
        a = rebuild(dims, terms, [1] * len(terms))
        if a != rank_cert.witness(dims, mask):
            raise ArithmeticError("fixed matrix disagreement")
        ranks = [modular_rank(rank_cert.leading(a, n), p) for p in (3, 101)]
        if ranks != [n, n]:
            raise ArithmeticError("fixed minor disagreement")
        row.update(modular_ranks_3_101=ranks)
    return record


def nwords(dims):
    return prod(d*(d-1)//2 for d in dims)


def measure(ds, indices, weights):
    if not 1 <= len(ds) <= 5 or any(type(d) != int or not 3 <= d <= 6 for d in ds):
        raise ValueError("unsupported factors")
    if prod(ds) > 243 or not 2 <= len(indices) <= 6:
        raise ValueError("case outside budget")
    independent = rebuild(ds, indices, weights)
    cs = [0] * nwords(ds)
    for i, val in zip(indices, weights, strict=True):
        cs[i] = val
    expanded = rank_cert.matrix(ds, cs)
    if independent != expanded:
        raise ArithmeticError("entry disagreement")
    q = rational_rank(independent)
    lower = modular_rank(expanded, 101)
    if lower > q:
        raise ArithmeticError("modular lower bound exceeds rational rank")
    words = list(rank_cert.words(ds))
    intersections = [prod(len(set(u) & set(v)) for u, v in zip(words[i], words[j]))
                     for i, j in combinations(indices, 2)]
    return {"dims": ds, "words": indices, "weights": weights, "rank_Q": q,
            "rank_mod_101": lower, "pair_overlaps": intersections,
            "features": [len(indices)*2**len(ds), sum(intersections),
                         sum(t > 0 for t in intersections)]}


def draw(rng, ds, k):
    indices = sorted(rng.sample(range(nwords(ds)), k))
    return measure(ds, indices, [rng.choice((-3, -1, 1, 2, 3)) for _ in indices])


def predict(rule, row):
    return sum(c*x for c, x in zip(rule, row["features"], strict=True))


def fit(training):
    """Freeze only a unique exact fit. No access to challenge rows here."""
    if not training:
        raise ValueError("empty training data")
    survivors = []
    rejected = []
    for rule in product(range(3), range(-4, 5), range(-4, 5)):
        for i, row in enumerate(training):
            value = predict(rule, row)
            if value != row["rank_Q"]:
                rejected.append([list(rule), i, value])
                break
        else:
            survivors.append(list(rule))
    return {"survivors": survivors, "rejections": rejected,
            "candidate": survivors[0] if len(survivors) == 1 else None}


def assess(rule, rows):
    if rule is None or not rows:
        return {"status": "abstained", "counterexamples": []}
    bad = [{"row": i, "predicted": predict(rule, row), "rank_Q": row["rank_Q"]}
           for i, row in enumerate(rows) if predict(rule, row) != row["rank_Q"]]
    return {"status": "refuted" if bad else "finite_agreement", "counterexamples": bad}


def coefficient_challenge(seed):
    """Try changing one coefficient while keeping the same four basis words."""
    rng = Random(f"coefficients/{seed}")
    pool = list(combinations(range(9), 4))
    rng.shuffle(pool)
    attempts = []
    for support in pool:
        original = measure((3, 3), support, [1, 1, 1, 1])
        altered = measure((3, 3), support, [1, 1, 1, 2])
        attempts.append([support, original["rank_Q"], altered["rank_Q"]])
        if original["rank_Q"] != altered["rank_Q"]:
            return {"status": "support_only_rule_refuted", "attempts": attempts,
                    "witness_pair": [original, altered]}
    return {"status": "no_difference_in_finite_grid", "attempts": attempts}


def experiment(seed):
    if type(seed) != int or not 0 <= seed < 2**63:
        raise ValueError("expected an integer seed from zero through 2^63 - 1")
    train_rng = Random(f"train/{seed}")
    train = [measure((3, 3), pair, [1, 1]) for pair in combinations(range(9), 2)]
    train.extend(draw(train_rng, ds, 2) for ds in [(4,), (3, 4), (3, 3, 3)] for _ in range(5))
    fitted = fit(train)
    rule = fitted["candidate"]
    test_rng = Random(f"test/{seed}")
    holdout = [draw(test_rng, ds, 2) for ds in [(5,), (4, 4), (3, 4, 5), (3, 3, 3, 3)]
               for _ in range(4)]
    extrapolation = [measure((3, 3), ids, [1]*3) for ids in combinations(range(9), 3)]
    extra_rng = Random(f"extend/{seed}")
    extrapolation.extend(draw(extra_rng, (3, 3, 4), 3) for _ in range(8))
    return {
        "training": train, "fit": fitted, "holdout": holdout,
        "two_term_test": assess(rule, holdout),
        "three_term_cases": extrapolation, "three_term_extension": assess(rule, extrapolation),
        "four_term_challenge": coefficient_challenge(seed)
    }
