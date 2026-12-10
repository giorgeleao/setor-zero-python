# Setor Zero (`setor-zero-python`)

Jogo educativo e interativo em Python para aprender lógica de programação e Python do zero em português, com foco em construção, exploração e evolução visual progressiva de uma cidade cyberpunk rumo a uma metrópole.

## Visão geral

* **Aprendizado progressivo:** conceitos explicados passo a passo com tradução das palavras em inglês, mensagens de erro orientadas e dicas graduais que estimulam a resolução sem entregar a resposta pronta de imediato.
* **Evolução visual da cidade:** as melhorias, a energia e as estruturas construídas permanecem no progresso e fazem o mapa evoluir (`SETOR 0` → `CIDADE ZERO` → `METRÓPOLE ZERO`).
* **Trilha de fases modular:** o servidor carrega automaticamente os módulos `fases/fase_*.py`, permitindo expandir o jogo em blocos de 10 fases até ultrapassar 200 fases.
* **Persistência local:** o progresso é salvo automaticamente em `progresso_setor_zero.json`, com opções para reiniciar apenas a fase atual ou reiniciar todo o jogo.

## Estrutura do projeto

```text
E:\Projetos\setor_zero_python\
├── setor_zero_python_web.py
├── progresso_setor_zero.json
├── fases\
│   ├── fase_01.py
│   ├── ...
│   └── fase_20.py
└── README.md