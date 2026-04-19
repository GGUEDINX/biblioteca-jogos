class Jogo:
    def __init__(self, nome, categoria, ano):
        self.nome = nome
        self.categoria = categoria
        self.ano = ano

    def exibir(self):
        print(f"Nome: {self.nome} | Categoria: {self.categoria} | Ano: {self.ano}")
        