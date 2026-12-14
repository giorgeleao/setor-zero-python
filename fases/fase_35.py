# -*- coding: utf-8 -*-
"""Fase 35 — Percorrer índice e valor juntos com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "torres": ["Torre A", "Torre B", "Torre C"]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra enumerate(torres) com for e exiba índice e nome com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "torres": ["Torre A", "Torre B", "Torre C"]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use enumerate(torres, start=1) para numerar a partir de 1 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 35,
    "titulo": "Numeração de Torres",
    "conceito_logica": "Obter posição e valor simultaneamente com enumerate()",
    "boas_vindas_aria": "Fase 35: enumerate() entrega tanto o número da posição quanto o item da lista.",
    "missoes": [
        {
            "titulo": "Listar índice e item com enumerate()",
            "objetivo": "Use for idx, nome in enumerate(torres): e exiba ambos com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função enumerate(lista) gera pares (indice, elemento) durante o laço for."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista torres contém [\"Torre A\", \"Torre B\", \"Torre C\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["X", "Y"]\nfor i, val in enumerate(itens):\n    print(i, val)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra enumerate(torres) e imprima índice e torre com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Torres indexadas! Energia atual: {energia}.",
            "dicas": ["Use for i, t in enumerate(torres): e print(i, t)."],
        },
        {
            "titulo": "Numerar a partir de 1 com start=1",
            "objetivo": "Use enumerate(torres, start=1) e imprima todas as 3 torres numeradas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O argumento start=1 faz a contagem do enumerate() começar em 1 em vez de 0."]},
                {"titulo": "História e contexto", "paragrafos": ["Para o painel humano, numere as torres começando do número 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["X", "Y"]\nfor num, val in enumerate(itens, start=1):\n    print(f"{num}: {val}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use enumerate(torres, start=1) e exiba cada torre com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Numeração humana aplicada! Energia atual: {energia}.",
            "dicas": ["Passe start=1 dentro de enumerate(torres, start=1)."],
        },
    ],
}