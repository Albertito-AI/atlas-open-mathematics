"""Pure-state comparison in bits. Needs NumPy. No quantum hardware is used."""
import sys,json
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from certificates import matrix
examples=json.loads((root/'examples.json').read_text())
for i in (1,4,5):
    example=examples[i]
    M=np.array(matrix(example['terms'],example['negative']),dtype=float)
    norm=(M*M).sum()
    assert norm==32*len(example['terms'])
    s=np.linalg.svd(M,compute_uv=False)
    assert s[-1]<1e-10 and s[-2]>1e-10
    p=s[:-1]**2/norm
    assert abs(sum(p)-1)<1e-12
    S=-np.dot(p,np.log2(p))
    assert 0<S<np.log2(242)
    print(f"{example['name']}: entropy {S:.8f} bits, maximum at rank 242 {np.log2(242):.8f}")
