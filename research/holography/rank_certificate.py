"""Reproduce the odd tensor-power rank certificates in R06."""

from fractions import Fraction
from itertools import product


PRIME = 101


def tensor_matrix(copies):
    """Expand the R06 integer tensor in the lexicographic product basis."""
    basis = [((a, b, 1), (b, a, -1)) for a, b in ((0, 1), (0, 2), (1, 2))]
    dimension = 3 ** copies
    matrix = [[0] * dimension for _ in range(dimension)]
    for index, factors in enumerate(product(basis, repeat=copies), start=1):
        coefficient = pow(index, 7, 251)
        for entries in product(*factors):
            row = column = 0
            sign = 1
            for a, b, sign_ab in entries:
                row = 3 * row + a
                column = 3 * column + b
                sign *= sign_ab
            matrix[row][column] += coefficient * sign
    return matrix


def determinant_mod_prime(matrix, prime):
    """Compute a square integer matrix's determinant in a prime field."""
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("A determinant requires a square matrix")
    rows = [[value % prime for value in row] for row in matrix]
    determinant = 1
    for column in range(size):
        pivot = next((i for i in range(column, size) if rows[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant = -determinant
        diagonal = rows[column][column]
        determinant = determinant * diagonal % prime
        inverse = pow(diagonal, -1, prime)
        for i in range(column + 1, size):
            factor = rows[i][column] * inverse % prime
            if factor:
                for j in range(column, size):
                    rows[i][j] = (rows[i][j] - factor * rows[column][j]) % prime
    return determinant % prime


def rational_rank(matrix):
    """Exact row reduction for the small three-copy comparison."""
    rows = [list(map(Fraction, row)) for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, len(rows)):
            factor = rows[i][column] / rows[rank][column]
            if factor:
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def certificates():
    for copies, order in ((3, 24), (5, 242)):
        matrix = tensor_matrix(copies)
        size = len(matrix)
        if any(matrix[i][j] != -matrix[j][i] for i in range(size) for j in range(size)):
            raise ValueError("The specified integer matrix must be skew-symmetric")
        minor = [row[:order] for row in matrix[:order]]
        residue = determinant_mod_prime(minor, PRIME)
        yield f"{copies} copies: leading {order} by {order} minor modulo {PRIME} = {residue}"
        if copies == 3:
            yield f"3 copies: rational rank = {rational_rank(matrix)}"


if __name__ == "__main__":
    print("\n".join(certificates()))
