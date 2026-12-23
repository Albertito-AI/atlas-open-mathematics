"""Integer check of the published 21-term example using its ordinal convention."""
from itertools import product

terms = (0, 3, 16, 47, 49, 55, 80, 114, 119, 129, 147, 151, 154, 155, 166,
         182, 184, 204, 205, 224, 228)
words = list(product(range(3), repeat=5))
pairs = ((0, 1), (0, 2), (1, 2))

def build(sign):
    matrix = [[0]*242 for _ in range(242)]
    for t in terms:
        for r, word in enumerate(words[:-1]):
            v = sign if t == 16 else 1
            x = 0
            for a, u in zip(words[t], word):
                j, k = pairs[a]
                if u == j:
                    x = 3*x + k
                elif u == k:
                    x = 3*x + j
                    v = -v
                else:
                    break
            else:
                if x < 242:
                    matrix[r][x] += v
    return matrix

def bareiss(a):
    n = len(a)
    previous = orientation = 1
    for k in range(n-1):
        if a[k][k] == 0:
            swap = next((j for j in range(k+1, n) if a[j][k]), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            orientation *= -1
        pivot = a[k][k]
        for i in range(k+1, n):
            q = a[i][k]
            for j in range(k+1, n):
                num = a[i][j]*pivot - q*a[k][j]
                a[i][j], rem = divmod(num, previous)
                if rem:
                    raise ArithmeticError("Bareiss division was not exact")
            a[i][k] = 0
        previous = pivot
    return orientation*a[-1][-1]

if __name__ == "__main__":
    for sign, reference in ((1, 25), (-1, 1)):
        det = bareiss(build(sign))
        print("Coefficient of ordinal 16:", sign, "leading determinant:", det)
        if det != reference:
            raise ValueError("Unexpected determinant")
