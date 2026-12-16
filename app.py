from models.cardapio.bebida import Bebida
from models.cardapio.prato import Prato
from models.restaurant import Restaurante

restaurante_praca = Restaurante('praça', 'Comida Caseira')


macarrao = Prato('Macarrão', 25.00, 'Macarrão ao molho de tomate com queijo ralado')
bebida_coca = Bebida('Coca-Cola', 5.00, 'Refrigerante de cola')

def main():
    print(macarrao)
    print(bebida_coca)
     
if __name__ == "__main__":
    main()

