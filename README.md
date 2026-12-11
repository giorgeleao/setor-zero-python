# Setor Zero — Jogo Educativo de Lógica em Python

O **Setor Zero** é um jogo interativo de aprendizado de lógica de programação em Python com ambientação cyberpunk e narrativa contínua de reconstrução urbana. Em vez de exigir respostas decoradas, o jogo valoriza a compreensão da lógica em Python, a clareza da estrutura do código e a liberdade criativa para escrever suas próprias mensagens e soluções.

## Como o Jogo Funciona Hoje

* **Narrativa em capítulos:** cada fase avança a história da reconstrução da cidade (do blecaute inicial até a conclusão da primeira leva de 50 fases), conectando código, energia e evolução do cenário com apoio da **ARIA**.
* **Liberdade criativa sem perder a lógica:** quando uma missão pede mensagens, avisos, relatórios, listas, dicionários, funções ou valores de exemplo, você pode escrever do seu jeito — a validação foca na estrutura Python e na lógica pedida na etapa.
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
│   ├── fase_20.py             # Cap. 20: Integração do Setor Zero (rotinas combinadas)
│   ├── fase_21.py             # Cap. 21: Listas de Dicionários ([{...}, {...}])
│   ├── fase_22.py             # Cap. 22: Busca e Verificação com in
│   ├── fase_23.py             # Cap. 23: Manipulação e Limpeza de Textos (.strip, .upper, .lower, .replace)
│   ├── fase_24.py             # Cap. 24: Contagem Regressiva e Controle de Ciclos
│   ├── fase_25.py             # Cap. 25: Despacho e Fila da Cidade
│   ├── fase_26.py             # Cap. 26: Proporções, Percentuais e Balanço de Recursos
│   ├── fase_27.py             # Cap. 27: Atualizando e Consultando Dicionários
│   ├── fase_28.py             # Cap. 28: Funções que Processam e Retornam Resultados
│   ├── fase_29.py             # Cap. 29: Diagnóstico de Falhas e Testes de Cenários
│   ├── fase_30.py             # Cap. 30: Operação Coordenada do Setor Zero
│   ├── fase_31.py             # Cap. 31: Múltiplas Faixas com if, elif e else
│   ├── fase_32.py             # Cap. 32: Consultando e Filtrando Cadastros
│   ├── fase_33.py             # Cap. 33: Acumuladores Condicionais
│   ├── fase_34.py             # Cap. 34: Funções com Lógica Interna e Retorno
│   ├── fase_35.py             # Cap. 35: Resumo de Turno e Expansão da Rede
│   ├── fase_36.py             # Cap. 36: Estatísticas e Contagem por Categoria
│   ├── fase_37.py             # Cap. 37: Tratamento de Casos Limite
│   ├── fase_38.py             # Cap. 38: Funções com Listas e Dicionários
│   ├── fase_39.py             # Cap. 39: Seleção de Ações por Comando ou Estado
│   ├── fase_40.py             # Cap. 40: Consolidação do Bloco 8
│   ├── fase_41.py             # Cap. 41: Empates, Critérios e Desempate
│   ├── fase_42.py             # Cap. 42: Agrupando e Contando Múltiplas Categorias
│   ├── fase_43.py             # Cap. 43: Funções Reutilizáveis com Variáveis e Retorno
│   ├── fase_44.py             # Cap. 44: Simulação de Cenários e Atualização de Estado
│   ├── fase_45.py             # Cap. 45: Reta Final do Primeiro Setor
│   ├── fase_46.py             # Cap. 46: Funções Auxiliares e Composição de Lógica
│   ├── fase_47.py             # Cap. 47: Leitura de Indicadores e Tomada de Decisão
│   ├── fase_48.py             # Cap. 48: Validação de Etapas e Checklist da Rede
│   ├── fase_49.py             # Cap. 49: Simulação Integrada de um Módulo
│   └── fase_50.py             # Cap. 50: Reconstrução Completa do Setor Zero
├── trilha.html                # Interface da trilha de fases (quando presente na raiz)
├── fase.html                  # Interface da tela de fase/editor (quando presente na raiz)
├── album.html                 # Interface do álbum de setores (quando presente na raiz)
├── progresso_setor_zero.json  # Estado salvo de progresso, energia, fases e cartas
└── README.md                  # Documentação do projeto