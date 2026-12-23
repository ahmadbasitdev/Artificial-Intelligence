"""
Lab 12 - Exercise 2: my_dense, forward propagation written in NumPy with a loop (Section 2.5)
The trained weights come from the TensorFlow model of Exercise 1.
Keep X.npy, y.npy and lab12_task1_tensorflow_model.py in the same folder.
"""
import numpy as np
from lab12_utils import load_data, sigmoid, show_digits


# UNQ_C2
def my_dense(a_in, W, b, g):
    """
    Computes dense layer
    Args:
        a_in (ndarray (n,))  : data, ONE example with n features
        W    (ndarray (n,j)) : weight matrix, n features per unit, j units
        b    (ndarray (j,))  : bias vector, j units
        g                    : activation function (e.g. sigmoid, relu..)
    Returns
        a_out (ndarray (j,)) : j units
    """
    units = W.shape[1]
    a_out = np.zeros(units)

    ### START CODE HERE ###
    for j in range(units):
        z = np.dot(W[:, j], a_in) + b[j]      # z = w.a + b for unit j
        a_out[j] = g(z)                       # apply the activation function
    ### END CODE HERE ###
    return a_out


def my_sequential(x, W1, b1, W2, b2, W3, b3):
    """Forward propagation through the 3 layers for one example x."""
    a1 = my_dense(x, W1, b1, sigmoid)
    a2 = my_dense(a1, W2, b2, sigmoid)
    a3 = my_dense(a2, W3, b3, sigmoid)
    return a3


if __name__ == "__main__":
    # quick check from the lab
    x_tst = 0.1 * np.arange(1, 3, 1).reshape(2,)          # 1 example, 2 features
    W_tst = 0.1 * np.arange(1, 7, 1).reshape(2, 3)        # 2 inputs, 3 units
    b_tst = 0.1 * np.arange(1, 4, 1).reshape(3,)          # 3 biases
    print(my_dense(x_tst, W_tst, b_tst, sigmoid))         # Expected: [0.54735762 0.57932425 0.61063923]

    # train the TensorFlow model (Exercise 1) and copy its weights
    from lab12_task1_tensorflow_model import build_model, train_model
    X, y = load_data()
    model = train_model(build_model(), X, y, epochs=20)
    [layer1, layer2, layer3] = model.layers
    W1, b1 = layer1.get_weights()
    W2, b2 = layer2.get_weights()
    W3, b3 = layer3.get_weights()

    # predictions with our own NumPy network
    for idx, name in [(0, "a zero"), (500, "a one")]:
        p = my_sequential(X[idx], W1, b1, W2, b2, W3, b3)
        yhat = 1 if p[0] >= 0.5 else 0
        print(f"{name}: yhat = {yhat}, label = {y[idx, 0]}")

    # compare with TensorFlow on a random sample of 64 images
    rng = np.random.RandomState(0)
    idxs = rng.randint(0, X.shape[0], 64)
    same = 0
    for i in idxs:
        my_yhat = int(my_sequential(X[i], W1, b1, W2, b2, W3, b3)[0] >= 0.5)
        tf_yhat = int(model.predict(X[i].reshape(1, 400), verbose=0)[0, 0] >= 0.5)
        same += (my_yhat == tf_yhat)
    print(f"NumPy and TensorFlow agree on {same} of 64 sampled images")

    # accuracy of the NumPy network on all 1000 images
    Yhat = np.array([[int(my_sequential(X[i], W1, b1, W2, b2, W3, b3)[0] >= 0.5)] for i in range(X.shape[0])])
    print("NumPy (loop) training accuracy: %.2f%%" % (np.mean(Yhat == y) * 100))
    show_digits(X, y, "lab12_numpy_predictions.png", "Label, yhat (NumPy)", preds=Yhat)
