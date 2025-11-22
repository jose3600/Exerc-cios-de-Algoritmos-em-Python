matriz = []

for i in range(2):
    linha = []
    for j in range(3):
        linha.append(int(input("Valor: ")))
    matriz.append(linha)

# Criando transposta
transposta = []

for j in range(3):  # vira 3 linhas
    linha = []
    for i in range(2):  # vira 2 colunas
        linha.append(matriz[i][j])
    transposta.append(linha)

for linha in transposta:
    print(linha)
