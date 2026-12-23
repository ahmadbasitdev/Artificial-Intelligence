"""
Lab 15 - Exercise 3: compute_information_gain
Information gain = how much a split reduces the mess (entropy).

  gain = H(node) - ( w_left * H(left) + w_right * H(right) )

  w_left / w_right = fraction of the node's examples that went left / right
"""
from lab15_utils import load_data, feature_names
from lab15_task1_compute_entropy import compute_entropy
from lab15_task2_split_dataset import split_dataset


# UNQ_C3
def compute_information_gain(X, y, node_indices, feature):
    """
    Computes the information gain of splitting the node on a given feature.
    Args:
        X (ndarray)        : data matrix
        y (ndarray)        : labels (1 = edible, 0 = poisonous)
        node_indices (list): indices of the examples at this node
        feature (int)      : feature to split on
    Returns:
        information_gain (float)
    """
    # Split the node into the two branches (Exercise 2)
    left_indices, right_indices = split_dataset(X, node_indices, feature)

    # The labels at the node and at each branch
    y_node = y[node_indices]
    y_left = y[left_indices]
    y_right = y[right_indices]

    information_gain = 0

    ### START CODE HERE ###
    # 1. what fraction of the examples went left / right?
    w_left = len(left_indices) / len(node_indices)
    w_right = len(right_indices) / len(node_indices)

    # 2. entropy before the split and in each branch (Exercise 1)
    entropy_node = compute_entropy(y_node)
    entropy_left = compute_entropy(y_left)
    entropy_right = compute_entropy(y_right)

    # 3. average entropy after the split (weighted by branch size)
    weighted_entropy = w_left * entropy_left + w_right * entropy_right

    # 4. gain = entropy before - entropy after
    information_gain = entropy_node - weighted_entropy
    ### END CODE HERE ###

    return information_gain


if __name__ == "__main__":
    X_train, y_train = load_data()
    root_indices = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    gain0 = compute_information_gain(X_train, y_train, root_indices, 0)
    print("Information gain from splitting the root on brown cap:           ", gain0)   # 0.0348515545596770
    gain1 = compute_information_gain(X_train, y_train, root_indices, 1)
    print("Information gain from splitting the root on tapering stalk shape:", gain1)   # 0.1245112497836531
    gain2 = compute_information_gain(X_train, y_train, root_indices, 2)
    print("Information gain from splitting the root on solitary:            ", gain2)   # 0.2780719051126377

    print("\nSummary:")
    for f, g in enumerate([gain0, gain1, gain2]):
        print(f"  {feature_names[f]:<22} gain = {g:.4f}")
    print("The biggest gain is for 'Solitary', so it is the best first question to ask.")
