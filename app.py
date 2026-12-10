from models.restaurant import Restaurante

restaurante_praca = Restaurante('praça', 'Comida Caseira')
restaurante_praca.receber_avaliacao(5, 'João')
restaurante_praca.receber_avaliacao(4, 'Maria')
restaurante_praca.receber_avaliacao(3, 'Pedro')

def main():
    Restaurante.listar_restaurantes()    
if __name__ == "__main__":
    main()

