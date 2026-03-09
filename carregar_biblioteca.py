import json
with open('jogos.json', 'r') as file:
        data = json.load(file)

#mostrar todos os jogos
for jogo in data:
        print(jogo)

#mostrar jogo com mais horas jogadas
mais_horas = 0
mais_jogado = ""
for nome, info in data.items():
    if info["horas"] > mais_horas:
           mais_horas = info["horas"]
           mais_jogado = nome
print(f"O jogo {mais_jogado} foi o mais jogado com {mais_horas} horas \n")

#mostrar todos os jogos favoritos
favoritos = []
for nome, info in data.items():
       if info["favoritos"] == "sim":
            favoritos.append(nome)
print("lista de favoritos: \n")
for favorito in favoritos:
       print(favorito)
print("\n")

#mostrar jogos nota 10
nota_10 = []
for nome, info in data.items():
       if info["nota"] == 10:
              nota_10.append(nome)
print("jogos nota 10: \n")
for jogo in nota_10:
       print(f"{jogo}")
print("\n")

#total de horas jogadas
total_horas = 0
for nome, info in data.items():
      total_horas += info["horas"]
print(f"total de horas: {round(total_horas)} \n")

#mostrar jogos survival
survival = []
for nome, info in data.items():
       if info["genero"] == "Survival":
              survival.append(nome)
print("jogos survival: \n")
for jogo in survival:
       print(jogo)