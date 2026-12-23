"""
Lab 12 - Exercise 3: my_dense_v, vectorized forward propagation (Section 2.6, optional)
plus a short NumPy broadcasting demo (Section 2.8).
Computes ALL units for ALL examples with one matrix multiplication.
Keep X.npy, y.npy and lab12_task1_tensorflow_model.py in the same folder.
"""
import time
import numpy as np
from lab12_utils import load_data, sigmoid, show_digits


# UNQ_C3
def my_dense_v(A_in, W, b, g):
    """
    Computes dense layer
    Args:
        A_in (ndarray (m,n)) : data, m examples, n features each
        W    (ndarray (n,j)) : weight matrix, n features per unit, j units
        b    (ndarray (1,j)) : bias vector, j units
        g                    : activation function (e.g. sigmoid, relu..)
    Returns
        A_out (ndarray (m,j)) : m examples, j units
    """
    ### START CODE HERE ###
    Z = np.matmul(A_in, W) + b        # (m,n) x (n,j) = (m,j); b is broadcast to every row
    A_out = g(Z)
    ### END CODE HERE ###
    return A_out


def my_sequential_v(X, W1, b1, W2, b2, W3, b3):
    A1 = my_dense_v(X, W1, b1, sigmoid)
    A2 = my_dense_v(A1, W2, b2, sigmoid)
    A3 = my_dense_v(A2, W3, b3, sigmoid)
    return A3


if __name__ == "__main__":
    # quick check from the lab
    X_tst = 0.1 * np.arange(1, 9, 1).reshape(4, 2)        # 4 examples, 2 features
    W_tst = 0.1 * np.arange(1, 7, 1).reshape(2, 3)        # 2 inputs, 3 units
    b_tst = 0.1 * np.arange(1, 4, 1).reshape(1, 3)        # (1,3) biases
    print(my_dense_v(X_tst, W_tst, b_tst, sigmoid))
    # Expected: [[0.54735762 0.57932425 0.61063923]
    #            [0.57199613 0.61301418 0.65248946]
    #            [0.5962827  0.64565631 0.6921095 ]
    #            [0.62010643 0.67699586 0.72908792]]

    # train the TensorFlow model (Exercise 1) and copy its weights
    from lab12_task1_tensorflow_model import build_model, train_model
    X, y = load_data()
    model = train_model(build_model(), X, y, epochs=20)
    [layer1, layer2, layer3] = model.layers
    W1, b1 = layer1.get_weights()
    W2, b2 = layer2.get_weights()
    W3, b3 = layer3.get_weights()

    # predict ALL 1000 examples at once
    t0 = time.time()
    Prediction = my_sequential_v(X, W1, b1, W2, b2, W3, b3)
    t_vec = time.time() - t0
    print("Prediction shape:", Prediction.shape)                        # (1000, 1)
    Yhat = (Prediction >= 0.5).astype(int)
    print("predict a zero:", Yhat[0], " predict a one:", Yhat[500])
    print("Vectorized training accuracy: %.2f%%" % (np.mean(Yhat == y) * 100))

    # same numbers as TensorFlow?
    tf_prob = model.predict(X, verbose=0)
    print("Largest difference from TensorFlow's probabilities:", float(np.max(np.abs(tf_prob - Prediction))))

    # speed: loop version vs vectorized version
    from lab12_task2_my_dense import my_sequential
    t0 = time.time()
    _ = [my_sequential(X[i], W1, b1, W2, b2, W3, b3) for i in range(X.shape[0])]
    t_loop = time.time() - t0
    print(f"Time for 1000 images: loop = {t_loop:.3f} s, vectorized = {t_vec:.5f} s")

    # misclassified images
    errors = np.where(y != Yhat)
    print("Number of misclassified images:", len(errors[0]))
    show_digits(X, y, "lab12_vectorized_predictions.png", "Label, Yhat (vectorized NumPy)", preds=Yhat)

    # ---------------------------------------------------------------- 2.8 broadcasting demo
    print("\nBroadcasting demo:")
    A = np.array([[1, 2, 3], [4, 5, 6]])                  # shape (2, 3)
    b_row = np.array([[10, 20, 30]])                      # shape (1, 3)
    print("A + b_row =\n", A + b_row)                     # b_row is added to EVERY row of A
    print("This is exactly what `np.matmul(A_in, W) + b` does with the bias vector.")
