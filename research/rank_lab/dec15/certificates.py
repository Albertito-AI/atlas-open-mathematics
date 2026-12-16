"""Verify unit minors and the stationary vector, with exact integer arithmetic.
Run with Python >= 3.10. Ordinal digits 0,1,2 mean pairs 01,02,12.
"""
from itertools import product
from pathlib import Path
import json
from rank15.upper import bareiss

def matrix(terms, negative):
    if len(set(terms)) != len(terms) or not set(negative) <= set(terms):
        raise ValueError('repeated term or sign outside support')
    a = [[0]*243 for _ in range(243)]
    stationary = [0]*243
    for t in terms:
        if not 0<=t<243:
            raise ValueError('bad ordinal')
        coefficient = -1 if t in negative else 1
        # Levi-Civita orientation is negative for the 02 pair.
        stationary[242-t] = coefficient * (-1)**sum((t//p)%3==1 for p in (1,3,9,27,81))
        for flip in product((0,1),repeat=5):
            r=c=0
            for p,rev in zip((81,27,9,3,1),flip):
                i,j=((0,1),(0,2),(1,2))[(t//p)%3]
                r=3*r+(j if rev else i)
                c=3*c+(i if rev else j)
            if a[r][c]:
                raise ArithmeticError('position collision')
            a[r][c] = coefficient*(-1)**sum(flip)
    if any(sum(x*y for x,y in zip(row,stationary)) for row in a):
        raise ArithmeticError('stationary check failed')
    return a

def main():
    for row in json.loads(Path(__file__).with_name('examples.json').read_text()):
        a=matrix(row['terms'],row['negative'])
        det=bareiss([r[:-1] for r in a[:-1]])
        print(f"{row['name']}: {len(row['terms'])} terms, delete 242, determinant {det}")
        if det!=row['expected']:
            raise ArithmeticError('unexpected determinant')

if __name__=='__main__':
    main()
