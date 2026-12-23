"""
Lab 11 - Sections 3.3 - 3.8: feature mapping, training the regularized model,
decision boundary and accuracy   (runs on BOTH datasets)
  Dataset 1: lab data   ex2data2.txt  (microchip tests -> accepted?)
  Dataset 2: Kaggle     Social_Network_Ads.csv  (age, salary -> purchased?)
Plots are saved as PNG files next to this script.
"""
import numpy as np
from lab11_utils import load_data, prepare_kaggle, map_feature, plot_decision_boundary
from lab11_task4_gradient_descent_predict import gradient_descent, predict
from lab11_task5_compute_cost_reg import compute_cost_reg
from lab11_task6_compute_gradient_reg import compute_gradient_reg


def accuracy(X, y, w, b):
    return np.mean(predict(X, w, b) == y) * 100


if __name__ == "__main__":
    # ------------------------------------------------------------------
    print("=" * 60)
    print("DATASET 1: Lab data (microchip quality assurance)")
    print("=" * 60)
    X_train, y_train = load_data("ex2data2.txt")
    X_mapped = map_feature(X_train[:, 0], X_train[:, 1])
    print("Original shape of data:", X_train.shape)
    print("Shape after feature mapping:", X_mapped.shape)

    np.random.seed(1)
    initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
    initial_b = 1.
    lambda_ = 0.01
    iterations = 10000
    alpha = 0.01
    w, b, J_history, _ = gradient_descent(X_mapped, y_train, initial_w, initial_b,
                                          compute_cost_reg, compute_gradient_reg,
                                          alpha, iterations, lambda_)
    print('Train Accuracy: %f' % accuracy(X_mapped, y_train, w, b))     # Expected: about 80 (82.2)

    plot_decision_boundary(w, b, X_mapped, y_train, "lab11_boundary_microchip.png",
                           "Microchip Test 1", "Microchip Test 2", "Accepted", "Rejected",
                           "Lab data: regularized decision boundary")

    # ------------------------------------------------------------------
    print("\n" + "=" * 60)
    print("DATASET 2: Kaggle data (Social Network Ads, scaled + mapped)")
    print("=" * 60)
    X_tr, y_tr, X_te, y_te = prepare_kaggle()
    Xm_tr = map_feature(X_tr[:, 0], X_tr[:, 1])
    Xm_te = map_feature(X_te[:, 0], X_te[:, 1])
    print("Shape after feature mapping:", Xm_tr.shape)

    # Try several lambda values to see the effect of regularization
    print("\n lambda | train accuracy | test accuracy")
    best = None
    for lam in (0, 0.01, 0.1, 1):
        np.random.seed(1)
        w0 = np.random.rand(Xm_tr.shape[1]) - 0.5
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):          # hide the iteration prints
            w_k, b_k, _, _ = gradient_descent(Xm_tr, y_tr, w0, 1., compute_cost_reg,
                                              compute_gradient_reg, 0.1, 5000, lam)
        tr_acc, te_acc = accuracy(Xm_tr, y_tr, w_k, b_k), accuracy(Xm_te, y_te, w_k, b_k)
        print(f" {lam:<6} | {tr_acc:13.2f}% | {te_acc:12.2f}%")
        if best is None or te_acc > best[0]:
            best = (te_acc, lam, w_k, b_k)

    _, lam, w_k, b_k = best
    print(f"\nBest lambda on the test set: {lam}")
    plot_decision_boundary(w_k, b_k, Xm_tr, y_tr, "lab11_boundary_ads_reg.png",
                           "Age (scaled)", "Estimated salary (scaled)", "Purchased", "Not purchased",
                           f"Kaggle data: regularized boundary (lambda = {lam})")
    print("Saved: lab11_boundary_microchip.png, lab11_boundary_ads_reg.png")
