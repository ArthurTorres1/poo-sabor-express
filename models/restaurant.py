from models.avaliacao import Avaliacao
from models.cardapio.item_cardapio import ItemCardapio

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
        self._cardapio = []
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

    # def adicionar_bebida_cardapio(self, bebida):
    #     self._cardapio.append(bebida)

    # def adicionar_prato_cardapio(self, prato):
    #     self._cardapio.append(prato)

    def adicionar_no_cardapio(self, item):
        """
        Adiciona um item ao cardápio do restaurante.
        O item deve ser uma instância de ItemCardapio (prato ou bebida).
        """
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)
        else:
            print('Item inválido para o cardápio.')

    @property
    def exibir_cardapio(self):
        """
        Exibe o cardápio do restaurante, incluindo pratos e bebidas.
        A função percorre a lista de itens do cardápio e imprime suas informações formatadas.
        """
        print(f"Cardápio do Restaurante {self._nome}:")
        for i,item in enumerate(self._cardapio, start=1):
            if hasattr(item, '_descricao'):
                print(f"Pratos")
                print(f"{i}. {item._nome}: R${item._preco:.2f} Descrição: {item._descricao}")
            else:
                print(f"Bebidas")
                print(f"{i}. {item._nome}: R${item._preco:.2f} Tamanho: {item._tamanho}")