import numpy as np
def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    res = [np.mean(values[i: i+window_size]) for i in range(len(values) - window_size + 1)]
    return res