# -*- coding: utf-8 -*-
"""Fase 233 — Cidade 05 | Conceito: laço while acumulando com += 3 até >= 21."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    soma = env.get("soma_while5")
    if tem_while and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 21:
        return None
    if not tem_while:
        return "Use um laço while para acumular soma_while5."
    return "A variável soma_while5 deve atingir >= 21."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 233,
    "titulo": "Acumulador em Saltos de 3 com while",
    "conceito_logica": "Incremento por salto fixo (+= 3) em repetição while",
    "boas_vindas_aria": "Na Fase 233 você soma de 3 em 3 dentro de um while até soma_while5 atingir pelo menos 21.",
    "missoes": [
        {
            "titulo": "Elevar soma_while5 >= 21 com while",
            "objetivo": "Use while e some até soma_while5 >= 21.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 3 em while",
                    "paragrafos": [
                        "Usar += 3 dentro de um while faz o acumulador avançar de 3 em 3 unidades.",
                        "Confira a condição do while para parar quando alcançar a meta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_while5 = 0, use while e some até soma_while5 >= 21.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "soma_while5 >= 21."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 3 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_while5 = 0.",
                "Use while soma_while5 < 21: e dentro faça soma_while5 += 3.",
                "0 -> 3 -> 6 -> 9 -> 12 -> 15 -> 18 -> 21.",
            ],
        }
    ],
}