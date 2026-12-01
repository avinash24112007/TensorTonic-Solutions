import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y = np.asarray(y,dtype=float)
    counts = np.asarray(np.unique(y, return_counts=True)[1])
    probs = counts / len(y)
    return -np.sum(probs*np.log2(probs))