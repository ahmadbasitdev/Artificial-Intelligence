"""
Lab 15 - Exercise 2: split_dataset
Splits the examples at a node into a LEFT branch (feature value 1)
and a RIGHT branch (feature value 0).
"""
from lab15_utils import load_data, feature_names


# UNQ_C2
def split_dataset(X, node_indices, feature):
    """
    Splits the data at the given node into left and right branches.
    Args:
        X (ndarray)       : data matrix, one row per mushroom
        node_indices (list): indices of the mushrooms at this node
        feature (int)     : which feature to split on (0, 1 or 2)
    Returns:
        left_indices  (list): indices whose feature value is 1
        right_indices (list): indices whose feature value is 0
    """
    left_indices = []
    right_indices = []

    ### START CODE HERE ###
    for index in node_indices:
        if X[index, feature] == 1:
            left_indices.append(index)        # feature = 1 -> go left
        else:
            right_indices.append(index)       # feature = 0 -> go right
    ### END CODE HERE ###

    return left_indices, right_indices


if __name__ == "__main__":
    X_train, y_train = load_data()
    root_indices = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    # Case 1: split ALL mushrooms on feature 0 (Brown Cap)
    left, right = split_dataset(X_train, root_indices, 0)
    print("CASE 1 (all mushrooms, Brown Cap):")
    print("Left indices: ", left)                    # Expected: [0, 1, 2, 3, 4, 7, 9]
    print("Right indices:", right)                   # Expected: [5, 6, 8]

    # Case 2: only a subset of the mushrooms
    left, right = split_dataset(X_train, [0, 2, 4, 6, 8], 0)
    print("\nCASE 2 (mushrooms 0, 2, 4, 6, 8, Brown Cap):")
    print("Left indices: ", left)                    # Expected: [0, 2, 4]
    print("Right indices:", right)                   # Expected: [6, 8]

    # Bonus: how every feature splits the root
    print("\nSplitting the root on each feature:")
    for f in range(3):
        left, right = split_dataset(X_train, root_indices, f)
        print(f"  feature {f} ({feature_names[f]}): left = {left}, right = {right}")
