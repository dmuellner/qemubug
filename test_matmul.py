#!/usr/bin/env python

import numpy as np

A = np.zeros((10,2), dtype=np.double)
A[0,0] = 1
B = np.array([[1,2,3],[4,5,6]], dtype=np.double)
print("A")
print(A)
print("B")
print(B)
print("matrix product A @ B")
P = A @ B
print(P)
assert((P[1:,:] == 0).all())
