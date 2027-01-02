"""Exact nine-dimensional Schur-complement calculation, using fractions only."""

from fractions import Fraction as F
from itertools import product


def matrix(size, entry):
    return [[F(entry(i, j)) for j in range(size)] for i in range(size)]


def multiply(a, b):
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


def kron(a, b):
    n = len(b)
    return matrix(len(a) * n, lambda i, j: a[i // n][j // n] * b[i % n][j % n])


def inverse(a):
    n = len(a)
    rows = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for k in range(n):
        p = next(i for i in range(k, n) if rows[i][k])
        rows[k], rows[p] = rows[p], rows[k]
        scale = rows[k][k]
        rows[k] = [v / scale for v in rows[k]]
        for i in range(n):
            if i != k:
                factor = rows[i][k]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[k])]
    return [row[n:] for row in rows]


def determinant(a):
    n = len(a)
    rows = [row[:] for row in a]
    det = F(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if rows[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            det = -det
        det *= rows[k][k]
        for i in range(k + 1, n):
            factor = rows[i][k] / rows[k][k]
            for j in range(k, n):
                rows[i][j] -= factor * rows[k][j]
    return det


def effective_form():
    pairs = ((0, 1), (0, 2), (1, 2))
    generators = [matrix(3, lambda i, j: int((i, j) == (u, v)) - int((i, j) == (v, u)))
                  for u, v in pairs]
    components = [kron(a, a) for a in generators]
    k = matrix(9, lambda i, j: sum(term[i][j] for term in components))
    k_inverse = inverse(k)
    blocks = [kron(a, b) for a, b in product(generators[:2], repeat=2)]
    output = matrix(9, lambda i, j: 0)
    for left, right in ((blocks[0], blocks[1]), (blocks[2], blocks[3])):
        term = multiply(multiply(left, k_inverse), right)
        for i, j in product(range(9), repeat=2):
            output[i][j] += term[i][j] - term[j][i]
    return output


def check():
    form = effective_form()
    assert all(form[i][j] == -form[j][i] for i, j in product(range(9), repeat=2))
    # Product-order coordinates (00,01,02,10,11,12,20,21,22).
    nonzero = [(i, j, str(form[i][j])) for i in range(9) for j in range(i + 1, 9) if form[i][j]]
    assert nonzero == [(0, 5, '1/2'), (0, 7, '-1/2'), (1, 6, '-1'), (2, 3, '1'),
                       (4, 5, '-1/2'), (7, 8, '-1/2')]
    minor = determinant([row[:8] for row in form[:8]])
    assert minor == F(1, 16)
    print(f"Nonzero upper-triangular entries: {nonzero}")
    print(f"Leading 8 by 8 principal determinant: {minor}")


if __name__ == "__main__":
    check()
