import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    v = np.array(v,dtype=np.float64)
    l1 = np.sum(np.abs(v)).item()
    l2 = np.sqrt(np.sum(v**2)).item()
    l3 = np.max(np.abs(v)).item()
    return np.array([l1,l2,l3])