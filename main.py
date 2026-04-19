from funcoes import cadastrar, listar, buscar

def menu():
    while True:
        print("=== BIBLIOTECA DE JOGOS ===")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Sair")
        print("========================")

        opcao = input("escolha sua opção: ")

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            buscar()
        elif opcao == "4":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()