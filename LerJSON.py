import json

with open("config.json") as f:
    dados = json.load(f)

print("Nome:", dados.get("nome"))
print("Versao:", dados.get("versao", "Não existe"))
print("Parametros:", dados.get("parametros"))
