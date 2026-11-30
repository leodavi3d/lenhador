import pygame
import os
import sys
import asyncio

from jogador import Jogador
from lenha import Lenha
from criatura import Criatura

pasta_jogo = getattr(
    sys,
    "_MEIPASS",
    os.path.dirname(os.path.abspath(__file__))
)

os.chdir(pasta_jogo)

async def main():
    pygame.init()

    pygame.mixer.init()

    som_lenha = pygame.mixer.Sound("sons/coleta.ogg")

    LARGURA = 800
    ALTURA = 600

    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Lenhador | Desenvolvido by @leodavi3d | IFRJ 2026.2")

    cenario = pygame.image.load("sprites/cenario.png").convert()
    cenario = pygame.transform.scale(cenario, (LARGURA, ALTURA))

    imagem_machado = pygame.image.load("sprites/machado.png").convert_alpha()
    machado_x = 200
    machado_y = 130
    machado_visivel = True

    criatura = Criatura(450, 350)

    imagens_fogo = [
        pygame.image.load("sprites/fogo_anim_01.png").convert_alpha(),
        pygame.image.load("sprites/fogo_anim_02.png").convert_alpha(),
        pygame.image.load("sprites/fogo_anim_03.png").convert_alpha()
    ]
    fogo_x = 130
    fogo_y = 310
    frame_fogo = 0
    contador_fogo = 0

    area_machado = pygame.Rect(
        machado_x,
        machado_y,
        imagem_machado.get_width(),
        imagem_machado.get_height()
    )

    jogador = Jogador(100, 80)

    posicoes_lenhas = [
        (420, 300),
        (680, 110),
        (300, 470),
        (650, 510)
    ]

    lenhas = []

    for i in range(4):
        x = posicoes_lenhas[i][0]
        y = posicoes_lenhas[i][1]

        nova_lenha = Lenha(x, y)
        lenhas.append(nova_lenha)

    total_lenhas = len(lenhas)

    lenhas_coletadas = 0

    fonte = pygame.font.SysFont(None, 32)

    relogio = pygame.time.Clock()

    jogando = True

    estado = "inicio"
    tempo_deteccao = 0

    while jogando:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                jogando = False

            if evento.type == pygame.KEYDOWN:

                if estado == "inicio":
                    estado = "jogando"

                elif evento.key == pygame.K_RETURN and estado in ("concluido", "derrota"):

                    jogador = Jogador(100, 80)
                    criatura = Criatura(450, 350)

                    lenhas = []

                    for i in range(len(posicoes_lenhas)):
                        x = posicoes_lenhas[i][0]
                        y = posicoes_lenhas[i][1]

                        nova_lenha = Lenha(x, y)
                        lenhas.append(nova_lenha)

                    total_lenhas = len(lenhas)
                    lenhas_coletadas = 0

                    machado_visivel = True

                    frame_fogo = 0
                    contador_fogo = 0

                    estado = "jogando"


        teclas = pygame.key.get_pressed()

        if estado == "jogando":

            jogador.Mover(teclas, LARGURA, ALTURA)
            jogador.Animar()
            criatura.Mover(jogador)
            if criatura.Perceber(jogador):
                estado = "detectado"
                tempo_deteccao = pygame.time.get_ticks()

        if estado == "detectado":
            criatura.Mover(jogador)
            if pygame.time.get_ticks() - tempo_deteccao >= 1000:
                estado = "derrota"

        contador_fogo = contador_fogo + 1

        if contador_fogo >= 8:
            contador_fogo = 0

            frame_fogo = frame_fogo + 1

            if frame_fogo >= len(imagens_fogo):
                frame_fogo = 0

        # área de colisão do jogador
        area_jogador = pygame.Rect(
            jogador.x,
            jogador.y,
            jogador.largura,
            jogador.altura
        )
        # O [:] cria uma cópia da lista para percorrermos com segurança enquanto removemos objetos da lista original.
        for lenha in lenhas[:]:
            area_lenha = pygame.Rect(
                lenha.x,
                lenha.y,
                lenha.largura,
                lenha.altura
            )
            if estado == "jogando" and area_jogador.colliderect(area_lenha):
                lenhas.remove(lenha)
                lenhas_coletadas = lenhas_coletadas + 1
                som_lenha.play()

        if estado == "jogando" and len(lenhas) == 0:
            estado = "concluido"
            print("todas as lenhas foram coletadas")

        if estado == "jogando" and machado_visivel:
            if area_jogador.colliderect(area_machado):
                machado_visivel = False
                som_lenha.play()

        tela.blit(cenario, (0, 0))
        imagem_fogo = imagens_fogo[frame_fogo]
        tela.blit(imagem_fogo, (fogo_x, fogo_y))

        if machado_visivel:
            tela.blit(imagem_machado, (machado_x, machado_y))

        criatura.Exibir(tela)
        jogador.Exibir(tela)

        for lenha in lenhas:
            lenha.Exibir(tela)

        # A letra f permite inserir o valor de uma variável dentro do texto usando {}.
        # True ativa a suavização das bordas das letras.
        texto = fonte.render(
            f"Lenhas coletadas: {lenhas_coletadas}", True, (255, 255, 255))
        tela.blit(texto, (20, 20))

        largura_barra = 200
        largura_preenchida = int(
            (lenhas_coletadas / total_lenhas) * largura_barra
        )
        pygame.draw.rect(tela, (80, 80, 80), (20, 60, largura_barra ,20))
        pygame.draw.rect(tela, (220, 160, 60), (20, 60, largura_preenchida, 20))

        texto_posicao = fonte.render(
            f"Posição: ({int(jogador.x)}, {int(jogador.y)})",
            True,
            (255, 255, 255)
        )

        tela.blit(texto_posicao, (LARGURA - texto_posicao.get_width() - 20, 20))


        if estado == "inicio":
            mensagem = "PRESSIONE UMA TECLA PARA INICIAR"

        elif estado == "concluido":
            mensagem = "VITORIA! TODAS AS LENHAS COLETADAS"

        elif estado == "derrota":
            mensagem = "DERROTA! VOCE FOI DETECTADO"

        else:
            mensagem = ""

        if mensagem != "":
            texto_mensagem = fonte.render(mensagem, True, (255, 255, 255))

            posicao_mensagem = texto_mensagem.get_rect(
                center=(LARGURA // 2, ALTURA // 2)
            )

            tela.blit(texto_mensagem, posicao_mensagem)

            if estado in ("concluido", "derrota"):
                texto_enter = fonte.render(
                    "PRESSIONE ENTER PARA REINICIAR",
                    True,
                    (255, 255, 255)
                )

                posicao_enter = texto_enter.get_rect(
                    center=(LARGURA // 2, ALTURA // 2 + 45)
                )

                tela.blit(texto_enter, posicao_enter)

        pygame.display.update()
        relogio.tick(60)

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())
