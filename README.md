# Lenhador

**Projeto acadêmico de jogo 2D desenvolvido com Python e Pygame.**
**IFRJ — Programação de Jogos 2D — 2026.2**
**Autor:** [@leodavi3d](https://github.com/leodavi3d)
**Versão:** 1.0.0

## Gameplay

![Gameplay do Lenhador](docs/gameplay.gif)

## Sobre o jogo

Em **Lenhador**, o jogador percorre uma floresta em busca de **quatro toras de madeira**. O objetivo é coletar todas as lenhas sem ser detectado pela criatura que patrulha o cenário. Há também um machado que pode ser coletado como objeto simples, sem sistema de inventário.

A criatura alterna entre patrulhar pontos predefinidos e perseguir o jogador quando ele entra em seu alcance de percepção. Após a detecção, há uma breve aproximação antes da derrota.

## Como jogar

| Ação | Controle |
| --- | --- |
| Iniciar a partida | Pressionar qualquer tecla |
| Movimentar | `W`, `A`, `S`, `D` |
| Coletar lenhas e o machado | Encostar no objeto |
| Reiniciar após vitória ou derrota | `ENTER` |
| Fechar | Botão de fechar a janela |

**Vitória:** coletar as quatro lenhas.
**Derrota:** ser percebido pela criatura.

## Recursos implementados

- Cenário 2D de 800 × 600 pixels e controle de movimentação com limites.
- Seis frames de caminhada e inversão horizontal (`flip`) do jogador.
- Quatro lenhas coletáveis com detecção de colisão, som, contador e barra de progresso.
- Machado coletável independente, sem inventário.
- Fogueira com animação de três frames.
- Criatura com patrulha de cinco pontos, percepção por distância e perseguição.
- Estados de início, jogo, detecção, vitória e derrota, com reinício da partida.

## Executar a versão em Python

**Requisitos:** Python 3.12 e Pygame.

No terminal, a partir da pasta do projeto:

```powershell
python -m pip install -r requirements.txt
python main.py
```

No PyCharm, também é possível executar `main.py` usando o interpretador do projeto. O programa espera encontrar as pastas `sprites/` e `sons/` na estrutura do projeto.

## Organização do código

```text
Lenhador/
├── main.py
├── jogador.py
├── lenha.py
├── criatura.py
├── sprites/
├── sons/
├── docs/
│   ├── CONTEUDOS_ACADEMICOS.md
│   ├── TEXTO_PORTFOLIO.md
│   └── GUIA_PUBLICACAO.md
├── README.md
├── CHANGELOG.md
├── requirements.txt
└── .gitignore
```

## Conteúdos acadêmicos

O projeto foi desenvolvido para exercitar conceitos estudados na disciplina de **Programação de Jogos 2D** do IFRJ: lógica de programação, eventos, estruturas condicionais e de repetição, listas, classes, colisões, estados, animações, interfaces e áudio.

A correspondência entre os conteúdos das aulas e o que foi efetivamente implementado está descrita em **[Conteúdos acadêmicos](docs/CONTEUDOS_ACADEMICOS.md)**. O documento também distingue exercícios propostos pelo professor que não foram incorporados à versão final.

## Publicação

- **Jogar online:** https://leodavi3d.github.io/lenhador/
- **Download Windows v1.0.0:** https://github.com/leodavi3d/lenhador/releases/tag/v1.0.0
- **Código-fonte:** https://github.com/leodavi3d/lenhador
- **Portfólio:** https://leodavi3d.github.io/jogos/lenhador.html

## Créditos e uso dos materiais

Projeto acadêmico desenvolvido por **@leodavi3d**, a partir dos conteúdos e desafios apresentados na disciplina **Programação de Jogos 2D — IFRJ, 2026.2**.

Os materiais didáticos originais do professor não são redistribuídos neste repositório. Antes de publicar sprites, sons ou outras mídias, confirme que você possui autorização para distribuí-los. **Este repositório ainda não define uma licença de reutilização**; a decisão sobre uma licença para código e recursos será feita separadamente.
