

from abc import ABC, abstractmethod


class Veiculo(ABC):
    
    def __init__(self, marca, modelo):
        """
        Inicializa uma instância de Veículo.

        Parâmetros:
        - marca (str): A marca do veículo.
        - modelo (str): O modelo do veículo.
        """
        self.marca = marca
        self.modelo = modelo
    
    @abstractmethod
    def ligar(self):
        print("O veículo está ligado.")

class Carro(Veiculo):
    
    def __init__(self, marca, modelo, cor):
        super().__init__(marca, modelo)
        self.cor = cor
    
    def ligar(self):
        print(f"O carro {self.marca} {self.modelo} de cor {self.cor} está ligado.")