import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    return np.sum(np.asarray(v, dtype=float)**2, axis=-1)**0.5