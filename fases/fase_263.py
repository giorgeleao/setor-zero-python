# -*- coding: utf-8 -*-
"""Fase 263 — Cidade 06 | Conceito: acumular com += 2 em laço while até >= 16."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    soma = env.get("soma_while6_c")
    if tem_while and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 16:
        return None
    if not tem_while:
        return "Use um laço while para acumular soma_while6_c."
    return "A variável soma_while6_c deve atingir >= 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 263,
    "titulo": "Acumulador em Saltos de 2 com while",
    "conceito_logica": "Incremento por salto fixo (+= 2) em repetição while",
    "boas_vindas_aria": "Na Fase 263 você soma de 2 em 2 dentro de um while até soma_while6_c atingir pelo menos 16.",
    "missoes": [
        {
            "titulo": "Elevar soma_while6_c >= 16 com while",
            "objetivo": "Use while e some até soma_while6_c >= 16.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 2 em while",
                    "paragrafos": [
                        "Usar += 2 dentro de um while faz o acumulador avançar de 2 em 2 unidades.",
                        "Verifique a condição do while para parar quando atingir a meta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_while6_c = 0, use while e some até soma_while6_c >= 16.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "soma_while6_c >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 2 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_while6_c = 0.",
                "Use while soma_while6_c < 16: e dentro faça soma_while6_c += 2.",
                "0 -> 2 -> 4 -> ... -> 16.",
            ],
        }
    ],
}