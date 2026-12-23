"""
Lab 12 - Exercise 1: TensorFlow / Keras model (Sections 2.2 - 2.4)
Neural network that recognises handwritten digits 0 and 1 (20x20 pixel images).

Architecture:  400 inputs -> Dense(25, sigmoid) -> Dense(15, sigmoid) -> Dense(1, sigmoid)
Keep X.npy and y.npy (the lab data) in the same folder as this file.
"""
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"           # hide TensorFlow's info messages
import logging
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from lab12_utils import load_data, show_digits

logging.getLogger("tensorflow").setLevel(logging.ERROR)
tf.autograph.set_verbosity(0)


# UNQ_C1
def build_model():
    """Three dense layers with sigmoid activations (Exercise 1)."""
    tf.keras.utils.set_random_seed(1234)           # same random start every run
    model = Sequential(
        [
            tf.keras.Input(shape=(400,)),          # 400 pixel values per image
            ### START CODE HERE ###
            Dense(25, activation='sigmoid', name='layer1'),
            Dense(15, activation='sigmoid', name='layer2'),
            Dense(1, activation='sigmoid', name='layer3')
            ### END CODE HERE ###
        ], name="my_model"
    )
    return model


def train_model(model, X, y, epochs=20):
    """Binary cross-entropy loss + Adam optimizer (a smarter gradient descent)."""
    tf.keras.utils.set_random_seed(1234)           # same shuffling every run
    model.compile(
        loss=tf.keras.losses.BinaryCrossentropy(),
        optimizer=tf.keras.optimizers.Adam(0.001),
    )
    model.fit(X, y, epochs=epochs, verbose=2)
    return model


if __name__ == "__main__":
    # ---------------------------------------------------------------- 2.2 dataset
    X, y = load_data()
    print("The first element of y is:", y[0, 0])             # 0
    print("The last element of y is:", y[-1, 0])             # 1
    print("The shape of X is:", X.shape)                     # (1000, 400)
    print("The shape of y is:", y.shape)                     # (1000, 1)
    show_digits(X, y, "lab12_digits_sample.png", "Random training digits (label above image)")

    # ---------------------------------------------------------------- 2.4 model
    model = build_model()
    model.summary()                                          # 10025 + 390 + 16 = 10,431 parameters

    print("L1 params =", 400 * 25 + 25, ", L2 params =", 25 * 15 + 15, ", L3 params =", 15 * 1 + 1)

    [layer1, layer2, layer3] = model.layers
    W1, b1 = layer1.get_weights()
    W2, b2 = layer2.get_weights()
    W3, b3 = layer3.get_weights()
    print(f"W1 shape = {W1.shape}, b1 shape = {b1.shape}")  # (400, 25) (25,)
    print(f"W2 shape = {W2.shape}, b2 shape = {b2.shape}")  # (25, 15) (15,)
    print(f"W3 shape = {W3.shape}, b3 shape = {b3.shape}")  # (15, 1)  (1,)

    # ---------------------------------------------------------------- training
    train_model(model, X, y, epochs=20)

    prediction = model.predict(X[0].reshape(1, 400), verbose=0)       # a zero
    print(f" predicting a zero: {prediction}")
    prediction = model.predict(X[500].reshape(1, 400), verbose=0)     # a one
    print(f" predicting a one:  {prediction}")
    yhat = 1 if prediction >= 0.5 else 0                              # threshold at 0.5
    print(f"prediction after threshold: {yhat}")

    # ---------------------------------------------------------------- accuracy
    probs = model.predict(X, verbose=0)
    Yhat = (probs >= 0.5).astype(int)
    print("Training accuracy: %.2f%%" % (np.mean(Yhat == y) * 100))
    print("Misclassified images:", int(np.sum(Yhat != y)))
    show_digits(X, y, "lab12_tf_predictions.png", "Label, yhat (TensorFlow)", preds=Yhat)
    print("Saved: lab12_digits_sample.png, lab12_tf_predictions.png")
