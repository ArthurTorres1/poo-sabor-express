class Livro:
    livros = []
    def __init__(self, titulo, autor, ano_publicacao):
        self._titulo = titulo
        self._autor = autor
        self._ano_publicacao = ano_publicacao
        self._disponivel = True
        Livro.livros.append(self)

    def __str__(self):
        return f"{self._titulo} - Autor: {self._autor} - Ano publicação: {self._ano_publicacao}"

    def __repr__(self):
        return self.__str__()

    def alugar_livro(self):
        if self._disponivel:
            self._disponivel = False
            print(f"Livro alugado com sucesso!")
        else:
            print(f"Livro indisponível para aluguel.")

    def verificar_disponibilidade(ano):
        if len(Livro.livros) == 0:
            return []
        livros_disponiveis = [livro for livro in Livro.livros if livro._ano_publicacao == ano and livro._disponivel]
        return f"Livros disponíveis para o ano {ano}: {livros_disponiveis}"