import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    # Write code here
    points = np.asarray(points, dtype=float)
    # if points.ndim == 1:
        
    x = points[..., 0]
    y = points[..., 1]
    z = points[..., 2]

    xdash = x*np.cos(theta) - y*np.sin(theta)
    ydash = x*np.sin(theta) + y*np.cos(theta)

    return np.stack([xdash, ydash, z], axis=-1)
    