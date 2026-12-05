import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    dot_prod = 0.0
    for i, j in  zip(x,y):
        dot_prod += i*j

    return dot_prod