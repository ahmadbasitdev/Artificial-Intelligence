"""
Lab 9 - Task 2: Alpha-Beta Pruning
Game tree from the manual (Alpha-Beta section):

              A (MAX)
            /         \
        B (MIN)       C (MIN)
        /    \        /    \
     D(MAX) E(MAX) F(MAX) G(MAX)
     / \     / \    / \    / \
    3   5   6   9  1   2  0  -1

Expected: root value = 5, E's right leaf (9) and the whole of G are pruned.
"""

import math

leaves_visited = []   # to show which leaves were actually evaluated


def alpha_beta(node, depth, is_maximizing, alpha, beta):
    # Leaf node: return its value
    if not isinstance(node, list):
        leaves_visited.append(node)
        return node

    if is_maximizing:
        best_val = -math.inf
        for child in node:
            value = alpha_beta(child, depth + 1, False, alpha, beta)
            best_val = max(best_val, value)
            alpha = max(alpha, best_val)
            if beta <= alpha:      # prune remaining children
                break
        return best_val
    else:
        best_val = math.inf
        for child in node:
            value = alpha_beta(child, depth + 1, True, alpha, beta)
            best_val = min(best_val, value)
            beta = min(beta, best_val)
            if beta <= alpha:      # prune remaining children
                break
        return best_val


if __name__ == "__main__":
    tree = [
        [[3, 5], [6, 9]],     # B: D = [3, 5], E = [6, 9]
        [[1, 2], [0, -1]],    # C: F = [1, 2], G = [0, -1]
    ]
    total_leaves = 8

    # Initial call: minimax(0, 0, true, -INFINITY, +INFINITY)
    result = alpha_beta(tree, 0, True, -math.inf, math.inf)

    print("Optimal value at root A =", result)          # Expected: 5
    print("Leaves evaluated        :", leaves_visited)  # [3, 5, 6, 1, 2]
    print(f"Leaves pruned           : {total_leaves - len(leaves_visited)} "
          f"of {total_leaves} (9 under E, and 0, -1 under G)")
