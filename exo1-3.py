import numpy as np
import random

def getVectorX(m):
    return np.random.rand(m)

def getListX(m):
    tableau = []
    for i in range(m):
        tableau.append(random.random())
    return tableau

unNombre = 3
print(f"vectorX: {getVectorX(unNombre)}")
print(f"listX: {getListX(unNombre)}")