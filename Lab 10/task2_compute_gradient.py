"""
Lab 10 - Exercise 2: compute_gradient   (runs on BOTH datasets)
  Dataset 1: the lab's restaurant data   (ex1data1.txt)
  Dataset 2: the Kaggle linear-regression data (train.csv / test.csv)

dJ/dw = 1/m * sum (f_wb(x_i) - y_i) * x_i
dJ/db = 1/m * sum (f_wb(x_i) - y_i)
Keep ex1data1.txt, train.csv and test.csv in the same folder as this file.
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- data loading
def load_lab_data():
    data = np.loadtxt(os.path.join(HERE, "ex1data1.txt"), delimiter=",")
    return data[:, 0], data[:, 1]


def clean_xy(x, y):
    """Remove rows with missing values and extreme x outliers (IQR rule)."""
    keep = ~(np.isnan(x) | np.isnan(y))
    x, y = x[keep], y[keep]
    q1, q3 = np.percentile(x, [25, 75])
    iqr = q3 - q1
    keep = (x >= q1 - 1.5 * iqr) & (x <= q3 + 1.5 * iqr)
    return x[keep], y[keep]


def load_kaggle_data():
    import pandas as pd
    tr = pd.read_csv(os.path.join(HERE, "train.csv"))
    te = pd.read_csv(os.path.join(HERE, "test.csv"))
    n_before = len(tr)
    x_tr, y_tr = clean_xy(tr["x"].to_numpy(float), tr["y"].to_numpy(float))
    x_te, y_te = clean_xy(te["x"].to_numpy(float), te["y"].to_numpy(float))
    print(f"[Kaggle] train rows: {n_before} -> {len(x_tr)} after removing "
          f"missing values / outliers; test rows: {len(x_te)}")
    return x_tr, y_tr, x_te, y_te


# UNQ_C2
def compute_gradient(x, y, w, b):
    """
    Computes the gradient for linear regression.

    Args:
        x (ndarray): Shape (m,) input feature
        y (ndarray): Shape (m,) actual target values
        w, b (scalar): model parameters
    Returns:
        dj_dw (scalar): gradient of the cost w.r.t. w
        dj_db (scalar): gradient of the cost w.r.t. b
    """
    m = x.shape[0]
    dj_dw = 0
    dj_db = 0

    ### START CODE HERE ###
    for i in range(m):
        f_wb = w * x[i] + b                 # prediction for example i
        err = f_wb - y[i]                   # error for example i
        dj_db += err                        # dJ/db contribution
        dj_dw += err * x[i]                 # dJ/dw contribution
    dj_dw = dj_dw / m
    dj_db = dj_db / m

    # Vectorised equivalent:
    # yp = np.dot(x, w) + b
    # dj_db = np.sum(yp - y) / m
    # dj_dw = np.sum((yp - y) * x) / m
    ### END CODE HERE ###
    return dj_dw, dj_db


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (restaurant profit vs. population)")
    print("=" * 60)
    x_lab, y_lab = load_lab_data()
    dj_dw, dj_db = compute_gradient(x_lab, y_lab, 0, 0)
    print("Gradient at w=0, b=0:     ", dj_dw, dj_db)
    # Expected: -65.32884975  -5.83913505154639
    dj_dw, dj_db = compute_gradient(x_lab, y_lab, 0.2, 0.2)
    print("Gradient at w=0.2, b=0.2: ", dj_dw, dj_db)
    # Expected: -47.41610118  -4.007175051546391

    print()
    print("=" * 60)
    print("DATASET 2: Kaggle data (train.csv / test.csv)")
    print("=" * 60)
    x_tr, y_tr, x_te, y_te = load_kaggle_data()
    dj_dw, dj_db = compute_gradient(x_tr, y_tr, 0, 0)
    print("Gradient at w=0, b=0:     ", dj_dw, dj_db)
    dj_dw, dj_db = compute_gradient(x_tr, y_tr, 0.2, 0.2)
    print("Gradient at w=0.2, b=0.2: ", dj_dw, dj_db)
    print("Both gradients are negative: increasing w and b lowers the cost.")
