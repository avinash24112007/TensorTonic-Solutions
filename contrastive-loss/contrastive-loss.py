import numpy as np

def contrastive_loss(a: list, b: list, y: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    D = np.sum((a-b)**2, axis=-1)**0.5

    y = np.asarray(y, dtype=float)
    L = y*(D**2)+(1-y)*(np.maximum(0, margin - D))**2
    return np.mean(L) if reduction == "mean" else np.sum(L)