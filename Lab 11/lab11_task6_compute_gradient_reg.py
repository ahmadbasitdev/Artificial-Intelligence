"""
Lab 11 - Exercise 6: compute_gradient_reg   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data2.txt  (microchip tests -> accepted?)
  Dataset 2: Kaggle     Social_Network_Ads.csv

dJ/dw_j = (normal gradient) + (lambda / m) * w_j        dJ/db unchanged
"""
import numpy as np
from lab11_utils import load_data, prepare_kaggle, map_feature
from lab11_task3_compute_gradient import compute_gradient


# UNQ_C6
def compute_gradient_reg(X, y, w, b, lambda_=1):
    """
    Computes the gradient for logistic regression with regularization
    Args:
        X : (ndarray Shape (m,n)) data, m examples by n features
        y : (ndarray Shape (m,))  target value
        w : (ndarray Shape (n,))  parameters of the model
        b : (scalar)              bias parameter of the model
        lambda_ : (scalar,float)  regularization constant
    Returns
        dj_db : (scalar)             gradient of the cost w.r.t. b
        dj_dw : (ndarray Shape (n,)) gradient of the cost w.r.t. w
    """
    m, n = X.shape

    # gradient without regularization (Exercise 3)
    dj_db, dj_dw = compute_gradient(X, y, w, b)

    ### START CODE HERE ###
    for j in range(n):
        dj_dw[j] += (lambda_ / m) * w[j]     # extra pull of each weight towards 0
    ### END CODE HERE ###

    return dj_db, dj_dw


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (microchips, feature-mapped to 27 features)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data2.txt")
    X_mapped = map_feature(X_train[:, 0], X_train[:, 1])
    np.random.seed(1)
    initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
    initial_b = 0.5
    dj_db, dj_dw = compute_gradient_reg(X_mapped, y_train, initial_w, initial_b, 0.5)
    print("dj_db:", dj_db)                                    # Expected: 0.07138288792343
    print("First few elements of regularized dj_dw:\n", dj_dw[:4].tolist())
    # Expected: [-0.010386028450548, 0.011409852883280, 0.0536273463274, 0.003140278267313]

    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled + mapped)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    X_map = map_feature(X_tr[:, 0], X_tr[:, 1])
    np.random.seed(1)
    initial_w = np.random.rand(X_map.shape[1]) - 0.5
    dj_db, dj_dw = compute_gradient_reg(X_map, y_tr, initial_w, 0.5, 0.5)
    print("dj_db:", dj_db)
    print("First few elements of regularized dj_dw:\n", dj_dw[:4].tolist())
