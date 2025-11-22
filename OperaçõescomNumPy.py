import numpy as np

# Matrizes aleatórias 2x2
A = np.random.randint(1, 11, (2,2))
B = np.random.randint(1, 11, (2,2))

print("A:\n", A)
print("B:\n", B)

print("Soma:\n", A + B)
print("Multiplicação:\n", A.dot(B))
print("Transposta A:\n", A.T)
print("Transposta B:\n", B.T)
