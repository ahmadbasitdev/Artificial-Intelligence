"""
Lab 10 - Exercise 1: compute_cost   (runs on BOTH datasets)
  Dataset 1: the lab's restaurant data   (ex1data1.txt)
  Dataset 2: the Kaggle linear-regression data (train.csv / test.csv)

J(w,b) = 1/(2m) * sum_{i=0}^{m-1} (f_wb(x_i) - y_i)^2,   f_wb(x) = w*x + b
Keep ex1data1.txt, train.csv and test.csv in the same folder as this file.
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- data loading
def load_lab_data():
    """Lab dataset: population (10,000s) -> profit ($10,000s), 97 cities."""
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
    """Kaggle dataset: returns cleaned (x_train, y_train, x_test, y_test)."""
    import pandas as pd
    tr = pd.read_csv(os.path.join(HERE, "train.csv"))
    te = pd.read_csv(os.path.join(HERE, "test.csv"))
    n_before = len(tr)
    x_tr, y_tr = clean_xy(tr["x"].to_numpy(float), tr["y"].to_numpy(float))
    x_te, y_te = clean_xy(te["x"].to_numpy(float), te["y"].to_numpy(float))
    print(f"[Kaggle] train rows: {n_before} -> {len(x_tr)} after removing "
          f"missing values / outliers; test rows: {len(x_te)}")
    return x_tr, y_tr, x_te, y_te


# UNQ_C1
def compute_cost(x, y, w, b):
    """
    Computes the cost function for linear regression.

    Args:
        x (ndarray): Shape (m,) input feature
        y (ndarray): Shape (m,) actual target values
        w, b (scalar): model parameters
    Returns:
        total_cost (float)
    """
    m = x.shape[0]
    total_cost = 0

    ### START CODE HERE ###
    for i in range(m):
        f_wb = w * x[i] + b                 # prediction for example i
        total_cost += (f_wb - y[i]) ** 2    # squared error for example i
    total_cost = total_cost / (2 * m)

    # Vectorised equivalent:
    # total_cost = (1 / (2 * m)) * np.sum((np.dot(x, w) + b - y) ** 2)
    ### END CODE HERE ###
    return total_cost


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (restaurant profit vs. population)")
    print("=" * 60)
    x_lab, y_lab = load_lab_data()
    print("Shape of x_train:", x_lab.shape, "| shape of y_train:", y_lab.shape)
    cost = compute_cost(x_lab, y_lab, 2, 1)
    print(type(cost))
    print(f"Cost at initial w=2, b=1: {cost:.3f}")        # Expected: 75.203

    print()
    print("=" * 60)
    print("DATASET 2: Kaggle data (train.csv / test.csv)")
    print("=" * 60)
    x_tr, y_tr, x_te, y_te = load_kaggle_data()
    print("Shape of x_train:", x_tr.shape, "| shape of y_train:", y_tr.shape)
    print(f"Cost on TRAIN at w=2, b=1:  {compute_cost(x_tr, y_tr, 2, 1):.3f}")
    print(f"Cost on TRAIN at w=1, b=0:  {compute_cost(x_tr, y_tr, 1, 0):.3f}"
          "   (y is almost equal to x, so this is already small)")
    print(f"Cost on TEST  at w=2, b=1:  {compute_cost(x_te, y_te, 2, 1):.3f}")
