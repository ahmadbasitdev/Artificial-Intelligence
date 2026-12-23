"""
Lab 11 - Exercise 2: compute_cost   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data1.txt
  Dataset 2: Kaggle     Social_Network_Ads.csv

J(w,b) = 1/m * sum [ -y*log(f) - (1-y)*log(1-f) ],   f = sigmoid(w.x + b)
"""
import numpy as np
from lab11_utils import load_data, prepare_kaggle
from lab11_task1_sigmoid import sigmoid


# UNQ_C2
def compute_cost(X, y, w, b, *argv):
    """
    Computes the cost over all examples
    Args:
        X : (ndarray Shape (m,n)) data, m examples by n features
        y : (ndarray Shape (m,))  target value (0 or 1)
        w : (ndarray Shape (n,))  parameters of the model
        b : (scalar)              bias parameter of the model
        *argv : unused, for compatibility with the regularized version
    Returns:
        total_cost : (scalar) cost
    """
    m, n = X.shape

    ### START CODE HERE ###
    z = np.dot(X, w) + b                                 # z for every example
    f = sigmoid(z)                                       # predicted probability
    loss = -y * np.log(f) - (1 - y) * np.log(1 - f)      # log-loss of each example
    total_cost = np.sum(loss) / m                        # average
    ### END CODE HERE ###

    return total_cost


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET 1: Lab data (exam scores)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data1.txt")
    m, n = X_train.shape
    print(f"m = {m} examples, n = {n} features")
    cost = compute_cost(X_train, y_train, np.zeros(n), 0.)
    print('Cost at initial w and b (zeros): {:.3f}'.format(cost))          # Expected: 0.693
    cost = compute_cost(X_train, y_train, np.array([0.2, 0.2]), -24.)
    print('Cost at test w and b (non-zeros): {:.3f}'.format(cost))         # Expected: 0.218

    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    m, n = X_tr.shape
    print(f"m = {m} train examples, n = {n} features")
    print('Cost at w = 0, b = 0        : {:.3f}'.format(compute_cost(X_tr, y_tr, np.zeros(n), 0.)))
    print('Cost at w = [2, 1.5], b = -0.5: {:.3f}'.format(compute_cost(X_tr, y_tr, np.array([2., 1.5]), -0.5)))
    print("(0.693 = ln 2 = the cost of always guessing 50/50. Lower is better.)")
