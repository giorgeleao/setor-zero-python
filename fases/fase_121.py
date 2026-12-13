# -*- coding: utf-8 -*-
"""Fase 121 — Cidade 03: Núcleo Violeta | Conceito: acumular múltiplos de um valor fixo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    soma = env.get("soma_multiplos")
    if tem_for and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 18:
        return None
    if not tem_for:
        return "Use um laço for para somar múltiplos em soma_multiplos."
    return "Faça soma_multiplos chegar a pelo menos 18."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 121,
    "titulo": "Soma de Múltiplos na Malha",
    "conceito_logica": "Acumulação de múltiplos em repetição for",
    "boas_vindas_aria": "Na Fase 121 você soma múltiplos dentro de um laço for para elevar soma_multiplos.",
    "missoes": [
        {
            "titulo": "Acumular soma_multiplos >= 18",
            "objetivo": "Use for e deixe soma_multiplos >= 18.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplos em sequência",
                    "paragrafos": [
                        "Multiplicar o índice do laço por um número fixo gera múltiplos (como 3, 6, 9, 12...).",
                        "Somá-los permite acumular valores escalonados de forma organizada.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_multiplos = 0, use for e acumule até soma_multiplos >= 18.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize for."],
                ["Meta", "soma_multiplos >= 18."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos acumulados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_multiplos = 0.",
                "Use for i in range(1, 5): e dentro faça soma_multiplos += i * 3.",
                "3 + 6 + 9 + 12 resulta em 30 (>= 18).",
            ],
        }
    ],
}