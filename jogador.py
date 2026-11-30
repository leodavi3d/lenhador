import pygame

class Jogador:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocidade = 3
        self.direcao = "direita"
        self.imagens = [
            pygame.image.load("sprites/player_walk_01.png").convert_alpha(),
            pygame.image.load("sprites/player_walk_02.png").convert_alpha(),
            pygame.image.load("sprites/player_walk_03.png").convert_alpha(),
            pygame.image.load("sprites/player_walk_04.png").convert_alpha(),
            pygame.image.load("sprites/player_walk_05.png").convert_alpha(),
            pygame.image.load("sprites/player_walk_06.png").convert_alpha()
        ]
        self.frame = 0
        self.contador_animacao = 0
        self.movendo = False
        self.imagem = self.imagens[self.frame]

        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

    def Exibir(self, tela):
        imagem_atual = self.imagem

        if self.direcao == "esquerda":
            imagem_atual = pygame.transform.flip(self.imagem, True, False)

        tela.blit(imagem_atual, (self.x, self.y))

    def Mover(self, teclas, largura_tela, altura_tela):

        #estado da animação do jogador
        self.movendo = False

        #verificação de teclas
        if teclas[pygame.K_a]:
            self.x = self.x - self.velocidade
            self.movendo = True
            self.direcao = "esquerda"

        if teclas[pygame.K_d]:
            self.x = self.x + self.velocidade
            self.movendo = True
            self.direcao = "direita"

        if teclas[pygame.K_w]:
            self.y = self.y - self.velocidade
            self.movendo = True

        if teclas[pygame.K_s]:
            self.y = self.y + self.velocidade
            self.movendo = True

        #verificação de paredes
        if self.x < 0:
            self.x = 0

        if self.x + self.largura > largura_tela:
            self.x = largura_tela - self.largura

        if self.y < 0:
            self.y = 0

        if self.y + self.altura > altura_tela:
            self.y = altura_tela - self.altura

    def Animar(self):

        if self.movendo:
            self.contador_animacao = self.contador_animacao + 1

            if self.contador_animacao >= 4:

                self.contador_animacao = 0

                self.frame = self.frame + 1

                if self.frame >= 6:
                    self.frame = 0
        else:

            self.frame = 0
            self.contador_animacao = 0

        self.imagem = self.imagens[self.frame]