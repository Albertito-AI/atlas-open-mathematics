"""First repeated anonymous reading, with an independent ticking-clock replay."""
from collections import Counter
from math import lcm


def first(n, cap, ticking):
    periods = tuple(range(2, n + 1))
    digits = [0] * len(periods)
    seen = {}
    for t in range(cap + 1):
        if ticking:
            counts = [0] * n
            for j, m in enumerate(periods):
                counts[digits[j]] += 1
                digits[j] = 0 if digits[j] + 1 == m else digits[j] + 1
            key = tuple(counts)
        else:
            key = tuple(sorted(t % m for m in periods))
        if key in seen:
            return seen[key], t
        seen[key] = t
    raise ArithmeticError(f"No collision through {cap} for n={n}")


def quotient_counts(t, n):
    # For r>0 check the proof's positive-quotient formula. Count allowable
    # quotients dividing t-r, including a separate zero-quotient case.
    for r in range(1, n):
        mult = (n-r) if t == r else 0
        if t > r:
            lower = max(1, (t-r+n-1)//n)
            upper = (t-1)//r - 1
            mult += sum((t-r) % q == 0 for q in range(lower, upper+1))
        yield mult


def main():
    for n in range(2, 27):
        x, y = first(n, 150000, False)
        assert (x, y) == first(n, 150000, True)
        assert n <= y <= lcm(*range(2, n+1))
        for t in (x, y, *range(2*n+1)):
            deck = Counter(t % m for m in range(2, n+1))
            assert list(quotient_counts(t, n)) == [deck[r] for r in range(1, n)]
        print(f"n={n:2}  x={x:6}  B={y:6}")
        if n in (10, 11):
            print("shared readings", sorted(x % m for m in range(2, n+1)))
    # Exercise the shift identity on complete periods for every smaller q.
    for p in (2, 3, 5, 7, 11):
        for q in range(1, p+1):
            a = [int(i == 0) for i in range(q)]
            for j in range(1, p):
                a = [a[(i+j) % q] - a[i] for i in range(q)]
            assert any(a) == (q == p)
    print("Both searches agree. Quotient and shift controls passed.")


if __name__ == "__main__":
    main()
