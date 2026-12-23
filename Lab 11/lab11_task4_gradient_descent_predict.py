"""
Lab 11 - Sections 2.6 - 2.8: gradient descent, decision boundary, predict (Exercise 4)
  Dataset 1: lab data   ex2data1.txt   (exam scores -> admitted?)
  Dataset 2: Kaggle     Social_Network_Ads.csv  (age, salary -> purchased?)
Plots are saved as PNG files next to this script.
"""
import math
import numpy as np
from lab11_utils import load_data, prepare_kaggle, plot_decision_boundary
from lab11_task1_sigmoid import sigmoid
from lab11_task2_compute_cost import compute_cost
from lab11_task3_compute_gradient import compute_gradient


def gradient_descent(X, y, w_in, b_in, cost_function, gradient_function,
                     alpha, num_iters, lambda_):
    """
    Batch gradient descent:  w := w - alpha*dJ/dw ,  b := b - alpha*dJ/db
    lambda_ is the regularization constant (use 0 for no regularization).
    Returns w, b, J_history, w_history
    """
    J_history, w_history = [], []

    for i in range(num_iters):
        dj_db, dj_dw = gradient_function(X, y, w_in, b_in, lambda_)   # 1. slopes
        w_in = w_in - alpha * dj_dw                                    # 2. update w
        b_in = b_in - alpha * dj_db                                    # 3. update b

        if i < 100000:
            J_history.append(cost_function(X, y, w_in, b_in, lambda_))  # 4. record cost
        if i % math.ceil(num_iters / 10) == 0 or i == (num_iters - 1):
            w_history.append(w_in)
            print(f"Iteration {i:4}: Cost {float(J_history[-1]):8.2f} ")

    return w_in, b_in, J_history, w_history


# UNQ_C4
def predict(X, w, b):
    """
    Predict whether the label is 0 or 1 using learned logistic regression parameters
    Args:
        X : (ndarray Shape (m,n)) data, m examples by n features
        w : (ndarray Shape (n,))  parameters of the model
        b : (scalar)              bias parameter of the model
    Returns:
        p : (ndarray (m,)) predictions (0 or 1) using a threshold at 0.5
    """
    m, n = X.shape
    p = np.zeros(m)

    ### START CODE HERE ###
    z = np.dot(X, w) + b              # z for every example
    f = sigmoid(z)                    # probability of class 1
    p = np.where(f >= 0.5, 1, 0)      # threshold at 0.5
    ### END CODE HERE ###

    return p


if __name__ == "__main__":
    # tiny test from the lab
    np.random.seed(1)
    tmp_w = np.random.randn(2)
    tmp_b = 0.3
    tmp_X = np.random.randn(4, 2) - 0.5
    print("Output of predict:", predict(tmp_X, tmp_w, tmp_b))          # Expected: [0 1 1 1]

    # ------------------------------------------------------------------
    print("\n" + "=" * 60)
    print("DATASET 1: Lab data (exam scores)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data1.txt")

    np.random.seed(1)
    initial_w = 0.01 * (np.random.rand(2) - 0.5)
    initial_b = -8
    iterations = 10000
    alpha = 0.001
    w, b, J_history, _ = gradient_descent(X_train, y_train, initial_w, initial_b,
                                          compute_cost, compute_gradient, alpha, iterations, 0)
    print("w, b found by gradient descent:", w, b)                      # final cost about 0.30

    p = predict(X_train, w, b)
    print('Train Accuracy: %f' % (np.mean(p == y_train) * 100))         # Expected: about 92

    plot_decision_boundary(w, b, X_train, y_train, "lab11_boundary_exam.png",
                           "Exam 1 score", "Exam 2 score", "Admitted", "Not admitted",
                           "Lab data: admission decision boundary")

    # ------------------------------------------------------------------
    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()

    # Features are scaled to [-1, 1], so a larger learning rate is safe here.
    w, b, J_history, _ = gradient_descent(X_tr, y_tr, np.zeros(2), 0.,
                                          compute_cost, compute_gradient, 0.1, 5000, 0)
    print("w, b found by gradient descent:", w, b)
    print('Train Accuracy: %.2f' % (np.mean(predict(X_tr, w, b) == y_tr) * 100))
    print('Test  Accuracy: %.2f' % (np.mean(predict(X_te, w, b) == y_te) * 100))

    plot_decision_boundary(w, b, X_tr, y_tr, "lab11_boundary_ads.png",
                           "Age (scaled)", "Estimated salary (scaled)", "Purchased", "Not purchased",
                           "Kaggle data: purchase decision boundary")
    print("\nSaved: lab11_boundary_exam.png, lab11_boundary_ads.png")
