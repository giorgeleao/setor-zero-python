# -*- coding: utf-8 -*-
"""Fase 281 — Cidade 06 | Conceito: somar sequência ímpar com range() de 3 argumentos."""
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
    soma = env.get("soma_impares6")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 16:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) de 3 argumentos para calcular soma_impares6."
    return "Faça soma_impares6 chegar a pelo menos 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 281,
    "titulo": "Sequência Ímpar em range() no Setor 6",
    "conceito_logica": "Acumulação de sequência ímpar com passo 2 em for e range()",
    "boas_vindas_aria": "Na Fase 281 você percorre uma sequência ímpar com range() de 3 argumentos e soma em soma_impares6.",
    "missoes": [
        {
            "titulo": "Acumular soma_impares6 >= 16 com range() de 3 argumentos",
            "objetivo": "Use for com range() de 3 argumentos e deixe soma_impares6 >= 16.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Sequência ímpar no Setor 6",
                    "paragrafos": [
                        "Iniciar em um número ímpar (como 1) e usar passo 2 em range() visita apenas valores ímpares.",
                        "Somá-los acumula a progressão de forma direta em soma_impares6.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_impares6 = 0, use for com range() de 3 argumentos e acumule >= 16.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Meta", "soma_impares6 >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sequência ímpar acumulada! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_impares6 = 0.",
                "Use for n in range(1, 10, 2): e dentro faça soma_impares6 += n.",
                "1 + 3 + 5 + 7 + 9 resulta em 25 (>= 16).",
            ],
        }
    ],
}