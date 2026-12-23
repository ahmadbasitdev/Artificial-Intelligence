"""
Lab 15 - Section 5: Building the tree (repeat "find best split -> split" until max depth)
Stopping rule used in the lab: maximum depth = 2.

Two versions are given:
  1. build_tree_recursive : the lab's version, it PRINTS the tree
  2. build_tree           : the same idea, but it RETURNS the tree so we can draw it and predict with it
"""
import numpy as np
from lab15_utils import load_data, feature_names, draw_tree
from lab15_task2_split_dataset import split_dataset
from lab15_task4_get_best_split import get_best_split


# ---------------------------------------------------------------- version 1 (prints)
def build_tree_recursive(X, y, node_indices, branch_name, max_depth, current_depth):
    """Splits the data again and again, and prints what it does."""
    # Stopping rule: maximum depth reached -> this is a leaf
    if current_depth == max_depth:
        print(" " + "-" * current_depth, "%s leaf node with indices" % branch_name, node_indices)
        return

    # Otherwise: find the best feature and split on it
    best_feature = get_best_split(X, y, node_indices)
    print("-" * current_depth, "Depth %d, %s: Split on feature: %d" % (current_depth, branch_name, best_feature))

    left_indices, right_indices = split_dataset(X, node_indices, best_feature)

    # repeat for the left and the right branch
    build_tree_recursive(X, y, left_indices, "Left", max_depth, current_depth + 1)
    build_tree_recursive(X, y, right_indices, "Right", max_depth, current_depth + 1)


# ---------------------------------------------------------------- version 2 (returns the tree)
def build_tree(X, y, node_indices, max_depth, current_depth=0):
    """
    Returns the tree as nested dictionaries:
      split node : {"feature": f, "left": subtree, "right": subtree}
      leaf node  : {"leaf": 1 (edible) or 0 (poisonous), "indices": [...]}
    """
    best_feature = get_best_split(X, y, node_indices)

    # Make a LEAF if: max depth reached, or no feature helps (-1), or the node is already pure
    pure = len(set(y[node_indices])) == 1
    if current_depth == max_depth or best_feature == -1 or pure:
        edible_fraction = np.mean(y[node_indices])
        prediction = 1 if edible_fraction > 0.5 else 0        # majority vote
        return {"leaf": prediction, "indices": node_indices}

    left_indices, right_indices = split_dataset(X, node_indices, best_feature)
    return {"feature": best_feature,
            "left": build_tree(X, y, left_indices, max_depth, current_depth + 1),
            "right": build_tree(X, y, right_indices, max_depth, current_depth + 1)}


def predict_one(tree, x):
    """Follows the questions of the tree for ONE mushroom x and returns 1 (edible) or 0 (poisonous)."""
    while "leaf" not in tree:                  # keep going until we reach a leaf
        if x[tree["feature"]] == 1:
            tree = tree["left"]                # answer "yes"
        else:
            tree = tree["right"]               # answer "no"
    return tree["leaf"]


if __name__ == "__main__":
    X_train, y_train = load_data()
    root_indices = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    print("--- Version 1: the lab's printed tree ---")
    build_tree_recursive(X_train, y_train, root_indices, "Root", max_depth=2, current_depth=0)
    # Expected:
    #  Depth 0, Root: Split on feature: 2
    # - Depth 1, Left: Split on feature: 0
    #  -- Left leaf node with indices [0, 1, 4, 7]
    #  -- Right leaf node with indices [5]
    # - Depth 1, Right: Split on feature: 1
    #  -- Left leaf node with indices [8]
    #  -- Right leaf node with indices [2, 3, 6, 9]

    print("\n--- Version 2: the same tree as a dictionary ---")
    tree = build_tree(X_train, y_train, root_indices, max_depth=2)
    print(tree)
    draw_tree(tree, feature_names, "lab15_tree.png", "Decision tree (max depth 2)")

    # training accuracy
    predictions = np.array([predict_one(tree, x) for x in X_train])
    print("\nPredictions:", predictions)
    print("Labels:     ", y_train)
    print("Training accuracy: %.0f%%" % (np.mean(predictions == y_train) * 100))

    # classify new mushrooms: [Brown Cap, Tapering Stalk, Solitary]
    for x, name in [([1, 1, 1], "brown, tapering, solitary"), ([0, 0, 0], "red, enlarging, not solitary"),
                    ([0, 1, 0], "red, tapering, not solitary")]:
        label = predict_one(tree, np.array(x))
        print(f"New mushroom ({name}) -> {'edible' if label == 1 else 'poisonous'}")
    print("\nSaved: lab15_tree.png")
