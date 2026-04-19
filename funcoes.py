from jogo import Jogo

lista_jogos = []

def cadastrar():
    nome = input ("Digite o nome do jogo: ")
    categoria = input("Digite a categoria: ")
    ano = input("Digite o ano: ")

    jogo = Jogo (nome, categoria, ano)
    lista_jogos.append(jogo)

    print("Jogo cadastrado com sucesso!")

def listar():
    if not lista_jogos:
        print("Não há jogos cadastrados!")
        return

    print("Lista de jogos: ")
    for jogo in lista_jogos:
        jogo.exibir()
    print()

def buscar():
    nome_busca = input("Digite o nome do jogo para buscar: ")

    for jogo in lista_jogos:
        if jogo.nome.lower() == nome_busca.lower():
            print("Jogo encontrado: ")
            jogo.exibir()
            return
        
    print("Jogo não encontrado.")