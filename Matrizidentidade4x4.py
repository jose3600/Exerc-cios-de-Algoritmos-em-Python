identidade = []

for i in range(4):
    linha = []
    for j in range(4):
        if i == j:     # posição da diagonal
            linha.append(1)
        else:
            linha.append(0)
    identidade.append(linha)

for linha in identidade:
    print(linha)
