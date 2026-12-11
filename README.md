# Setor Zero — Jogo Educativo de Lógica em Python

O **Setor Zero** é um jogo interativo de aprendizado de lógica de programação em Python com ambientação cyberpunk e narrativa contínua de reconstrução urbana. Em vez de exigir respostas decoradas, o jogo valoriza a compreensão da lógica em Python, a clareza da estrutura do código e a liberdade criativa para escrever suas próprias mensagens e soluções.

## Como o Jogo Funciona Hoje

* **Narrativa em capítulos:** cada fase avança a história da reconstrução da cidade (do blecaute inicial até a integração de rotinas), conectando código, energia e evolução do cenário com apoio da **ARIA**.
* **Liberdade criativa sem perder a lógica:** quando uma missão pede mensagens, avisos, relatórios, listas, dicionários ou valores de exemplo, você pode escrever do seu jeito — a validação foca na estrutura Python e na lógica pedida na etapa.
* **Avaliador seguro baseado em AST:** o código enviado é analisado via árvore sintática abstrata (`ast`), sem uso de `exec` ou `eval`, com mensagens de erro contextualizadas, dicas progressivas e regras transparentes por fase.
* **Fases modulares em `fases/fase_XX.py`:** cada fase fica em seu próprio arquivo na pasta `fases/` e é carregada automaticamente pelo servidor web.
* **Trilha, setores e álbum:** a estrutura prevê blocos de 50 fases por setor (começando em 10 setores / 500 fases planejadas), com rotas separadas para trilha, fase e álbum, além de salvamento de progresso em `progresso_setor_zero.json`.

## Estrutura de Pastas e Arquivos

```text
setor_zero_python/
├── setor_zero_python_web.py   # Servidor HTTP local, avaliador AST, rotas e persistência
├── fases/
│   ├── fase_01.py             # Cap. 1: Primeiro Sinal no Terminal (print)
│   ├── fase_02.py             # Cap. 2: Memória com Variáveis (=, str e int)
│   ├── fase_03.py             # Cap. 3: Cálculos de Energia (+ e -)
│   ├── fase_04.py             # Cap. 4: Textos Dinâmicos com f-strings (f"...")
│   ├── fase_05.py             # Cap. 5: Decisões com if e else
│   ├── fase_06.py             # Cap. 6: Rotas Seguras com Condições Compostas (and / or)
│   ├── fase_07.py             # Cap. 7: Contagem e Repetição com for e range()
│   ├── fase_08.py             # Cap. 8: Controle Contínuo com while
│   ├── fase_09.py             # Cap. 9: Blocos Reutilizáveis com def
│   ├── fase_10.py             # Cap. 10: Retorno de Dados com return
│   ├── fase_11.py             # Cap. 11: Listas de Recursos e Estações ([...], len)
│   ├── fase_12.py             # Cap. 12: Acesso por Índice e Atualização de Listas ([0], [i] = ...)
│   ├── fase_13.py             # Cap. 13: Percorrendo Listas com for (for item in lista:)
│   ├── fase_14.py             # Cap. 14: Dicionários e Chaves Nomeadas ({...}, dict['chave'])
│   ├── fase_15.py             # Cap. 15: Filtros e Contagem Inteligente (for + if + contador)
│   ├── fase_16.py             # Cap. 16: Médias e Balanços da Rede (for + divisão)
│   ├── fase_17.py             # Cap. 17: Caçando o Maior e o Menor Registro (for + if + extremos)
│   ├── fase_18.py             # Cap. 18: Faixas Seguras e Validação de Intervalos (if + comparações)
│   ├── fase_19.py             # Cap. 19: Funções com Lógica e Condições (def + if)
│   └── fase_20.py             # Cap. 20: Integração do Setor Zero (rotinas combinadas)
├── trilha.html                # Interface da trilha de fases (quando presente na raiz)
├── fase.html                  # Interface da tela de fase/editor (quando presente na raiz)
├── album.html                 # Interface do álbum de setores (quando presente na raiz)
├── progresso_setor_zero.json  # Estado salvo de progresso, energia, fases e cartas
└── README.md                  # Documentação do projeto