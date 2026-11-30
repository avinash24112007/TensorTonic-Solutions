import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    pos = np.exp(x)
    neg = np.exp(-x)
    return (pos - neg) / (pos + neg)