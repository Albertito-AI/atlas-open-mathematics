"""Sufficient conditions for ruling out collisions, using integer arithmetic."""
from bisect import bisect_right
from collections import Counter
from math import isqrt

N = 10**9
# Use either of two lower endpoints L=(100-e)N/100.
WIDTHS = (30, 4)


def count(b, e):
    """Upper bound on # integer quotients at readings >= L, for time in [bN,(b+1)N)."""
    return 1 + e * (b+1) // (100-e)


def obstruction(b, e, prefix):
    """Largest K not excluded by this test, with b >= 2."""
    m = count(b, e)
    if b == m == 2:
        # Four consecutive indices cannot be covered by one class mod 2
        # and one mod 3. The older sum of capacities gives only K <= 12.
        return 3 if prefix else 12
    if not 2 <= b or m >= b:
        raise ArithmeticError((b, e, m))
    # First m+1 terms would require m+1 distinct candidate quotients.
    return m if prefix else (m*b) // (b-m)


def rule(a, p, thresholds):
    """Return the name of a valid divisor test, or None."""
    if 256 * p**4 <= a*N:
        return "filter"
    for e in WIDTHS:
        lo = (100-e)*N // 100
        hi = (a*N-1) // (p+1)
        k = (hi-lo+1) // p
        m = count(a, e)
        if (k > max(1, thresholds[e]) and 2*m < p+1 and a+m-1 < 2*p
                and p < 2*a and count(1, e) == 1):
            return f"top {e}%"
    return None


def verify(last, prefix):
    primes = [j for j in range(2, 40000)
              if all(j % i for i in range(2, isqrt(j)+1))]
    thresholds = dict.fromkeys(WIDTHS, 0)
    uses = Counter()
    for a in range(1, last+1):
        if a >= 2:
            for e in WIDTHS:
                thresholds[e] = max(thresholds[e], obstruction(a, e, prefix))
        product = 1
        tests = []
        start = bisect_right(primes, a)
        for p in primes[start:start+18]:
            name = rule(a, p, thresholds)
            if name is not None:
                uses[name] += 1
                tests.append((p, name))
                product *= p
                if product >= (a+1)*N:
                    break
        if product < (a+1)*N:
            raise ArithmeticError(f"Insufficient divisors at a={a}")
        if a in (1, 109, last):
            print(f"a={a}  divisors={tests}  product={product}")
    print("Divisor tests", dict(uses))
    print("Verified consecutive quotient bands", 1, "to", a)
    print(f"B({N}) >= {(a+1)*N}")


if __name__ == "__main__":
    print("Earlier sum of capacities")
    verify(29452, False)
    print("Consecutive terms test")
    verify(30318, True)
