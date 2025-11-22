with open("numeros.txt") as f:
    numeros = [float(l) for l in f]

soma = sum(numeros)
media = soma / len(numeros)

with open("resumo.txt", "w") as f:
    f.write(f"Soma: {soma}\n")
    f.write(f"Media: {media}")
