# Changelog

Registro das alterações relevantes do projeto **Lenhador**.

O projeto utiliza versionamento semântico no formato `MAJOR.MINOR.PATCH`.

## [Unreleased]

### Adicionado
- Suporte à execução Web com Pygbag 0.9.3.
- Loop assíncrono utilizando asyncio.
- Conversão do efeito sonoro para OGG.
- Build HTML5/WebAssembly para GitHub Pages.
- Arquivos de publicação organizados em docs/.

### Testes
- Versão Web aprovada em 10 testes funcionais.

## [1.0.0] - 2026-11-30

### Adicionado

- Projeto acadêmico em Python 3.12 e Pygame, com janela de 800 × 600.
- Movimentação do jogador com W/A/S/D e limites da tela.
- Animação de caminhada com seis frames e inversão horizontal para a esquerda.
- Quatro lenhas coletáveis com colisão, contagem, barra de progresso e som.
- Machado coletável como objeto independente.
- Fogueira animada com três frames.
- Criatura com patrulha em cinco pontos e detecção/perseguição por proximidade.
- Intervalo de aproximadamente um segundo entre a detecção e a derrota.
- Estados de início, jogo, detecção, vitória e derrota, com reinício por ENTER.
- Texto informativo das coordenadas do jogador.

### Documentação

- README com regras, controles, organização do projeto e instruções de execução.
- Documento de correspondência entre os conteúdos da disciplina e a implementação.

> O marco `v1.0.0` deve ser criado após a confirmação da build e do commit de publicação.
