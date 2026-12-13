# -*- coding: utf-8 -*-
"""Fase 243 — Cidade 05 | Conceito: laço while acumulando com += 4 até >= 24."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_meta5")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 24:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_meta5."
    return "A variável carga_meta5 deve atingir >= 24."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 243,
    "titulo": "Acumulador Até 24 com while",
    "conceito_logica": "Repetição while acumulando com += 4 até patamar >= 24",
    "boas_vindas_aria": "Na Fase 243 você soma de 4 em 4 dentro de um while até carga_meta5 atingir pelo menos 24.",
    "missoes": [
        {
            "titulo": "Elevar carga_meta5 >= 24 com while",
            "objetivo": "Use while e some até carga_meta5 >= 24.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Meta acumulada em while",
                    "paragrafos": [
                        "O laço while avança enquanto carga_meta5 não alcança o patamar mínimo.",
                        "Confira a condição de parada para encerrar quando a meta for atingida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_meta5 = 0, use while e some até carga_meta5 >= 24.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_meta5 >= 24."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Meta em while concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_meta5 = 0.",
                "Use while carga_meta5 < 24: e dentro faça carga_meta5 += 4.",
                "0 -> 4 -> 8 -> 12 -> 16 -> 20 -> 24.",
            ],
        }
    ],
}