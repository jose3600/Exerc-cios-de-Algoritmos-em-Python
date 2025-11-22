def diagonal_principal(m):
    diagonal = []
    soma = 0

    for i in range(3):
        diagonal.append(m[i][i])
        soma += m[i][i]

    return diagonal, soma

# Exemplo de matriz
matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

diag, soma = diagonal_principal(matriz)
print("Diagonal:", diag)
print("Soma:", soma)
