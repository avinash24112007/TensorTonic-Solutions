import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    x = np.asarray(x)
    y = np.asarray(y)
    return np.sum(((x-y)**2))**0.5