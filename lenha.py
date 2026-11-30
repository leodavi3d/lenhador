import pygame

class Lenha:
    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.imagem = pygame.image.load("sprites/lenha.png").convert_alpha()

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

    def Exibir(self, tela):
        tela.blit(self.imagem, (self.x, self.y))