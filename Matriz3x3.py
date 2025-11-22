# Criar uma matriz 3x3 usando listas dentro de listas
matriz = []

for i in range(3):  # 3 linhas
    linha = []
    for j in range(3):  # 3 colunas
        valor = int(input(f"Digite o valor [{i},{j}]: "))
        linha.append(valor)
    matriz.append(linha)

# Exibir matriz
for linha in matriz:
    print(linha)
