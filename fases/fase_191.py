# -*- coding: utf-8 -*-
"""Fase 191 — Cidade 04 | Conceito: acumular de 2 em 2 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    soma = env.get("soma_dois_a_dois")
    if tem_for and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not tem_for:
        return "Use um laço for para acumular soma_dois_a_dois."
    return "Faça soma_dois_a_dois chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 191,
    "titulo": "Acumulador de 2 em 2 em for",
    "conceito_logica": "Soma incremental de passos pares em repetição for",
    "boas_vindas_aria": "Na Fase 191 você acumula em soma_dois_a_dois percorrendo a malha de 2 em 2.",
    "missoes": [
        {
            "titulo": "Acumular soma_dois_a_dois >= 12 com for",
            "objetivo": "Use for e deixe soma_dois_a_dois >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma em passos de 2",
                    "paragrafos": [
                        "Usar range(2, 9, 2) percorre 2, 4, 6 e 8.",
                        "Somá-los permite acumular valores pares em sequência.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_dois_a_dois = 0, use for e acumule até >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for."],
                ["Meta", "soma_dois_a_dois >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de 2 em 2 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_dois_a_dois = 0.",
                "Use for n in range(2, 9, 2): e dentro faça soma_dois_a_dois += n.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 12).",
            ],
        }
    ],
}