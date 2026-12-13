# -*- coding: utf-8 -*-
"""Fase 143 — Cidade 04 | Conceito: laço while acumulando até meta."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    total = env.get("acumulado_meta")
    if tem_while and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 25:
        return None
    if not tem_while:
        return "Use um laço while para acumular acumulado_meta até a meta."
    return "Faça acumulado_meta chegar a pelo menos 25."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 143,
    "titulo": "Acumulador Até Meta com while",
    "conceito_logica": "Laço while condicionado ao alcance de meta numérica",
    "boas_vindas_aria": "Na Fase 143 você usa while para somar valores até acumulado_meta atingir pelo menos 25.",
    "missoes": [
        {
            "titulo": "Atingir acumulado_meta >= 25 com while",
            "objetivo": "Use while para somar até acumulado_meta >= 25.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Parada por meta",
                    "paragrafos": [
                        "O laço while repete enquanto o acumulador ainda não alcançou o objetivo.",
                        "Assim que o valor atinge a meta, a condição fica falsa e o laço termina.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie acumulado_meta = 0, use while e some até acumulado_meta >= 25.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "acumulado_meta >= 25."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Meta atingida com while! Energia atual: {energia}.",
            "dicas": [
                "Comece com acumulado_meta = 0.",
                "Use while acumulado_meta < 25: e dentro faça acumulado_meta += 5.",
                "0 -> 5 -> 10 -> 15 -> 20 -> 25.",
            ],
        }
    ],
}