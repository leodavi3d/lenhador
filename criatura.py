import pygame

class Criatura:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.imagem = pygame.image.load("sprites/criatura.png").convert_alpha()
        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        self.pontos = [
            (450, 350),
            (500, 150),
            (650, 150),
            (700, 350),
            (550, 500),
        ]
        self.destino = 1
        self.alcance_visao = 150

    def Exibir(self, tela):
        tela.blit(self.imagem, (self.x, self.y))

    def Mover(self, jogador):

        perseguindo = self.Perceber(jogador)

        if perseguindo:
            destino_x = jogador.x
            destino_y = jogador.y

        else:
            destino_x = self.pontos[self.destino][0]
            destino_y = self.pontos[self.destino][1]


        distancia_x = destino_x - self.x
        distancia_y = destino_y - self.y

        self.x = self.x + distancia_x / 10
        self.y = self.y + distancia_y / 10

        # % calcula o resto de uma divisão inteira, chamado de módulo.
        if not perseguindo and abs(destino_x - self.x) < 1 and abs(destino_y - self.y) < 1:
            self.x = destino_x
            self.y = destino_y
            self.destino = (self.destino + 1) % len(self.pontos)


    def Perceber(self, jogador):

        posicao_criatura = pygame.Vector2(self.x, self.y)
        posicao_jogador = pygame.Vector2(jogador.x, jogador.y)

        distancia = posicao_criatura.distance_to(posicao_jogador)

        return distancia <= self.alcance_visao