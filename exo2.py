import numpy as np
import random
import time


#reutilisation du tp1-3
def getVectorX(m):
    return np.random.rand(m)

def getListX(m):
    tableau = []
    for i in range(m):
        tableau.append(random.random())
    return tableau
#fin reutilisation du tp1-3

w1, w2, b = 0.3, -0.7, 1.2
m = 1_000_000

# version liste (boucle)
x1 = getListX(m)
x2 = getListX(m)
start = time.time()
Z = []
for i in range(m):
    z = w1 * x1[i] + w2 * x2[i] + b
    Z.append(z)
end = time.time()
print(f"temp liste : {end - start:.4f} s")

# version vecteur (sans boucle)
x1 = getVectorX(m)
x2 = getVectorX(m)
start = time.time()
z_vec = w1 * x1 + w2 * x2 + b
end = time.time()
print(f"temp vecteur : {end - start:.4f} s")