import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    n = len(x)
    dot = 0.0
    for i in range(0,n):
        dot = dot + (x[i]*y[i])
    return dot