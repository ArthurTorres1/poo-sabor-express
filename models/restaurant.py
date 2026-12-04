class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        self.nome = nome
        self.categoria = categoria
        self.ativo = False
        Restaurante.restaurantes.append(self)
    def __str__(self):
        return f"{self.nome} - {self.categoria} - {'Ativo' if self.ativo else 'Inativo'}"

    def listar_restaurantes():
        i = 0
        for restaurante in Restaurante.restaurantes:
            i += 1
            print(f"{i}. {restaurante.__str__()}")

restaurante_praca = Restaurante('Restaurante da Praça', 'Comida Caseira')

restaurante_pizza = Restaurante('Pizzaria do Bairro', 'Italiana')

Restaurante.listar_restaurantes()