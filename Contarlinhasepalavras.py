with open("dados.txt") as f:
    linhas = f.readlines()

num_linhas = len(linhas)
num_palavras = 0

for linha in linhas:
    num_palavras += len(linha.split())

print("Linhas:", num_linhas)
print("Palavras:", num_palavras)
