import numpy as np
import math

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    distance = 0.0
    for i,j in zip(x,y):
        distance+=(i-j)**2
    return math.sqrt(distance)
        