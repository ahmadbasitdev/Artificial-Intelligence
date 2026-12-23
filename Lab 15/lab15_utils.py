"""
Lab 15 helper file (plays the role of the lab's utils.py).
 - the mushroom dataset (10 examples, 3 one-hot encoded features)
 - draw_tree(): saves a picture of a finished tree as a PNG file
Nothing graded lives here.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # save pictures to files, no window needed
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))

# Each row is one mushroom: [Brown Cap, Tapering Stalk Shape, Solitary]   (1 = yes, 0 = no)
X_train = np.array([[1, 1, 1], [1, 0, 1], [1, 0, 0], [1, 0, 0], [1, 1, 1],
                    [0, 1, 1], [0, 0, 0], [1, 0, 1], [0, 1, 0], [1, 0, 0]])
# Label: 1 = edible, 0 = poisonous
y_train = np.array([1, 1, 0, 0, 1, 0, 0, 1, 1, 0])

feature_names = ["Brown Cap", "Tapering Stalk Shape", "Solitary"]


def load_data():
    return X_train.copy(), y_train.copy()


def draw_tree(tree, names, filename, title="Decision tree"):
    """
    Draws a tree stored as nested dictionaries:
      split node : {"feature": f, "left": subtree, "right": subtree}
      leaf node  : {"leaf": 0 or 1, "indices": [...]}
    """
    leaf_counter = [0]
    positions = []                     # (x, y, text, is_leaf)
    lines = []                         # (x1, y1, x2, y2, label)

    def place(node, depth):
        """returns the x position of this node; leaves get consecutive x values"""
        if "leaf" in node:
            x = leaf_counter[0]; leaf_counter[0] += 1
            word = "Edible" if node["leaf"] == 1 else "Poisonous"
            positions.append((x, -depth, f"{word}\nexamples {node['indices']}", True, node["leaf"]))
            return x
        xl = place(node["left"], depth + 1)
        xr = place(node["right"], depth + 1)
        x = (xl + xr) / 2
        positions.append((x, -depth, f"Split on\n{names[node['feature']]}?", False, None))
        lines.append((x, -depth, xl, -depth - 1, "yes (1)"))
        lines.append((x, -depth, xr, -depth - 1, "no (0)"))
        return x

    place(tree, 0)
    plt.figure(figsize=(9, 4.5))
    for x1, y1, x2, y2, lab in lines:
        plt.plot([x1, x2], [y1, y2], c="gray", zorder=1)
        plt.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.05, lab, fontsize=8, ha="center", color="#444444")
    for x, y, text, is_leaf, label in positions:
        colour = "#cfeede" if (is_leaf and label == 1) else ("#f8d3d0" if is_leaf else "#dbe8f7")
        plt.text(x, y, text, ha="center", va="center", fontsize=9,
                 bbox=dict(boxstyle="round,pad=0.4", fc=colour, ec="black"), zorder=2)
    plt.title(title)
    plt.axis("off")
    plt.xlim(-0.7, leaf_counter[0] - 0.3)
    plt.ylim(-2.6, 0.5)
    plt.savefig(os.path.join(HERE, filename), dpi=150, bbox_inches="tight")
    plt.close()
