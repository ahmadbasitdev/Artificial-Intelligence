"""
Lab 11 - Exercise 5: compute_cost_reg   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data2.txt  (microchip tests -> accepted?)
  Dataset 2: Kaggle     Social_Network_Ads.csv

J_reg = J + (lambda / 2m) * sum(w_j^2)        (b is NOT regularized)
"""
import numpy as np
from lab11_utils import load_data, prepare_kaggle, map_feature
from lab11_task2_compute_cost import compute_cost


# UNQ_C5
def compute_cost_reg(X, y, w, b, lambda_=1):
    """
    Computes the cost over all examples with regularization
    Args:
        X : (ndarray Shape (m,n)) data, m examples by n features
        y : (ndarray Shape (m,))  target value
        w : (ndarray Shape (n,))  parameters of the model
        b : (scalar)              bias parameter of the model
        lambda_ : (scalar, float) controls the amount of regularization
    Returns:
        total_cost : (scalar) cost
    """
    m, n = X.shape

    # cost without regularization (Exercise 2)
    cost_without_reg = compute_cost(X, y, w, b)

    reg_cost = 0.
    ### START CODE HERE ###
    reg_cost = (lambda_ / (2 * m)) * np.sum(np.square(w))   # penalty on big weights
    ### END CODE HERE ###

    total_cost = cost_without_reg + reg_cost
    return total_cost


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (microchips, feature-mapped to 27 features)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data2.txt")
    X_mapped = map_feature(X_train[:, 0], X_train[:, 1])
    print("Shape before / after feature mapping:", X_train.shape, X_mapped.shape)
    np.random.seed(1)
    initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
    initial_b = 0.5
    cost = compute_cost_reg(X_mapped, y_train, initial_w, initial_b, 0.5)
    print("Regularized cost :", cost)                  # Expected: 0.6618252552483948

    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled + mapped)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    X_map = map_feature(X_tr[:, 0], X_tr[:, 1])
    print("Shape before / after feature mapping:", X_tr.shape, X_map.shape)
    np.random.seed(1)
    initial_w = np.random.rand(X_map.shape[1]) - 0.5
    for lam in (0, 0.5, 5):
        print(f"Regularized cost with lambda = {lam:>3}: {compute_cost_reg(X_map, y_tr, initial_w, 0.5, lam):.4f}")
    print("(a bigger lambda adds a bigger penalty for large weights)")
