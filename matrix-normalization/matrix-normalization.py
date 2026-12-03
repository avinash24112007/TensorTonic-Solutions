import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    m = np.array(matrix)
    
    if norm_type=="l1":
        if axis == 0:
            norm = np.sum(np.abs(m), axis=0, keepdims=True)
            return m / norm
        if axis == 1:
            norm = np.sum(np.abs(m), axis=1, keepdims=True)
            return m / norm
        else:
            norm = np.sum(np.abs(m), keepdims=True)
            return m / norm
        
    if norm_type=="l2":
        if axis == 0:
            norm = np.sum(m**2, axis=0, keepdims=True)**0.5
            norm = np.where(norm==0, 1, norm)
            return m / norm
        if axis == 1:
            norm = np.sum(m**2, axis=1, keepdims=True)**0.5
            norm = np.where(norm==0, 1, norm)
            return m / norm
        else:
            norm = np.sum(m**2, keepdims=True)**0.5
            norm = np.where(norm==0, 1, norm)
            return m / norm
    if norm_type == 'max':
        if axis == 0:
            norm = np.max(np.abs(m), axis=0, keepdims=True)
            return m / norm
        if axis == 1:
            norm = np.max(np.abs(m), axis=1, keepdims=True)
            return m / norm
        else:
            norm = np.max(np.abs(m), keepdims=True)
            return m / norm
        