import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    res = [[0 for c in range(len(b[0]))] for r in range(len(a))]
    for r in range(len(a)):
        for c in range(len(b[0])):
            sumi = 0
            for k in range(len(a[0])):
                sumi += a[r][k] * b[k][c]
            res[r][c] = sumi
    return res