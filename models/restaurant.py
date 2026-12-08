class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        Restaurante.restaurantes.append(self)
    def __str__(self):
        return f"{self._nome} - {self._categoria}"

    @classmethod
    def listar_restaurantes(cls):
        i = 0
        print(f"{'Nome'.ljust(28)} | {'Categoria'.ljust(25)} | {'Status'.ljust(25)}")
        for restaurante in cls.restaurantes:
            i += 1
            print(f"{i}. {restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {restaurante.ativo.ljust(25)}")
            
    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'
    
    def alternar_estado(self):
        self._ativo = not self._ativo

restaurante_praca = Restaurante('restaurante da Praça', 'Comida Caseira')
restaurante_praca.alternar_estado()
restaurante_pizza = Restaurante('pizzaria do Bairro', 'Italiana')

Restaurante.listar_restaurantes()