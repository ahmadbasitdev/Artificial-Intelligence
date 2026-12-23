"""
Lab 11 helper functions (plays the role of the lab's utils.py).
 - loading the 3 datasets:  ex2data1.txt, ex2data2.txt (lab)  and  Social_Network_Ads.csv (Kaggle)
 - train/test split and feature scaling for the Kaggle data
 - map_feature (degree-6 polynomial features -> 27 features)
 - plotting helpers (saved as PNG files next to the scripts)
Nothing graded lives here. Keep all data files in the same folder.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # save figures to files, no window needed
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------------ loading
def load_data(filename):
    """Lab data files: last column is the label y, the others are features."""
    data = np.loadtxt(os.path.join(HERE, filename), delimiter=",")
    return data[:, :-1], data[:, -1]


def load_ads():
    """Kaggle 'Social Network Ads': X = [Age, EstimatedSalary], y = Purchased."""
    import pandas as pd
    df = pd.read_csv(os.path.join(HERE, "Social_Network_Ads.csv"))
    X = df[["Age", "EstimatedSalary"]].to_numpy(float)
    y = df["Purchased"].to_numpy(float)
    return X, y


def prepare_kaggle(test_size=0.2, seed=1):
    """
    Split into train/test (80/20, shuffled with a fixed seed) and scale both
    features to the range [-1, 1] using the TRAIN minimum/maximum only.
    Returns X_train, y_train, X_test, y_test (all scaled / ready to use).
    """
    X, y = load_ads()
    rng = np.random.RandomState(seed)
    idx = rng.permutation(len(y))
    n_test = int(len(y) * test_size)
    te, tr = idx[:n_test], idx[n_test:]
    X_tr, X_te, y_tr, y_te = X[tr], X[te], y[tr], y[te]

    lo, hi = X_tr.min(axis=0), X_tr.max(axis=0)
    scale = lambda A: 2 * (A - lo) / (hi - lo) - 1
    return scale(X_tr), y_tr, scale(X_te), y_te


# ------------------------------------------------------------ feature mapping
def map_feature(X1, X2):
    """
    Maps two features to all polynomial terms up to degree 6:
    x1, x2, x1^2, x1*x2, x2^2, ... , x2^6   -> 27 features
    """
    X1 = np.atleast_1d(X1)
    X2 = np.atleast_1d(X2)
    degree = 6
    out = []
    for i in range(1, degree + 1):
        for j in range(i + 1):
            out.append((X1 ** (i - j)) * (X2 ** j))
    return np.stack(out, axis=1)


# ------------------------------------------------------------------ plotting
def plot_data(X, y, pos_label="y=1", neg_label="y=0"):
    plt.plot(X[y == 1, 0], X[y == 1, 1], "k+", label=pos_label)
    plt.plot(X[y == 0, 0], X[y == 0, 1], "yo", label=neg_label)


def plot_decision_boundary(w, b, X, y, filename, xlabel="Feature 1", ylabel="Feature 2",
                           pos_label="y=1", neg_label="y=0", title=None):
    """Straight line for 2 features, contour for mapped (27) features. Saves a PNG."""
    plt.figure()
    plot_data(X[:, :2], y, pos_label, neg_label)
    if X.shape[1] <= 2:
        x1 = np.array([X[:, 0].min() - 0.05 * np.ptp(X[:, 0]), X[:, 0].max() + 0.05 * np.ptp(X[:, 0])])
        x2 = -(w[0] * x1 + b) / w[1]
        plt.plot(x1, x2, "b-")
    else:
        u = np.linspace(X[:, 0].min() - 0.2, X[:, 0].max() + 0.2, 100)
        v = np.linspace(X[:, 1].min() - 0.2, X[:, 1].max() + 0.2, 100)
        U, V = np.meshgrid(u, v)                       # grid of (x1, x2) points
        z = np.dot(map_feature(U.ravel(), V.ravel()), w) + b
        z = z.reshape(U.shape)
        plt.contour(U, V, z, levels=[0], colors="g")
    plt.xlabel(xlabel); plt.ylabel(ylabel)
    if title: plt.title(title)
    plt.legend(loc="upper right")
    plt.savefig(os.path.join(HERE, filename), dpi=150)
    plt.close()
