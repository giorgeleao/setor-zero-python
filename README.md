# Setor Zero — Jogo Educativo de Lógica de Programação em Python

Jogo educativo e interativo em português para aprender lógica de programação do zero em Python, com foco em construção progressiva, validação por **AST**, missões sem resposta pronta no enunciado, explicação clara do que será aprendido em cada fase e evolução por fases e cidades (**50 fases por cidade**, da **Fase 1 à Fase 500**, totalizando **10 cidades** e o **Álbum de Cidades**).

---

## Sobre o Projeto

- **Objetivo:** ensinar lógica de programação em Python desde os primeiros comandos até funções, estruturas de repetição, condições encadeadas e integração de múltiplos conceitos, sem entregar a resposta pronta no enunciado e mostrando de forma transparente **o que você vai aprender** em cada etapa.
- **Como funciona:** o servidor web local (`setor_zero_python_web.py`) carrega os módulos de fase (`fases/fase_01.py` até `fases/fase_500.py` ou `fases/fase_001.py` até `fases/fase_500.py`, conforme o carregador do projeto), abre a interface no navegador (`trilha.html`, `fase.html` e `album.html`), valida o código enviado via árvore sintática abstrata (**AST**) e salva o progresso automaticamente em `progresso_setor_zero.json`.
- **Regras pedagógicas das fases:**
  - Cada fase possui entre **2 e 4 missões** progressivas.
  - Cada fase/missão apresenta o que será aprendido, contexto da história, exemplo neutro sem entrega da resposta final e verificação por **AST**.
  - A **Trilha** (`trilha.html`) destaca o conceito/aprendizado de cada fase e o **Álbum** acompanha as cidades concluídas.
- **Divisão por Cidades (50 fases por cidade — 10 cidades no total):**
  - **Cidade 01:** Fases 001–050
  - **Cidade 02:** Fases 051–100
  - **Cidade 03:** Fases 101–150
  - **Cidade 04:** Fases 151–200
  - **Cidade 05:** Fases 201–250
  - **Cidade 06:** Fases 251–300
  - **Cidade 07:** Fases 301–350
  - **Cidade 08:** Fases 351–400
  - **Cidade 09:** Fases 401–450
  - **Cidade 10:** Fases 451–500

---

## Estrutura de Pastas Esperada

Organize o projeto no Windows em `E:\Projetos\setor-zero-python` (ou na pasta em que você extraiu/clonou o projeto):

```text
setor-zero-python\
├── setor_zero_python_web.py
├── trilha.html
├── fase.html
├── album.html
├── progresso_setor_zero.json
├── README.md
└── fases\
    ├── fase_001.py
    ├── fase_002.py
    ├── ...
    ├── fase_010.py
    ├── ...
    └── fase_500.py

    Pré-requisitos
Sistema Operacional: Windows 10 ou Windows 11.

Python 3: Python 3.8 ou superior instalado e disponível no terminal (python ou py).

Editor recomendado: Visual Studio Code (VS Code).

Navegador Web: Chrome, Edge, Firefox ou outro navegador atualizado.

Dependências externas: nenhuma biblioteca externa é necessária; o jogo utiliza apenas a biblioteca padrão do Python (http.server, ast, json, os, importlib).

Como Entrar e Jogar (Passo a Passo)
1. Baixar ou abrir a pasta do projeto no computador
Se você baixou pelo GitHub:

Clone o repositório com git clone https://github.com/giorgeleao/setor-zero-python.git ou clique em Code > Download ZIP no GitHub e extraia os arquivos em E:\Projetos\setor-zero-python.

No Visual Studio Code (VS Code):

Abra o VS Code.

Clique em Arquivo > Abrir Pasta... (ou File > Open Folder...).

Selecione a pasta E:\Projetos\setor-zero-python e clique em Selecionar Pasta.

2. Iniciar o servidor do jogo
No VS Code, abra o terminal integrado pressionando Ctrl + ' (ou pelo menu Terminal > Novo Terminal).

Confirme que o terminal está dentro da pasta do projeto (E:\Projetos\setor-zero-python>). Se não estiver, digite:

PowerShell
cd /d E:\Projetos\setor-zero-python
Execute o arquivo principal do jogo:

PowerShell
python setor_zero_python_web.py
(Caso o Windows não reconheça python, execute py setor_zero_python_web.py.)

Aguarde aparecer no terminal a mensagem indicando que o servidor local está rodando (por exemplo, http://127.0.0.1:8000 ou http://localhost:8000). Não feche essa janela do terminal enquanto estiver jogando.

3. Entrar na interface do jogo pelo navegador
Se o navegador não abrir sozinho, abra o Chrome, Edge ou Firefox.

Na barra de endereços, digite o link mostrado no terminal (ex.: http://127.0.0.1:8000) e pressione Enter.

Na primeira entrada, leia a Introdução ao jogo explicando o básico de programação e clique em Entendi, continuar.

4. Como jogar dentro das telas
Na Trilha de Fases (/trilha):

Cada cartão mostra o número da fase, o título e o bloco Você vai aprender: explicando o conceito daquela etapa.

Clique na Fase 1 (ou em qualquer fase marcada como Disponível) para entrar.

Dentro da Fase (/fase):

Leia as abas/seções da missão: O que você vai aprender, História e contexto, Exemplo neutro e Sua missão.

Digite seu código Python no editor da tela.

Clique no botão de Executar / Validar para testar sua solução.

Conclua todas as missões da fase (de 2 a 4 missões por fase) para ganhar energia e liberar a próxima fase automaticamente.

No Álbum de Cidades (/album):

Clique no botão ÁLBUM na lateral direita da trilha para acompanhar seu progresso por cidade e desbloquear figurinhas a cada ciclo de 50 fases concluídas.

Salvar e sair:

Seu progresso é salvo automaticamente no arquivo progresso_setor_zero.json.

Para encerrar o jogo, feche a aba do navegador e pressione Ctrl + C no terminal do VS Code.