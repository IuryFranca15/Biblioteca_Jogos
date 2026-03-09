#biblioteca
import json
biblioteca = {}

def adicionar_jogos(biblioteca):
    while True:
        jogo = input("informe um jogo \n")
        horas = float(input("informe as horas: \n"))
        genero = input("informe o genero do jogo \n")
        concluido = input("concluiu o jogo? \n")
        nota = float(input("informe a nota do jogo: \n"))
        biblioteca[jogo] = [horas, genero, concluido, nota]
        resposta = input("deseja adicionar mais jogos? \n")

        if resposta.lower() == "nao":
            break
    return jogo

def listar_jogos(biblioteca):
    for jogo, dados in biblioteca.items():
        print(f"{jogo}, horas {dados[0]}, genero {dados[1]}, concluido: {dados[2]}, nota: {dados[3]}")

while True:
    print("o que deseja fazer? \n")
    resposta = int(input("1 - add jogo, 2 - listar jogos, 3 - sair \n"))
    
    if resposta == 1:
        adicionar_jogos(biblioteca)
    elif resposta == 2:
        listar_jogos(biblioteca)
    elif resposta == 3:
        print("saindo do sistema... \n")
        break
        