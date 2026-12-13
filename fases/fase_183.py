# -*- coding: utf-8 -*-
"""Fase 183 — Cidade 06 | Conceito: laço while acumulando até superar limite."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    total = env.get("fluxo_while6")
    if tem_while and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 24:
        return None
    if not tem_while:
        return "Use um laço while para acumular fluxo_while6."
    return "Faça fluxo_while6 atingir pelo menos 24."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 183,
    "titulo": "Acumulador em while na Cidade 06",
    "conceito_logica": "Repetição while acumulando valor até patamar >= 24",
    "boas_vindas_aria": "Na Fase 183 você usa um laço while para elevar fluxo_while6 até pelo menos 24.",
    "missoes": [
        {
            "titulo": "Elevar fluxo_while6 >= 24 com while",
            "objetivo": "Use while e acumule até fluxo_while6 >= 24.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Acumular até patamar",
                    "paragrafos": [
                        "O laço while continua somando enquanto fluxo_while6 estiver abaixo do alvo.",
                        "Verifique a condição de parada para encerrar quando a meta for atingida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie fluxo_while6 = 0, use while e some até fluxo_while6 >= 24.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "fluxo_while6 >= 24."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Fluxo acumulado com while! Energia atual: {energia}.",
            "dicas": [
                "Comece com fluxo_while6 = 0.",
                "Use while fluxo_while6 < 24: e dentro faça fluxo_while6 += 6.",
                "0 -> 6 -> 12 -> 18 -> 24.",
            ],
        }
    ],
}