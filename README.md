# Setor Zero (`setor_zero_python`)

Jogo educativo interativo em português criado para ensinar **lógica de programação com Python do zero**, voltado especialmente para quem não domina inglês. O jogador reconstrói o **Setor Zero** com a guia **ARIA**, avança por fases sem punição e acompanha a evolução visual da cidade em mapa isométrico com persistência em JSON.

---

## Como o jogo funciona

* **Didática em português e sem punição:** cada missão apresenta a história do Setor Zero, explica os termos e conceitos em português (sem depender de inglês), mostra um exemplo neutro para estimular a lógica própria sem entregar a resposta pronta e traz a explicação clara da missão.
* **Mínimo de 2 missões por fase:** todas as fases possuem pelo menos 2 missões sequenciais para aprofundar o conteúdo passo a passo.
* **Avaliação segura por AST:** o servidor analisa o código em Python usando o módulo `ast` (sem `eval` ou `exec`), exibindo erros com indicação de linha e dicas graduais da **ARIA**.
* **Histórico limpo a cada missão concluída:** ao concluir uma missão, o painel lateral de conversa e erros é limpo e inicia um novo registro para a próxima etapa.
* **Persistência e melhorias acumuladas:** energia, estruturas ativas e estágios (`SETOR 0` -> `CIDADE ZERO` -> `METRÓPOLE ZERO`) são salvos em `progresso_setor_zero.json` e permanecem ao trocar de fase ou reiniciar uma fase específica.

---

## Estrutura atual do projeto

```text
E:\Projetos\setor_zero_python\
├── setor_zero_python_web.py   # Servidor HTTP local, carregador de fases e avaliador AST
├── index.html                 # Interface web, trilha, áudio/volume, cidade, ARIA e terminal
├── progresso_setor_zero.json  # Progresso salvo automaticamente (gerado ao jogar)
├── README.md                  # Documentação atualizada do projeto
└── fases/
    ├── fase_01.py             # Bloco 1 — O Despertar do Farol (print)
    ├── fase_02.py             # Bloco 1 — A Reserva Oculta (variáveis e atualização)
    ├── fase_03.py             # Bloco 1 — Ponte Entre Dois Painéis (aritmética)
    ├── fase_04.py             # Bloco 1 — O Guardião da Subestação (if e else)
    ├── fase_05.py             # Bloco 1 — Eco nos Postes de Luz (for e range)
    ├── fase_06.py             # Bloco 1 — Coleta nos Coletores Solares (acumuladores e contadores)
    ├── fase_07.py             # Bloco 1 — Carga Até o Limite (laço while)
    ├── fase_08.py             # Bloco 1 — Portão de Pressão e Válvula (operadores and e or)
    ├── fase_09.py             # Bloco 1 — O Protocolo da ARIA (funções com def e return)
    ├── fase_10.py             # Bloco 1 — Horizonte da Metrópole (lógica combinada)
    ├── fase_11.py             # Bloco 2 — Inventário das Células (listas, índices e len)
    ├── fase_12.py             # Bloco 2 — Expansão da Rede (append, pop e remove)
    ├── fase_13.py             # Bloco 2 — Varredura de Cabos (percorrer e somar listas com for)
    ├── fase_14.py             # Bloco 2 — Mensagens da Central (strings, + e métodos de texto)
    ├── fase_15.py             # Bloco 2 — Radar de Sensores (filtragem e contagem com for + if)
    ├── fase_16.py             # Bloco 2 — Ficha dos Módulos (dicionários: leitura e atualização)
    ├── fase_17.py             # Bloco 2 — Maior e Menor Carga (extremos em coleções)
    ├── fase_18.py             # Bloco 2 — Organização dos Canais (ordenação e operador in)
    ├── fase_19.py             # Bloco 2 — Escudo Contra Falhas (try e except)
    └── fase_20.py             # Bloco 2 — Núcleo do Bloco 2 (função + lista + return)