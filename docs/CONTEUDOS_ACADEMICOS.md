# Lenhador — Conteúdos acadêmicos

**Instituição:** IFRJ
**Disciplina:** Programação de Jogos 2D
**Período:** 2026.2
**Projeto:** Lenhador — Python e Pygame

## Objetivo acadêmico

Desenvolver um jogo digital 2D aplicando, progressivamente, os conceitos trabalhados em sala: pensamento lógico, movimentação, eventos, colisões, listas, interface, animação, classes e sons.

O código foi organizado nos arquivos `main.py`, `jogador.py`, `lenha.py` e `criatura.py`. Os recursos de arte e áudio ficam em `sprites/` e `sons/`.

## Correspondência com os tópicos da disciplina

| Material das aulas | Conceitos | Aplicação na versão atual |
| --- | --- | --- |
| Tópico 1 — Pensamento lógico e diagramação | Sequência de instruções, coordenadas, condições e fluxos | Planejamento de movimentação, coleta e estados |
| Tópicos 2 e 3.1 — Projeto, movimentação e decisões | Janela, posicionamento, variáveis, `if` | Cenário, jogador, limites e regras básicas |
| Tópico 3.2 — Listas de objetos | Listas, `for`, `range`, `append()` | Criação e manipulação das quatro lenhas |
| Tópico 3.3 — Interatividade | Eventos, teclas W/A/S/D | Controle do personagem |
| Tópico 4 — Colisões | Retângulos, sobreposição, remoção | Coleta das lenhas e do machado |
| Tópico 5 — Interface | Fontes, `render()`, contador, posição e barra | Textos e progresso de coleta |
| Tópico 6 — Estados e animação | Frames, contadores e alternância de imagens | Caminhada de seis frames e fogueira de três frames |
| Tópico 7 — Ações e comportamentos | Vetores, distância, patrulha, percepção e perseguição | Criatura percorre cinco pontos e detecta jogador |
| Tópico 8 — Classes e instanciação | Classes, atributos, métodos e criação de objetos | `Jogador`, `Lenha` e `Criatura` |
| Tópico 9 — Sonorização | Mixer, carregamento e execução | Efeito sonoro de coleta |

## Fluxo de funcionamento

1. **Início:** a janela exibe o cenário e aguarda o pressionamento de uma tecla.
2. **Jogando:** o jogador se movimenta; a criatura patrulha e verifica a proximidade do jogador; a coleta remove os itens e atualiza a interface.
3. **Detectado:** o jogador para, enquanto a criatura continua a aproximação durante cerca de um segundo.
4. **Derrota:** a aproximação termina e é exibida a mensagem de detecção.
5. **Vitória:** o total de quatro lenhas é coletado; a interface indica a conclusão.
6. **Reinício:** após vitória ou derrota, ENTER recria jogador, criatura e lenhas e restaura variáveis da partida.

A fogueira continua animada durante esses estados.

## Exemplos de conceitos no código

**Lista de objetos:** as lenhas são instanciadas a partir de coordenadas previamente definidas e adicionadas com `append()`.

**Colisão:** `pygame.Rect` e `colliderect()` verificam o contato entre jogador e itens.

**Remoção segura:** `for lenha in lenhas[:]` percorre uma cópia da lista enquanto `remove()` altera a lista original.

**Percepção:** `pygame.Vector2` e `distance_to()` calculam a distância entre a criatura e o jogador.

**Estados:** uma variável de texto controla os momentos de início, jogo, detecção, vitória e derrota.

**Áudio:** `pygame.mixer.Sound()` carrega o efeito de coleta; `.play()` é chamado quando um item é coletado.

## Limites do escopo

Esta documentação descreve **o que foi efetivamente implementado**, não a conclusão automática de todos os desafios dos PDFs.

- **Caminho automático e aleatório da lenha (tópico 3.2):** exercícios de aprendizagem apresentados pelo professor; não incorporados ao jogo final, cuja movimentação é manual.
- **Três animações diferentes do jogador (tópico 6):** a versão atual possui uma animação de caminhada com seis quadros e inversão horizontal, não três animações independentes do personagem.
- **Combate ou inventário:** não fazem parte do escopo. O machado é apenas um item coletável.

## Referência didática

Os conteúdos foram estudados a partir dos materiais da disciplina *Programação de Jogos 2D*, distribuídos pelo professor, especialmente os tópicos 1 a 9. Este documento registra a aplicação dos conceitos, **sem reproduzir os arquivos PDF das aulas**.

## Revisão de funcionamento

A revisão manual da versão final confirmou os dez comportamentos principais: movimentação, animação, coleta, interface, machado, fogueira, patrulha/perseguição, som, posição do jogador e condições de conclusão/reinício.
