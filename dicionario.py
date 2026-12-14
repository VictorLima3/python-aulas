nome = "Ana"
idade = 28
cidade = "Salvador"
#chave = nome e valor = Ana

pessoa = {"nome" : "Ana", 
          "idade" : 28, 
          "cidade": "Salvador",
          "profissao": "Desenvolvedora"}
print(pessoa)
print(pessoa["nome"])

pessoa["cidade"] = "São Paulo"
print(pessoa["cidade"])

pessoa["profissao"] = "Operadora de Data Center"
print(pessoa["profissao"])

