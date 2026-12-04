class Carro: 
    def __init__(self, marca, modelo, ano, cor):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        
carro_fusca = Carro('Volkswagen', 'Fusca', 1970, 'Azul')
carro_civic = Carro('Honda', 'Civic', 2020, 'Preto')

class Restaurante:
    def __init__(self, nome, categoria, bairro):
        self.nome = nome
        self.categoria = categoria
        self.bairro = bairro
        self.ativo = False
        self.avaliacoes = []
        self.media = 0.0
    
    def __str__(self):
        return f"Restaurante: {self.nome}, Categoria: {self.categoria}, Bairro: {self.bairro} - Média: {self.media:.2f}"

    def avaliar(self, nota):
        self.avaliacoes.append(nota)
        
        self.media = sum(self.avaliacoes) / len(self.avaliacoes)
        return self.media

restaurante_alemao = Restaurante('Restaurante Alemão', 'Culinária Alemã', 'Centro')
restaurante_alemao.avaliar(4)
restaurante_alemao.avaliar(5)
restaurante_alemao.avaliar(3)
restaurante_alemao.avaliar(7)

restaurante_japones = Restaurante('Restaurante Japonês', 'Culinária Japonesa', 'Jardim')

print(restaurante_alemao.__str__())

class Cliente: 
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email
        self.ativo = False
    
    def __str__(self):
        return f"Cliente: {self.nome}, Idade: {self.idade}, Email: {self.email}"
    
cliente_joao = Cliente('João', 30, 'joao@email.com')
cliente_joao.ativo = True
print(cliente_joao.__str__())