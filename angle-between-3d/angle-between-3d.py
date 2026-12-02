import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    v=np.asarray(v, dtype=float)
    w=np.asarray(w, dtype=float)
    def norm(mat):
        return np.sum(mat**2)**0.5
    c = v.dot(w) / (np.dot(norm(v), norm(w)))
    return np.arccos(np.clip(c, -1.0, 1.0))