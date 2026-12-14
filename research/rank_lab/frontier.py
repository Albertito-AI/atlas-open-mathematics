"""A bounded search for a 20-tile, order-242 unit minor. Python 3.10+.

Run python3 -B research/rank_lab/frontier.py --seed 20261214. The complete
proposal sequence is fixed before testing binary rank. The internal digest
allows replay and does not establish an independent timestamp.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import platform
from random import Random

import rank_cert
from recheck import entries, principal_det
from shrink_search import binary_rank

BASE = (0, 3, 16, 47, 49, 55, 80, 114, 119, 129, 147, 151, 154, 155,
        166, 182, 184, 204, 205, 224, 228)
OUTSIDE = tuple(i for i in range(243) if i not in BASE)
DRAWS = 12288
MAX_EXACT = 3
TARGET = {
    "question": "Can 20 signed elementary tiles on five copies of size 3 "
                "give a principal minor of order 242 and determinant 1?",
    "start": BASE,
    "draws": DRAWS,
    "remove_cycle": [3, 3, 4, 5],
    "add": "One fewer than removed, from outside the start. "
           "The last addition must leave at most one untouched row.",
    "signs": "All positive, then one negative in ascending tile order.",
    "minor": "Delete row and column 242 minus the smallest tile index.",
    "stop": "First verified witness or after testing the first three distinct "
            "supports of binary rank 242, or exhaustion of the frozen sample.",
    "max_exact_supports": MAX_EXACT,
}


def digest(item):
    data = json.dumps(item, sort_keys=True, separators=(",", ":")).encode()
    return sha256(data).hexdigest()


def finish(missing, available, covers):
    """Bit set of tiles covering all but at most one of the missing rows."""
    all_rows = almost = available
    while missing and almost:
        bit = missing & -missing
        covering = covers[bit.bit_length() - 1]
        almost = (almost & covering) | all_rows
        all_rows &= covering
        missing ^= bit
    return almost


def proposals(seed, tiles, draws):
    rng = Random(seed)
    rows = [sum(1 << i for i, _ in tile) for tile in tiles]
    covers = [sum(1 << t for t in OUTSIDE if rows[t] & (1 << i))
              for i in range(243)]
    pool = sum(1 << t for t in OUTSIDE)
    for j in range(draws):
        k = TARGET["remove_cycle"][j % len(TARGET["remove_cycle"])]
        gone = set(rng.sample(BASE, k))
        added = rng.sample(OUTSIDE, k - 2)
        support = [i for i in BASE if i not in gone] + added
        missing = (1 << 243) - 1
        for t in support:
            missing &= ~rows[t]
        valid = finish(missing, pool ^ sum(1 << t for t in added), covers)
        if not valid:
            yield None
            continue
        n = rng.randrange(valid.bit_count())
        for _ in range(n):
            valid &= valid - 1
        support.append((valid & -valid).bit_length() - 1)
        yield tuple(sorted(support))


def rank2(tiles, support):
    rows = [0] * 243
    for t in support:
        for i, j in tiles[t]:
            rows[i] ^= 1 << j
    return binary_rank(rows)


def confirm(weights, delete):
    """Reconstruct by product expansion and integer Bareiss elimination."""
    a = rank_cert.matrix((3,) * 5, (weights.get(t, 0) for t in range(243)))
    del a[delete]
    for row in a:
        del row[delete]
    if rank_cert.det(a) != 1:
        raise ArithmeticError("product expansion or determinant disagreement")


def test_signs(tiles, support):
    delete = 242 - min(support)
    trials = []
    for neg in (None,) + tuple(support):
        weights = {t: -1 if t == neg else 1 for t in support}
        det = principal_det(tiles, weights, {delete})
        trials.append({"negative": neg, "det": det})
        if (det - trials[0]["det"]) % 2:
            raise ArithmeticError("inconsistent determinant parity")
        if det == 1:
            confirm(weights, delete)
            return trials, {"support": list(support), "negative": neg,
                            "deleted": delete, "schur_det": 1, "bareiss_det": 1}
    return trials, None


def run(seed):
    if type(seed) is not int or not 0 <= seed < 2**63:
        raise ValueError("seed must be an integer from 0 to 2^63 - 1")
    folder = Path(__file__).resolve().parent
    code = {s: sha256((folder / s).read_bytes()).hexdigest()
            for s in ("frontier.py", "recheck.py", "shrink_search.py", "rank_cert.py")}
    plan = {"seed": seed, "target": TARGET, "code_sha256": code,
            "python": platform.python_version()}
    tiles = entries(5)
    draws = list(proposals(seed, tiles, DRAWS))
    if len(draws) != DRAWS or any(
        s is not None and (len(s) != 20 or tuple(sorted(set(s))) != s
                           or min(s) < 0 or max(s) >= 243
                           or len(set(BASE).difference(s)) not in (3, 4, 5))
        for s in draws
    ):
        raise ArithmeticError("invalid proposal plan")
    frozen = digest({"plan": plan, "draws": draws})
    supports = list(dict.fromkeys(s for s in draws if s is not None))
    history, exact, witness = [], [], None
    for support in supports:
        r = rank2(tiles, support)
        history.append(r)
        if r != 242:
            continue
        tests, witness = test_signs(tiles, support)
        exact.append({"support": list(support), "tests": tests})
        if witness is not None or len(exact) == MAX_EXACT:
            break
    status = "finite_witness_verified" if witness else (
        "inconclusive" if not history or len(history) < len(supports)
        else "no_witness_in_sample")
    counts = {"draws": len(draws), "no_completion": draws.count(None),
              "duplicates": len(draws) - draws.count(None) - len(supports),
              "distinct": len(supports), "tested": len(history),
              "rank_mod_2": {str(k): n for k, n in Counter(history).items()}}
    result = {**plan, "status": status, "novelty": "unassessed",
              "publication": "working_record", "plan_and_draws_sha256": frozen,
              "ranks_sha256": digest(history), "counts": counts,
              "exact_trials": exact, "witness": witness,
              "scope": "Fixed basis and sign search only. A failed search does "
                       "not prove minimality or exclude other nonzero minors."}
    result["record_sha256"] = digest(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    try:
        output = run(args.seed)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(output, indent=2, sort_keys=True))
