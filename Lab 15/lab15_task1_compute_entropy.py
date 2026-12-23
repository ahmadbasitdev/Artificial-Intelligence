"""
Lab 15 - Exercise 1: compute_entropy
Entropy measures how MIXED (impure) a node is.
    H(p) = -p*log2(p) - (1-p)*log2(1-p)        p = fraction of edible mushrooms in the node
  all the same label  -> entropy 0   (perfectly pure)
  half edible/half not -> entropy 1  (as mixed as possible)
"""
import numpy as np
from lab15_utils import load_data


# UNQ_C1
def compute_entropy(y):
    """
    Computes the entropy of a node.
    Args:
        y (ndarray): labels at the node, 1 = edible, 0 = poisonous
    Returns:
        entropy (float)
    """
    entropy = 0.

    ### START CODE HERE ###
    if len(y) == 0:                       # empty node: nothing is mixed
        return 0.

    p = np.sum(y == 1) / len(y)           # fraction of edible mushrooms

    if p == 0 or p == 1:                  # pure node (log2(0) is undefined, so return 0)
        entropy = 0.
    else:
        entropy = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
    ### END CODE HERE ###

    return entropy


if __name__ == "__main__":
    X_train, y_train = load_data()
    print("y_train:", y_train)
    print("Entropy at root node:", compute_entropy(y_train))                      # Expected: 1.0

    print("\nMore examples:")
    print("all edible        [1,1,1,1]  ->", compute_entropy(np.array([1, 1, 1, 1])))   # 0.0
    print("all poisonous     [0,0,0,0]  ->", compute_entropy(np.array([0, 0, 0, 0])))   # 0.0
    print("half and half     [1,1,0,0]  ->", compute_entropy(np.array([1, 1, 0, 0])))   # 1.0
    print("4 edible, 1 not   [1,1,1,1,0] ->", round(compute_entropy(np.array([1, 1, 1, 1, 0])), 4))  # 0.7219
