import numpy as np

dados = np.loadtxt("dados.csv", delimiter=",")

x = dados[:, 0]
y = dados[:, 1]

# Monta matriz X com coluna de x e coluna de 1
X = np.column_stack((x, np.ones(len(x))))

# Resolve mínimos quadrados
a, b = np.linalg.lstsq(X, y, rcond=None)[0]

print("a:", a)
print("b:", b)
