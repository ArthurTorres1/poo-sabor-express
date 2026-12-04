class Musica:
    def __init__ (self, titulo, artista, genero):
        self.titulo = titulo
        self.artista = artista
        self.genero = genero
        self.ativo = False
    

musica_adele = Musica('Hello', 'Adele', 'Pop')
musica_mumuzinho = Musica('Clichê', 'Mumuzinho', 'Samba')
musica_legiao = Musica('Tempo Perdido', 'Legião Urbana', 'Rock')