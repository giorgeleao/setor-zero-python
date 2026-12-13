# -*- coding: utf-8 -*-
"""Fase 227 — Cidade 05 | Conceito: contar dois grupos distintos com if/else dentro de for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for_if_else = any(
        isinstance(no, ast.For)
        and any(isinstance(sub, ast.If) and len(sub.orelse) > 0 for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    g1 = env.get("grupo_a5")
    g2 = env.get("grupo_b5")
    if (
        tem_for_if_else
        and isinstance(g1, int)
        and not isinstance(g1, bool)
        and g1 >= 2
        and isinstance(g2, int)
        and not isinstance(g2, bool)
        and g2 >= 2
    ):
        return None
    if not tem_for_if_else:
        return "Coloque uma estrutura if / else dentro de um laço for."
    return "Faça grupo_a5 >= 2 e grupo_b5 >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 227,
    "titulo": "Contagem em Dois Grupos",
    "conceito_logica": "Classificar e contar dois grupos em paralelo com if / else dentro de for",
    "boas_vindas_aria": "Na Fase 227 você usa if / else dentro de um for para contar elementos em grupo_a5 e grupo_b5.",
    "missoes": [
        {
            "titulo": "Contar grupo_a5 (>= 2) e grupo_b5 (>= 2)",
            "objetivo": "Use for com if/else interno para deixar grupo_a5 >= 2 e grupo_b5 >= 2.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contadores paralelos",
                    "paragrafos": [
                        "Dentro de um mesmo laço for, if / else pode somar +1 em um contador quando a condição passa e +1 no outro quando não passa.",
                        "Assim cada item entra exatamente em um dos dois grupos.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie grupo_a5 = 0 e grupo_b5 = 0, use for com if/else e deixe ambos >= 2.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "if / else deve estar dentro de um for."],
                ["Contadores", "grupo_a5 >= 2 e grupo_b5 >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Dois grupos contados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com grupo_a5 = 0 e grupo_b5 = 0.",
                "Use for n in range(1, 6): e dentro if n % 2 == 0: grupo_a5 += 1 else: grupo_b5 += 1.",
                "Saem 2 pares (grupo_a5 = 2) e 3 ímpares (grupo_b5 = 3).",
            ],
        }
    ],
}