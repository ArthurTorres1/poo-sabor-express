from models.avaliacao import Avaliacao

class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)
    def __str__(self):
        return f"{self._nome} - {self._categoria}"

    @classmethod
    def listar_restaurantes(cls):
        i = 0
        print(f"{'Nome'.ljust(28)} | {'Categoria'.ljust(25)} | {'Média de Avaliações'.ljust(25)} | {'Status'.ljust(25)}")
        for restaurante in cls.restaurantes:
            i += 1
            print(f"{i}. {restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo.ljust(25)}")
            
    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'
    
    @property
    def media_avaliacoes(self):
        if len(self._avaliacao) == 0:
            return '-'
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = round(soma / len(self._avaliacao), 1)
        return media
    
    def alternar_estado(self):
        self._ativo = not self._ativo
    
    def receber_avaliacao(self, nota, cliente):
        if 0 < nota < 5:
            avaliacao = Avaliacao(nota, cliente)
            self._avaliacao.append(avaliacao)
        else:
            print('Nota inválida. A nota deve ser entre 1 e 5.')