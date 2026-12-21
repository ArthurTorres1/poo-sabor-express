from veiculo import Veiculo, Carro

corsa = Carro("Chevrolet", "Corsa", "Prata")
celta = Carro("Chevrolet", "Celta", "Preto")
porsh_911 = Carro("Porshe", "911", "Vermelho")


def main():
    porsh_911.ligar()

if __name__ == "__main__":
    main()