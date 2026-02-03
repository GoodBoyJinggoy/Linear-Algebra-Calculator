import numpy as np
from fractions import Fraction

#need to implement functionality for rational numbers
def ero_swap(matrix: np.ndarray, ra: int, rb: int) -> np.ndarray:
    m = np.copy(matrix)
    temp = m[rb]
    matrix[rb] = matrix[ra]
    matrix[ra] = temp
    return matrix

def ero_constmul(matrix: np.ndarray, r: int, c) -> np.ndarray:
    return np.array([])

def ero_add_rowmul(matrix: np.ndarray, ra: int, rb: int, c) -> np.ndarray:
    return np.array([])

def rref(matrix: np.ndarray) -> np.ndarray:
    return np.array([])

#for testing
m = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ])
print(ero_swap(m, 2, 1))