#reutilisation du tp1-3
import numpy as np
import random

import time

def getVectorX(m):
    return np.random.rand(m)

def getListX(m):
    tableau = []
    for i in range(m):
        tableau.append(random.random())
    return tableau

nombre = 1_000_000

start = time.time()
getVectorX(nombre)
end = time.time()
print(f"temp vecteur : {end - start:.4f} s")

start = time.time()
getListX(nombre)
end = time.time()
print(f"temp boucle : {end - start:.4f} s")