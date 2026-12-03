import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    # Write code here
    p = np.array(points)
    x = p[..., 0]
    y = p[..., 1]
    z = p[..., 2]
    cos = np.cos(theta)
    sin= np.sin(theta)
    xd = x*cos-y*sin
    yd = x*sin+y*cos

    return np.stack([xd, yd, z],axis=-1)