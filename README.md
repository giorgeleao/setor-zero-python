# Setor Zero (`setor_zero_python`)

Jogo educativo interativo em português para aprender **lógica de programação com Python do zero**, ambientado na reconstrução do **Setor Zero** com a guia **ARIA**, evolução visual da cidade em mapa isométrico e persistência de progresso em JSON.

---

## Como o jogo funciona

* **Aprendizado sem punição e em português:** cada fase explica o que está acontecendo na história, traduz e apresenta os conceitos em português (sem depender de inglês), traz um exemplo neutro para estimular a lógica própria e propõe missões práticas.
* **Avaliação segura por AST:** o servidor analisa o código Python com o módulo `ast` (sem usar `eval` ou `exec`), oferecendo mensagens de erro claras com indicação de linha e dicas graduais da **ARIA**.
* **Evolução da cidade e persistência:** a energia acumulada, as estruturas ativas e os estágios (`SETOR 0` → `CIDADE ZERO` → `METRÓPOLE ZERO`) são salvos em `progresso_setor_zero.json` e permanecem mesmo ao trocar de fase ou reiniciar uma fase específica.
* **Histórico limpo a cada missão concluída:** ao concluir uma missão com sucesso, o painel de conversa e erros limpa o registro anterior e inicia uma nova etapa.

---

## Estrutura do projeto

```text
E:\Projetos\setor_zero_python\
├── setor_zero_python_web.py   # Servidor HTTP local, carregador de fases e avaliador AST
├── index.html                 # Interface web, trilha de fases, áudio/volume, cidade e terminal
├── progresso_setor_zero.json  # Progresso salvo automaticamente (gerado ao jogar)
├── README.md                  # Documentação do projeto e das atualizações
└── fases/
    ├── fase_01.py             # O Despertar do Farol (print)
    ├── fase_02.py             # A Reserva Oculta (variáveis e atualização)
    ├── fase_03.py             # Ponte Entre Dois Painéis (operações matemáticas)
    ├── fase_04.py             # O Guardião da Subestação (if e else)
    ├── fase_05.py             # Eco nos Postes de Luz (for e range)
    ├── fase_06.py             # Coleta nos Coletores Solares (acumuladores e contadores)
    ├── fase_07.py             # Carga Até o Limite (laço while)
    ├── fase_08.py             # Portão de Pressão e Válvula (operadores and e or)
    ├── fase_09.py             # O Protocolo da ARIA (funções com def e return)
    └── fase_10.py             # Horizonte da Metrópole (lógica combinada)