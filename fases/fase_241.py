# -*- coding: utf-8 -*-
"""Fase 241 — Cidade 05 | Conceito: somar sequência par com range() de 3 argumentos."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range_3 = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        and len(no.args) == 3
        for no in ast.walk(arvore)
    )
    soma = env.get("soma_pares5")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 18:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) de 3 argumentos para calcular soma_pares5."
    return "Faça soma_pares5 chegar a pelo menos 18."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 241,
    "titulo": "Sequência Par em range()",
    "conceito_logica": "Acumulação de sequência par com passo 2 em for e range()",
    "boas_vindas_aria": "Na Fase 241 você percorre uma sequência par com range() de 3 argumentos e soma em soma_pares5.",
    "missoes": [
        {
            "titulo": "Acumular soma_pares5 >= 18 com range() de 3 argumentos",
            "objetivo": "Use for com range() de 3 argumentos e deixe soma_pares5 >= 18.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Sequência par direta",
                    "paragrafos": [
                        "Começar em um número par (como 2) e usar passo 2 em range() visita apenas valores pares em ordem crescente.",
                        "Somá-los acumula a progressão de forma direta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_pares5 = 0, use for com range() de 3 argumentos e acumule >= 18.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Meta", "soma_pares5 >= 18."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sequência par acumulada! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_pares5 = 0.",
                "Use for n in range(2, 11, 2): e dentro faça soma_pares5 += n.",
                "2 + 4 + 6 + 8 + 10 resulta em 30 (>= 18).",
            ],
        }
    ],
}