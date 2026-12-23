r"""
Lab 9 - Task 1: Minimax Algorithm
Game tree from the manual (Mini-Max section):

            A (MAX)
          /         \
      B (MIN)       C (MIN)
      /    \        /    \
   D(MAX) E(MAX) F(MAX) G(MAX)
   / \     / \    / \    / \
 -1   4   2   6  -3 -5  0   7      <- terminal values

A tree is represented as nested lists: a leaf is a number,
an internal node is a list of its children.
"""

import math


def minimax(node, depth, is_maximizing):
    # Base case: leaf node (or depth exhausted)
    if not isinstance(node, list):
        return node

    if is_maximizing:
        best_val = -math.inf
        for child in node:
            value = minimax(child, depth + 1, False)
            best_val = max(best_val, value)
        return best_val
    else:
        best_val = math.inf
        for child in node:
            value = minimax(child, depth + 1, True)
            best_val = min(best_val, value)
        return best_val


if __name__ == "__main__":
    # [[D, E], [F, G]]  ->  B = [D, E], C = [F, G]
    tree = [
        [[-1, 4], [2, 6]],    # B: D = [-1, 4], E = [2, 6]
        [[-3, -5], [0, 7]],   # C: F = [-3, -5], G = [0, 7]
    ]

    result = minimax(tree, 0, True)
    print("Minimax tree: A(MAX) -> B,C(MIN) -> D,E,F,G(MAX) -> leaves")
    print("Optimal value at root A =", result)   # Expected: 4

    # Step-by-step values (same as the manual)
    D = minimax([-1, 4], 2, True)
    E = minimax([2, 6], 2, True)
    F = minimax([-3, -5], 2, True)
    G = minimax([0, 7], 2, True)
    B = min(D, E)
    C = min(F, G)
    print(f"D={D}, E={E}, F={F}, G={G}")
    print(f"B=min(D,E)={B}, C=min(F,G)={C}, A=max(B,C)={max(B, C)}")

    # Second example (2nd version in the manual): leaves 3, 5, 2, 9
    tree2 = [[3, 5], [2, 9]]
    print("\nExample 2 optimal value =", minimax(tree2, 0, True))  # Expected: 3
    left = minimax(tree2[0], 1, False)
    right = minimax(tree2[1], 1, False)
    print("Best move for MAX:", "LEFT" if left >= right else "RIGHT")
