"""
Lab 12 helper functions (plays the role of the lab's autils.py).
 - load_data(): the 1000 handwritten digits (500 zeros then 500 ones), 20x20 pixels each
 - sigmoid(): used by the NumPy implementations
 - show_digits(): saves a grid of 64 random digits (optionally with predictions) as a PNG
Keep X.npy and y.npy in the same folder as the scripts.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # save figures to files, no window needed
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))


def load_data():
    """Returns X of shape (1000, 400) and y of shape (1000, 1)."""
    X = np.load(os.path.join(HERE, "X.npy"))
    y = np.load(os.path.join(HERE, "y.npy"))
    return X, y


def sigmoid(z):
    """Sigmoid of a number or of a whole array, element by element."""
    return 1 / (1 + np.exp(-z))


def show_digits(X, y, filename, title=None, preds=None, seed=0):
    """Save an 8x8 grid of random digits. Title above each image = label (and prediction)."""
    rng = np.random.RandomState(seed)
    m = X.shape[0]
    fig, axes = plt.subplots(8, 8, figsize=(8, 8))
    fig.tight_layout(pad=0.1, rect=[0, 0.03, 1, 0.92])
    for ax in axes.flat:
        idx = rng.randint(m)
        ax.imshow(X[idx].reshape((20, 20)).T, cmap="gray")     # .T because the data is stored column-wise
        ax.set_title(f"{y[idx, 0]}" if preds is None else f"{y[idx, 0]},{preds[idx, 0]}", fontsize=9)
        ax.set_axis_off()
    if title:
        fig.suptitle(title, fontsize=16)
    fig.savefig(os.path.join(HERE, filename), dpi=110)
    plt.close(fig)
