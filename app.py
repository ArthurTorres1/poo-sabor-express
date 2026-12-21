from models.cardapio.bebida import Bebida
from models.cardapio.prato import Prato
from models.cardapio.sobremesa import Sobremesa
from models.restaurant import Restaurante

restaurante_praca = Restaurante('praça', 'Comida Caseira')


macarrao = Prato('Macarrão', 25.00, 'Macarrão ao molho de tomate com queijo ralado')
bebida_coca = Bebida('Coca-Cola', 5.00, 'G')
sobremesa_bolo = Sobremesa('Bolo de Chocolate', 10.00, 'Doce', 'Médio', 'Bolo de chocolate com cobertura de brigadeiro')

bebida_coca.aplicar_desconto()
macarrao.aplicar_desconto()
sobremesa_bolo.aplicar_desconto()

restaurante_praca.adicionar_no_cardapio(sobremesa_bolo)
restaurante_praca.adicionar_no_cardapio(macarrao)
restaurante_praca.adicionar_no_cardapio(bebida_coca)

def main():
    restaurante_praca.exibir_cardapio
     
if __name__ == "__main__":
    main()

