class Pessoa:
    def __init__(self, nome, idade, profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao

    def __str__(self):
        return f"{self.nome} - {self.idade} anos - {self.profissao}"

    def aniversario(self):
        self.idade += 1

    @property
    def saudacao(self):
        if self.profissao:
            return f"Olá, meu nome é {self.nome} e eu sou {self.profissao}."
        return f"Olá, meu nome é {self.nome}."

pessoa = Pessoa('João', 30, 'Engenheiro')
print(pessoa.saudacao)