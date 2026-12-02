import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    # Write code here
    tonp = lambda x: np.array(x)

    yt = tonp(y_true)
    yp = tonp(y_pred)

    return -np.mean(np.log(yp[np.arange(len(yt)) ,yt]))