"""Autonomous finite investigations of sparse alternating-product matrices."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import rank_search as search

FILES = ("discover.py", "rank_search.py", "rank_cert.py")
TARGET = {
    "problem": "R06-sparse-sums", "revision": 1,
    "domain": "Ordinary rational rank of two distinct elementary Kronecker words with nonzero integer coefficients.",
    "features": ["term count times 2^factor count", "sum of pair intersection sizes",
                 "number of intersecting pairs"],
    "grammar": "Linear combination with integer weights in [0,2] x [-4,4] x [-4,4]. No intercept.",
    "selection": "Unique exact training fit or abstain. Never refit on holdouts.",
    "challenge": "New two-term dimensions, then deliberately extrapolate to three and four terms.",
    "method": "Separate matrix constructions, exact rational column rank, modular row lower bound.",
    "budget": {"spend": 0, "training": 51, "held_out": 16, "three_term": 92,
               "max_four_term_pairs": 126, "max_matrix_size": 243},
}


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def run(seed):
    if type(seed) != int or not 0 <= seed < 2**63:
        raise ValueError("seed must be an integer between 0 and 2^63 - 1")
    record = {
        "schema": "rank-lab/v1", "seed": seed, "target": TARGET,
        "target_sha256": digest(TARGET), "novelty": "unassessed",
        "publication": "working_record", "python": sys.version.split()[0],
        "source_sha256": {f: hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest()
                          for f in FILES},
        "actor": "Seeded offline algorithms. No model calls.",
        "command": f"python research/rank_lab/discover.py --seed {seed}",
    }
    try:
        record["fixed"] = search.fixed_certificates()
        result = search.experiment(seed)
        record["search"] = result
        outcome = result["two_term_test"]["status"]
        record["status"] = {"refuted": "candidate_refuted", "abstained": "inconclusive",
                            "finite_agreement": "finite_checks_only"}[outcome]
        record["summary"] = {
            "two_term_coefficients": result["fit"]["candidate"],
            "holdout_counterexamples": len(result["two_term_test"]["counterexamples"]),
            "three_term_counterexamples": len(result["three_term_extension"]["counterexamples"]),
            "four_term_status": result["four_term_challenge"]["status"],
        }
    except ArithmeticError as exc:
        record.update(status="implementation_disagreement", error=str(exc))
    record["record_sha256"] = digest(record)
    return record


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed", type=int, required=True)
    args = p.parse_args()
    if not 0 <= args.seed < 2**63:
        p.error("seed outside [0, 2^63)")
    record = run(args.seed)
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    return 1 if record["status"] == "implementation_disagreement" else 0


if __name__ == "__main__":
    raise SystemExit(main())
