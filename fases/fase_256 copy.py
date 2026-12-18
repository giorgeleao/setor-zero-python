# -*- coding: utf-8 -*-
"""Fase 256 — Cidade 06 | Conceito: laço while acumulando com += 5 até >= 25."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_while6_b")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 25:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_while6_b."
    return "A variável carga_while6_b deve atingir >= 25."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 256,
    "titulo": "Acumulador em Saltos de 5 com while",
    "conceito_logica": "Incremento por salto fixo (+= 5) em repetição while",
    "boas_vindas_aria": "Na Fase 256 você soma de 5 em 5 dentro de um while até carga_while6_b atingir pelo menos 25.",
    "missoes": [
        {
            "titulo": "Elevar carga_while6_b >= 25 com while",
            "objetivo": "Use while e some até carga_while6_b >= 25.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 5 em while",
                    "paragrafos": [
                        "Usar += 5 dentro de um while faz o valor avançar em degraus de 5 unidades.",
                        "Verifique a condição do while para parar quando alcançar a meta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_while6_b = 0, use while e some até carga_while6_b >= 25.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_while6_b >= 25."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 5 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_while6_b = 0.",
                "Use while carga_while6_b < 25: e dentro faça carga_while6_b += 5.",
                "0 -> 5 -> 10 -> 15 -> 20 -> 25.",
            ],
        }
    ],
}