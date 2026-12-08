import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    dot_product = 0.0
    for i,j in zip(x,y):
        dot_product+=i*j
    return dot_product