from models.avaliacao import Avaliacao

class Restaurante:

    """Representa um restaurante e suas características."""
    restaurantes = []

    def __init__(self, nome, categoria):
        """
        Inicializa uma instância de Restaurante.

        Parâmetros:
        - nome (str): O nome do restaurante.
        - categoria (str): A categoria do restaurante.
        """
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        """Retorna uma representação em string do restaurante."""
        return f"{self._nome} - {self._categoria}"

    @classmethod
    def listar_restaurantes(cls):
        """Exibe uma lista formatada de todos os restaurantes."""
        i = 0
        print(f"{'Nome'.ljust(28)} | {'Categoria'.ljust(25)} | {'Média de Avaliações'.ljust(25)} | {'Status'.ljust(25)}")
        for restaurante in cls.restaurantes:
            i += 1
            print(f"{i}. {restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo.ljust(25)}")
            
    @property
    def ativo(self):
        """Retorna um símbolo indicando o estado de atividade do restaurante."""
        return 'Ativo' if self._ativo else 'Inativo'
    
    @property
    def media_avaliacoes(self):
        """Retorna a média das avaliações do restaurante."""
        if len(self._avaliacao) == 0:
            return '-'
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = round(soma / len(self._avaliacao), 1)
        return media
    
    def alternar_estado(self):
        """Alterna o estado de atividade do restaurante."""
        self._ativo = not self._ativo
    
    def receber_avaliacao(self, nota, cliente):
        """
        Registra uma avaliação para o restaurante.

        Parâmetros:
        - nota (int): A nota da avaliação (deve estar entre 1 e 5).
        - cliente (str): O nome do cliente que fez a avaliação.
        """
        if 0 < nota < 5:
            avaliacao = Avaliacao(nota, cliente)
            self._avaliacao.append(avaliacao)
        else:
            print('Nota inválida. A nota deve ser entre 1 e 5.')