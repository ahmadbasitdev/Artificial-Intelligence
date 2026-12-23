"""
Lab 11 - Exercise 1: sigmoid   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data1.txt  (exam scores -> admitted?)
  Dataset 2: Kaggle     Social_Network_Ads.csv  (age, salary -> purchased?)

sigmoid(z) = 1 / (1 + e^(-z))     squashes any number into the range (0, 1)
"""
import numpy as np
import matplotlib.pyplot as plt
from lab11_utils import load_data, prepare_kaggle, HERE
import os


# UNQ_C1
def sigmoid(z):
    """
    Compute the sigmoid of z
    Args:
        z (ndarray): A scalar, numpy array of any size.
    Returns:
        g (ndarray): sigmoid(z), with the same shape as z
    """
    ### START CODE HERE ###
    g = 1 / (1 + np.exp(-z))
    ### END CODE HERE ###
    return g


if __name__ == "__main__":
    print("sigmoid(0) =", sigmoid(0))                                  # Expected: 0.5
    print("sigmoid([-1, 0, 1, 2]) =", sigmoid(np.array([-1, 0, 1, 2])))
    # Expected: [0.26894142 0.5 0.73105858 0.88079708]
    print("sigmoid(100) =", sigmoid(100), "  sigmoid(-100) =", sigmoid(-100))

    print("\n" + "=" * 60)
    print("DATASET 1: Lab data (exam scores)")
    print("=" * 60)
    X_lab, y_lab = load_data("ex2data1.txt")
    w, b = np.array([0.2, 0.2]), -24.0
    z = np.dot(X_lab[:5], w) + b                 # z = w.x + b for the first 5 students
    print("z for first 5 students      :", np.round(z, 2))
    print("probability of admission    :", np.round(sigmoid(z), 3))

    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    w, b = np.array([2.0, 1.5]), -0.5
    z = np.dot(X_tr[:5], w) + b                  # first 5 customers
    print("z for first 5 customers     :", np.round(z, 2))
    print("probability of purchase     :", np.round(sigmoid(z), 3))

    # picture of the S-shaped curve
    zz = np.linspace(-10, 10, 200)
    plt.plot(zz, sigmoid(zz), c="b")
    plt.axhline(0.5, ls="--", c="gray"); plt.axvline(0, ls="--", c="gray")
    plt.title("Sigmoid function"); plt.xlabel("z"); plt.ylabel("sigmoid(z)")
    plt.savefig(os.path.join(HERE, "sigmoid_curve.png"), dpi=150)
    print("\nSaved: sigmoid_curve.png")
