"""Replay the signed constructions via dense integer Bareiss elimination."""
from rank_cert import CASES, det, leading, matrix

SHORT = (0, 3, 16, 47, 49, 55, 80, 114, 119, 129, 147, 151, 154, 155,
         166, 182, 184, 204, 205, 224, 228)
WITNESSES = (
    ((), (), (), 1),
    ((88,), (), (), 9),
    ((88,), (), (16,), 1),
    ((88, 126), (), (108,), 256),
    ((24, 66, 88, 108), (3,), (80,), 1),
)


def verify():
    dims, order, mask, _ = CASES[-1]

    def check(support, negative, expected):
        if not set(negative) <= support or not support <= set(range(243)):
            raise ValueError("Missing or out-of-range tile")
        weights = [(-1 if i in negative else 1) if i in support else 0 for i in range(243)]
        value = det(leading(matrix(dims, weights), order))
        if value != expected:
            raise ArithmeticError((support, negative, value, expected))
        print(f"{len(support)} terms, negate {negative}, determinant {value}")

    original = {i for i in range(243) if (mask >> i) & 1}
    for removed, added, negative, expected in WITNESSES:
        if not set(removed) <= original or original.intersection(added):
            raise ValueError("Invalid swap")
        check(original.difference(removed).union(added), negative, expected)
    if len(set(SHORT)) != 21:
        raise ArithmeticError("Support size")
    check(set(SHORT), (), 25)
    check(set(SHORT), (16,), 1)


if __name__ == "__main__":
    verify()
