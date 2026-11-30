# Guia de publicação — Lenhador

Este arquivo acompanha o projeto como roteiro de distribuição. **Não afirma que builds ou publicações já foram realizadas.**

## 1. Preparação

- Confirmar que `main.py`, `jogador.py`, `lenha.py` e `criatura.py` são as versões finais.
- Manter `sprites/` e `sons/` na raiz do projeto.
- Remover do final do `main.py` os blocos de relatório entre aspas triplas e manter o conteúdo acadêmico em `docs/CONTEUDOS_ACADEMICOS.md`.
- Confirmar permissão de publicação de todos os sprites e sons.
- Ajustar os caminhos de recursos para a extração do PyInstaller (`sys._MEIPASS`) antes de gerar a build Windows.

## 2. Ambiente

Usar o Python 3.12 configurado no PyCharm.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install pyinstaller
```

Caso a pasta do ambiente virtual tenha outro nome, adaptar o caminho.

## 3. Build Windows (após o ajuste de caminhos)

Executar na pasta raiz do projeto, no terminal do PyCharm:

```powershell
.\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --clean --noconfirm --name "Lenhador" --add-data "sprites;sprites" --add-data "sons;sons" main.py
```

Resultado esperado: `dist/Lenhador.exe`.

Copiar o `.exe` para fora da pasta do projeto e testar início, movimento, animações, efeitos sonoros, coleta, derrota, vitória e reinício.

Se o executável falhar silenciosamente, gerar uma build temporária removendo `--windowed`, para visualizar erros no console.

## 4. Git e versão

No terminal integrado do PyCharm:

```powershell
git status
git diff --check
```

Se ainda não houver repositório Git local:

```powershell
git init -b main
```

Depois de revisar os arquivos:

```powershell
git add .
git diff --cached --stat
git diff --cached --check
git commit -m "feat: publica Lenhador v1.0.0"
```

**Atenção:** `git add .` somente depois de conferir `.gitignore` e `git status`; não publicar `.venv`, caches, arquivos de build ou recursos sem permissão.

Criar o repositório remoto **vazio** no GitHub (sem README inicial, pois já existe localmente), adicionar a URL informada pelo GitHub e publicar:

```powershell
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
```

Após validar a build:

```powershell
git tag -a v1.0.0 -m "Lenhador v1.0.0"
git push origin v1.0.0
```

Na página GitHub Releases, criar a release a partir da tag `v1.0.0`, anexar `dist/Lenhador.exe` e usar o CHANGELOG como base das notas de versão.

## 5. Versão Web e portfólio

A versão atual usa um loop síncrono (`while jogando:`). A exportação com Pygbag normalmente exige preparar o loop assíncrono para ceder controle ao navegador. **Não tratar o código atual como uma versão Web já testada.**

Recomendação:

1. Preservar `v1.0.0` Windows no `main`.
2. Criar uma branch de desenvolvimento Web (`dev-web`).
3. Adaptar e testar o loop assíncrono, caminhos dos recursos e reprodução de áudio no navegador.
4. Publicar os arquivos Web por GitHub Pages (por exemplo, na pasta `docs/`, após planejamento para evitar sobrescrever a documentação).
5. Incorporar o jogo em uma página do portfólio e adicionar o texto de `docs/TEXTO_PORTFOLIO.md`.

Não substituir a cópia de produção do jogo nem alterar o repositório do portfólio até a build Web funcionar integralmente.
