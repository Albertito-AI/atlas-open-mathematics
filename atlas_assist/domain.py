"""Propose, but never accept, a modular node for docs/CHALLENGE_PROTOCOL.md."""

DESCRIPTION = (
    "Search for an integer infeasibility certificate by exact elimination "
    "modulo the first eleven primes. Supply A, b, lower and upper from a challenge."
)
_VECTOR = {"type": "array", "minItems": 1, "maxItems": 64,
           "items": {"type": "integer", "minimum": -(10**30), "maximum": 10**30}}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["A", "b", "lower", "upper"],
    "properties": {
        "A": {"type": "array", "items": _VECTOR, "minItems": 1, "maxItems": 64},
        "b": _VECTOR, "lower": _VECTOR, "upper": _VECTOR,
    },
}
EXAMPLE = {"A": [[1, 1], [1, -1]], "b": [1, 0], "lower": [0, 0], "upper": [2, 2]}
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def _obstruction(rows, width, prime):
    # Each row is [free coefficients | residual | multipliers on original rows].
    # Keep the multipliers through row reduction so the checker needs no solver.
    basis = {}
    for row in rows:
        work = [x % prime for x in row]
        for j in range(width):
            scale = work[j]
            if not scale:
                continue
            if j not in basis:
                inv = pow(scale, -1, prime)
                basis[j] = [(inv * x) % prime for x in work]
                break
            work = [(x - scale * y) % prime for x, y in zip(work, basis[j])]
        else:
            if work[width]:
                return work[width + 1:], work[width]
    return None


def analyse(data: dict) -> dict:
    matrix, rhs = data["A"], data["b"]
    lower, upper = data["lower"], data["upper"]
    m, n = len(matrix), len(lower)
    if len(rhs) != m or len(upper) != n or any(len(row) != n for row in matrix):
        raise ValueError("Match b to the rows and both bounds to the columns of A.")
    status = {"novelty": "known-mathematics-exercise", "publication": "working-record",
              "verification": "unreviewed", "primes_tried": []}
    if any(lo > hi for lo, hi in zip(lower, upper)):
        return {**status, "proof": {"type": "empty"},
                "next": "Verify the empty box against the unchanged challenge."}
    fixed = [j for j in range(n) if lower[j] == upper[j]]
    free = [j for j in range(n) if lower[j] != upper[j]]
    rows = []
    for i, row in enumerate(matrix):
        residual = rhs[i] - sum(row[j] * lower[j] for j in fixed)
        rows.append([row[j] for j in free] + [residual] + [int(i == k) for k in range(m)])
    for prime in PRIMES:
        status["primes_tried"].append(prime)
        result = _obstruction(rows, len(free), prime)
        if result:
            weights, remainder = result
            return {**status, "proof": {"type": "modular", "modulus": prime,
                                       "row_weights": weights},
                    "residual_mod_p": remainder,
                    "next": "Submit this proposed proof with the original case_id "
                            "and an infeasible claim to atlas_math.challenges verify."}
    return {**status, "proof": None,
            "next": "Inconclusive. Try an interval bound, composite modulus or branch proof. "
                    "Absence of a witness here cannot establish feasibility."}
