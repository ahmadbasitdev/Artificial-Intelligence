"""
Lab 15 - Exercise 4: get_best_split
Try every feature, compute its information gain, and return the feature with the biggest gain.
"""
from lab15_utils import load_data, feature_names
from lab15_task3_information_gain import compute_information_gain


# UNQ_C4
def get_best_split(X, y, node_indices):
    """
    Returns the feature that gives the highest information gain at this node.
    Args:
        X (ndarray)        : data matrix
        y (ndarray)        : labels
        node_indices (list): indices of the examples at this node
    Returns:
        best_feature (int): index of the best feature (-1 if no feature helps)
    """
    num_features = X.shape[1]

    best_feature = -1               # -1 means "no useful split found yet"
    max_information_gain = 0

    ### START CODE HERE ###
    for feature in range(num_features):
        gain = compute_information_gain(X, y, node_indices, feature)   # gain of this feature
        if gain > max_information_gain:                                # better than the best so far?
            max_information_gain = gain
            best_feature = feature
    ### END CODE HERE ###

    return best_feature


if __name__ == "__main__":
    X_train, y_train = load_data()
    root_indices = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    best = get_best_split(X_train, y_train, root_indices)
    print("Best feature to split on at the root: %d (%s)" % (best, feature_names[best]))   # Expected: 2 (Solitary)

    # Also try some deeper nodes (these are the nodes used in the next file)
    left_of_root = [0, 1, 4, 5, 7]       # mushrooms with Solitary = 1
    right_of_root = [2, 3, 6, 8, 9]      # mushrooms with Solitary = 0
    best = get_best_split(X_train, y_train, left_of_root)
    print("Best feature for the node 'Solitary = 1': %d (%s)" % (best, feature_names[best]))   # 0 (Brown Cap)
    best = get_best_split(X_train, y_train, right_of_root)
    print("Best feature for the node 'Solitary = 0': %d (%s)" % (best, feature_names[best]))   # 1 (Tapering Stalk Shape)
