import numpy as np

def initialiser_parametres():
    w1 = 0.0
    w2 = 0.0
    b = 0.0
    return w1, w2, b

def propagation_avant(X1, X2, w1, w2, b):
    Z = w1 * X1 + w2 * X2 + b
    Y_hat = 1 / (1 + np.exp(-Z))  # sigmoide
    return Z, Y_hat

def fonction_cout(Y_attendu, Y_predit):
    m = Y_attendu.shape[0]
    cout = -(1/m) * np.sum(Y_attendu * np.log(Y_predit)
                          + (1 - Y_attendu) * np.log(1 - Y_predit))
    return cout

def calcul_gradient(X1, X2, Y_attendu, Y_predit):
    m = Y_attendu.shape[0]
    dZ = Y_predit - Y_attendu
    dw1 = (1/m) * np.dot(dZ, X1)
    dw2 = (1/m) * np.dot(dZ, X2)
    db = (1/m) * np.sum(dZ)
    return dw1, dw2, db

def mise_a_jour(w1, w2, b, dw1, dw2, db, alpha):
    new_w1 = w1 - alpha * dw1
    new_w2 = w2 - alpha * dw2
    new_b = b - alpha * db
    return new_w1, new_w2, new_b