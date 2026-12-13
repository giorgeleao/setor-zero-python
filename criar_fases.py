from pathlib import Path

p = Path("fases")
p.mkdir(exist_ok=True)

for i in range(101, 501):
    conteudo = (
        "# -*- coding: utf-8 -*-\n"
        f'"""Fase {i} - Esqueleto inicial."""\n\n'
        f'FASE = {{"numero": {i}, "titulo": "Fase {i}", "conceito_logica": "Em preparacao", "missoes": []}}\n'
    )
    p.joinpath(f"fase_{i:03d}.py").write_text(conteudo, encoding="utf-8")

print("Criados fase_101.py ate fase_500.py!")
