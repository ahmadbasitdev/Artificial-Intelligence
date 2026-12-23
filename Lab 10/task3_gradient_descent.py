"""
Lab 10 - Section 2.6: Batch gradient descent   (runs on BOTH datasets)
  Dataset 1: the lab's restaurant data   (ex1data1.txt)
  Dataset 2: the Kaggle linear-regression data (train.csv / test.csv)

Keep ex1data1.txt, train.csv and test.csv in the same folder as this file.
Plots are saved next to the script as PNG files.
"""
import copy
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # save plots to files (no window needed)
import matplotlib.pyplot as plt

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


# ------------------------------------------------------------ lab functions
def compute_cost(x, y, w, b):
    m = x.shape[0]
    return (1 / (2 * m)) * np.sum((np.dot(x, w) + b - y) ** 2)


def compute_gradient(x, y, w, b):
    m = x.shape[0]
    yp = np.dot(x, w) + b
    dj_db = (1 / m) * np.sum(yp - y)
    dj_dw = (1 / m) * np.sum((yp - y) * x)
    return dj_dw, dj_db


def gradient_descent(x, y, w_in, b_in, cost_function, gradient_function,
                     alpha, num_iters):
    """Batch gradient descent: w := w - alpha*dJ/dw ; b := b - alpha*dJ/db"""
    J_history, w_history = [], []
    w = copy.deepcopy(w_in)
    b = b_in

    for i in range(num_iters):
        dj_dw, dj_db = gradient_function(x, y, w, b)
        w = w - alpha * dj_dw              # simultaneous update
        b = b - alpha * dj_db

        if i < 100000:
            J_history.append(cost_function(x, y, w, b))
        if i % math.ceil(num_iters / 10) == 0:
            w_history.append(w)
            print(f"Iteration {i:4}: Cost {float(J_history[-1]):8.2f} ")

    return w, b, J_history, w_history


def evaluate(x, y, w, b):
    """Cost J, RMSE and R^2 of the line w*x+b on the data (x, y)."""
    pred = w * x + b
    ss_res = np.sum((y - pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return compute_cost(x, y, w, b), math.sqrt(ss_res / len(x)), 1 - ss_res / ss_tot


def save_plots(tag, title, xlabel, ylabel, x, y, w, b, J_hist, x_test=None, y_test=None):
    plt.figure()
    xs = np.array([x.min(), x.max()])
    plt.scatter(x, y, marker="x", c="r", s=14, label="train data")
    if x_test is not None:
        plt.scatter(x_test, y_test, marker="o", c="g", s=10, alpha=0.5, label="test data")
    plt.plot(xs, w * xs + b, c="b", label="fitted line")
    plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel); plt.legend()
    plt.savefig(os.path.join(HERE, f"linear_fit_{tag}.png"), dpi=150); plt.close()

    plt.figure()
    plt.plot(J_hist)
    plt.title(f"Cost J(w,b) vs. iteration ({tag})")
    plt.xlabel("Iteration"); plt.ylabel("Cost")
    plt.savefig(os.path.join(HERE, f"cost_history_{tag}.png"), dpi=150); plt.close()


# =============================================================================
if __name__ == "__main__":
    # ------------------------------------------------------------------
    print("=" * 60)
    print("DATASET 1: Lab data (restaurant profit vs. population)")
    print("=" * 60)
    x_train, y_train = load_lab_data()

    w, b, J_hist, _ = gradient_descent(x_train, y_train, 0.0, 0.0,
                                       compute_cost, compute_gradient,
                                       alpha=0.01, num_iters=1500)
    print("w,b found by gradient descent:", w, b)
    # Expected: 1.16636235  -3.63029143940436

    predicted = np.zeros(x_train.shape[0])
    for i in range(x_train.shape[0]):
        predicted[i] = w * x_train[i] + b

    J, rmse, r2 = evaluate(x_train, y_train, w, b)
    print(f"Final cost = {J:.3f}, RMSE = {rmse:.3f}, R^2 = {r2:.3f}")

    print("For population = 35,000, we predict a profit of $%.2f" % ((3.5 * w + b) * 10000))
    print("For population = 70,000, we predict a profit of $%.2f" % ((7.0 * w + b) * 10000))
    # Expected: $4519.77 and $45342.45

    save_plots("lab", "Profits vs. Population per city",
               "Population of City in 10,000s", "Profit in $10,000",
               x_train, y_train, w, b, J_hist)

    # ------------------------------------------------------------------
    print()
    print("=" * 60)
    print("DATASET 2: Kaggle data (train.csv / test.csv)")
    print("=" * 60)
    x_tr, y_tr, x_te, y_te = load_kaggle_data()

    # Feature scaling (z-score). x goes up to 100, so with alpha = 0.01 on the
    # raw x the steps overshoot and the cost explodes. Scaling lets us use a
    # large, safe learning rate.
    mu, sigma = x_tr.mean(), x_tr.std()
    x_scaled = (x_tr - mu) / sigma

    w_s, b_s, J_hist_k, _ = gradient_descent(x_scaled, y_tr, 0.0, 0.0,
                                             compute_cost, compute_gradient,
                                             alpha=0.1, num_iters=1000)
    # Convert the parameters back to the ORIGINAL x units: y = w*x + b
    w_k = w_s / sigma
    b_k = b_s - w_s * mu / sigma
    print(f"w,b found by gradient descent: {w_k:.5f} {b_k:.5f}")

    # Sanity check against the exact least-squares answer
    w_exact, b_exact = np.polyfit(x_tr, y_tr, 1)
    print(f"Exact least-squares solution : {w_exact:.5f} {b_exact:.5f}  (should match)")

    J, rmse, r2 = evaluate(x_tr, y_tr, w_k, b_k)
    print(f"TRAIN: cost = {J:.3f}, RMSE = {rmse:.3f}, R^2 = {r2:.4f}")
    J, rmse, r2 = evaluate(x_te, y_te, w_k, b_k)
    print(f"TEST : cost = {J:.3f}, RMSE = {rmse:.3f}, R^2 = {r2:.4f}")

    for xv in (25, 50, 75):
        print(f"For x = {xv}, we predict y = {w_k * xv + b_k:.2f}")

    save_plots("kaggle", "Kaggle data: y vs. x", "x", "y",
               x_tr, y_tr, w_k, b_k, J_hist_k, x_te, y_te)
    print("\nSaved: linear_fit_lab.png, cost_history_lab.png, "
          "linear_fit_kaggle.png, cost_history_kaggle.png")
