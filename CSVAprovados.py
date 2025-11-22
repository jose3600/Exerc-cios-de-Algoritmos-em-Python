import csv

with open("tabela.csv") as f:
    leitor = csv.DictReader(f)
    aprovados = [linha for linha in leitor if float(linha["nota"]) >= 7]

with open("aprovados.csv", "w", newline="") as f:
    escritor = csv.DictWriter(f, fieldnames=["id","nome","nota"])
    escritor.writeheader()
    escritor.writerows(aprovados)
