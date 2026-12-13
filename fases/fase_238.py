# -*- coding: utf-8 -*-
"""Fase 238 — Cidade 05 | Conceito: somar sequência ímpar com range() de 3 argumentos."""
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
    soma = env.get("soma_impares5")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) de 3 argumentos para calcular soma_impares5."
    return "Faça soma_impares5 chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 238,
    "titulo": "Ímpares em Sequência com range()",
    "conceito_logica": "Acumular sequência ímpar usando passo 2 em for e range()",
    "boas_vindas_aria": "Na Fase 238 você percorre uma sequência ímpar com range() de 3 argumentos e soma em soma_impares5.",
    "missoes": [
        {
            "titulo": "Acumular soma_impares5 >= 15 com range() de 3 argumentos",
            "objetivo": "Use for com range() de 3 argumentos e deixe soma_impares5 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Sequência ímpar com passo 2",
                    "paragrafos": [
                        "Começando em um número ímpar (como 1) e usando passo 2 em range(), cada volta visita o próximo ímpar.",
                        "Somá-los acumula a progressão de forma direta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_impares5 = 0, use for com range() de 3 argumentos e acumule >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Meta", "soma_impares5 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sequência ímpar acumulada! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_impares5 = 0.",
                "Use for n in range(1, 10, 2): e dentro faça soma_impares5 += n.",
                "1 + 3 + 5 + 7 + 9 resulta em 25 (>= 15).",
            ],
        }
    ],
}