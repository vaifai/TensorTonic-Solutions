import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    rows,cols = len(A),len(A[0])
    transpose = np.zeros((cols,rows))
    for i in range(rows):
        for j in range(cols):
            transpose[j][i]=A[i][j]
    return transpose
