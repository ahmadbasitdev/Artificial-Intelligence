"""
Lab 11 - Exercise 3: compute_gradient   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data1.txt
  Dataset 2: Kaggle     Social_Network_Ads.csv

dJ/dw_j = 1/m * sum (f_i - y_i) * x_ij          dJ/db = 1/m * sum (f_i - y_i)
(looks exactly like linear regression, but f is now sigmoid(w.x + b))
"""
import numpy as np
from lab11_utils import load_data, prepare_kaggle
from lab11_task1_sigmoid import sigmoid


# UNQ_C3
def compute_gradient(X, y, w, b, *argv):
    """
    Computes the gradient for logistic regression
    Args:
        X : (ndarray Shape (m,n)) data, m examples by n features
        y : (ndarray Shape (m,))  target value
        w : (ndarray Shape (n,))  parameters of the model
        b : (scalar)              bias parameter of the model
    Returns
        dj_db : (scalar)           gradient of the cost w.r.t. b
        dj_dw : (ndarray Shape (n,)) gradient of the cost w.r.t. w
    """
    m, n = X.shape
    dj_dw = np.zeros(w.shape)
    dj_db = 0.

    ### START CODE HERE ###
    z = np.dot(X, w) + b              # z for every example
    f = sigmoid(z)                    # predicted probabilities
    err = f - y                       # error of every example

    dj_db = np.sum(err) / m           # average error
    for j in range(n):                # one slope per feature
        dj_dw[j] = np.sum(err * X[:, j]) / m
    ### END CODE HERE ###

    return dj_db, dj_dw


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (exam scores)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data1.txt")
    m, n = X_train.shape
    dj_db, dj_dw = compute_gradient(X_train, y_train, np.zeros(n), 0.)
    print("dj_db at initial w and b (zeros):", dj_db)                  # Expected: -0.1
    print("dj_dw at initial w and b (zeros):", dj_dw.tolist())
    # Expected: [-12.00921658929115, -11.262842205513591]
    dj_db, dj_dw = compute_gradient(X_train, y_train, np.array([0.2, -0.5]), -24)
    print("dj_db at test w and b:", dj_db)                              # Expected: -0.5999999999991071
    print("dj_dw at test w and b:", dj_dw.tolist())
    # Expected: [-44.83135361787379, -44.37384124953978]

    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    m, n = X_tr.shape
    dj_db, dj_dw = compute_gradient(X_tr, y_tr, np.zeros(n), 0.)
    print("dj_db at w = 0, b = 0:", dj_db)
    print("dj_dw at w = 0, b = 0:", dj_dw.tolist())
    dj_db, dj_dw = compute_gradient(X_tr, y_tr, np.array([2., 1.5]), -0.5)
    print("dj_db at w = [2, 1.5], b = -0.5:", dj_db)
    print("dj_dw at w = [2, 1.5], b = -0.5:", dj_dw.tolist())
