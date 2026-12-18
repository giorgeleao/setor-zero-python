# Setor Zero — Jogo Educativo de Lógica em Python

Jogo educativo interativo em português para aprender lógica de programação em Python na prática, com validação via AST, abordagem não punitiva, progressão por 10 cidades e fases com múltiplas missões.

Repositório: `https://github.com/giorgeleao/setor-zero-python`

---

## Como jogar no próprio navegador

Como o **Setor Zero** utiliza um servidor web local em Python (`setor_zero_python_web.py`) para servir as páginas HTML e validar os códigos enviados pelo jogador via AST, o navegador precisa que esse servidor esteja em execução na máquina do jogador.

### Passo a passo para quem baixou o repositório (incluindo colegas)

1. **Baixe ou clone o repositório**
   - Baixe o `.zip` em `https://github.com/giorgeleao/setor-zero-python` e extraia em uma pasta simples (por exemplo, `E:\Projetos\setor-zero-python` ou `C:\setor-zero-python`), **ou** clone via Git:
     ```bash
     git clone [https://github.com/giorgeleao/setor-zero-python.git](https://github.com/giorgeleao/setor-zero-python.git)
     cd setor-zero-python
     ```

2. **Verifique se o Python 3 está instalado**
   - Abra o terminal dentro da pasta do projeto e execute:
     ```bash
     python --version
     ```
   - No Windows, se `python` não abrir, tente:
     ```powershell
     py --version
     ```
   - Se o Python ainda não estiver instalado, baixe em `https://www.python.org/downloads/` e, na instalação no Windows, marque a opção **"Add python.exe to PATH"**.

3. **Inicie o servidor local do jogo**
   - Dentro da pasta `setor-zero-python`, rode:
     ```bash
     python setor_zero_python_web.py
     ```
     *(ou `py setor_zero_python_web.py` no Windows)*
   - Mantenha essa janela de terminal aberta enquanto estiver jogando.

4. **Abra o jogo no navegador**
   - Acesse no navegador (Chrome, Edge, Firefox etc.):
     ```text
     http://localhost:8000
     ```
     *(ou a porta exibida no terminal ao iniciar o `setor_zero_python_web.py`)*
   - A partir daí, a interface e as missões rodam no navegador conectadas ao servidor local.

> **Observação sobre jogar direto online sem instalar Python:** hoje o motor roda em servidor HTTP local em Python. Uma versão estática no navegador (por exemplo, via GitHub Pages + Pyodide) não está habilitada neste repositório.

---

## Estrutura do projeto

```text
setor-zero-python/
├── fases/                    # Módulos individuais por fase (fase_01.py até fase_500.py)
├── setor_zero_python_web.py  # Servidor HTTP local, rotas, execução e validação via AST
├── ciclos_cidade.py          # Regras e metadados dos ciclos de cidades
├── criar_fases.py            # Utilitário de apoio para criação/estruturação de fases
├── trilha.html               # Interface da trilha de cidades, fases e missões
├── progresso_setor_zero.json # Save local gerado automaticamente (energia e missões)
└── README.md
