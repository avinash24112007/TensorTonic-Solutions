import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    
    if x.ndim == 1:
        m = np.max(x)
        exp = np.exp((x - m))
        return exp / exp.sum()
    else:
        m = np.max(x, axis =1, keepdims = True)
        exp = np.exp((x - m))
        return exp / exp.sum(axis=1, keepdims=True)
    
    
    