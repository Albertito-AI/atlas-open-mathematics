"""Read each candidate anew via ordinary remainders, without fingerprinting."""

from pathlib import Path


def readings(t, n):
    return sorted(t % m for m in range(2, n + 1))


def divisors(t, n):
    return {m for m in range(2, n + 1) if t % m == 0}


def check():
    previous, current = None, []
    rows = Path(__file__).with_name("scan.txt").read_text().splitlines()
    if len(rows) != 45:
        raise ValueError("Expected all 45 sizes")
    for n, line in enumerate(rows, 2):
        size, x, y = map(int, line.split())
        if size != n or not 0 <= x < y or y < n:
            raise ValueError(f"Bad data at size {n}")
        if readings(x, n) != readings(y, n):
            raise ValueError(f"Unequal decks at size {n}")
        if x:
            left, right = divisors(x, n), divisors(y, n)
            if len(left) != len(right) or left == right:
                raise ValueError(f"Failed rewind test at size {n}")
            if readings(x-1, n) == readings(y-1, n):
                raise ValueError(f"Earlier pair at size {n}")
        if n <= 27:
            seen = set()
            for tick in range(y):
                deck = tuple(readings(tick, n))
                if deck in seen:
                    raise ValueError(f"Earlier repeat at size {n}")
                seen.add(deck)
            del seen
        if previous and y < previous:
            current.append(n)
        previous = y
    print("All 45 witness pairs verified by sorting. Rewind tests passed.")
    print("Direct exhaustive check through size 27 passed.")
    print("Sizes at which the first repeat falls:", *current)


if __name__ == "__main__":
    check()
