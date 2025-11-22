matriz = []
for i in range(3):
    linha = []
    for j in range(3):
        linha.append(int(input("Valor: ")))
    matriz.append(linha)

# Soma usando dois loops
soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor

print("Soma total:", soma)
