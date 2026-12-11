from livro import Livro

codigo_limpo = Livro("Código Limpo", "Robert C. Martin", 2008)
senhor_dos_aneis = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954)
harry_potter = Livro("Harry Potter e a Pedra Filosofal", "J.K. Rowling", 1997)
hobbit = Livro("O Hobbit", "J.R.R. Tolkien", 1937)
opequeno_principe = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943)
jogos_vorazes = Livro("Jogos Vorazes", "Suzanne Collins", 2008)

harry_potter.alugar_livro()  # Output: Livro alugado com sucesso!

print(Livro.verificar_disponibilidade(2008)) 