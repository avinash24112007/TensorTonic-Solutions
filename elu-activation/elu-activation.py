import numpy as np

def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    return list(map(lambda z: z if z>0 else alpha * (np.exp(z) - 1), x))