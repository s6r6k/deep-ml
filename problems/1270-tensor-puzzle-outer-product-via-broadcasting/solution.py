import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    res = [[0 for c in range(len(b))] for r in range(len(a))]
    for r in range(len(a)):
        for c in range(len(b)):
            res[r][c] = a[r] * b[c]
    return res
